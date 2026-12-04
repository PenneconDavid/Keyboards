"""Flash a UF2 to the Explorer half that has USB.

    python flash_uf2.py <file.uf2> [wait_seconds]

This firmware is built VIAL_INSECURE, which leaves out the USB "jump to bootloader" command, so the
script puts QK_BOOT on the outer bottom-right key of the right-hand matrix (layer 0, row 9, col 0),
then waits for the RPI-RP2 drive. Press that key (or double-tap the reset button) to enter the
bootloader. If the drive never appears the key is put back.
"""
import os
import shutil
import string
import struct
import sys
import time

os.add_dll_directory("C:/Program Files/QMK_MSYS/mingw64/bin")
import hid  # noqa: E402

BOOT_POS = (0, 9, 0)
QK_BOOT = 0x7C00


def find():
    return [d for d in hid.enumerate(0xFEED, 0x0000) if d.get("usage_page") == 0xFF60]


def rp2_drive():
    for letter in string.ascii_uppercase[3:]:
        try:
            if os.path.exists(letter + ":/INFO_UF2.TXT"):
                return letter + ":/"
        except OSError:
            pass
    return None


class Dev:
    def __init__(self):
        raw = find()
        if not raw:
            sys.exit("keyboard not found")
        self.info = raw[0]
        self.dev = hid.Device(path=raw[0]["path"])

    def x(self, *p):
        self.dev.write(b"\x00" + bytes(p) + bytes(32 - len(p)))
        return bytes(self.dev.read(32, 1500))

    def close(self):
        try:
            self.dev.close()
        except Exception:
            pass


def main():
    uf2 = sys.argv[1]
    wait = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    drv = rp2_drive()
    old = None
    if not drv:
        if len(find()) != 1:
            sys.exit("Expected exactly one Explorer half on USB, found %d." % len(find()))
        d = Dev()
        print("target: %d-layer firmware, uptime %d ms"
              % (d.x(0x11)[1], struct.unpack(">I", d.x(0x02, 0x01)[2:6])[0]), flush=True)
        old = struct.unpack(">H", d.x(0x04, *BOOT_POS)[4:6])[0]
        d.x(0x05, *BOOT_POS, QK_BOOT >> 8, QK_BOOT & 0xFF)
        got = struct.unpack(">H", d.x(0x04, *BOOT_POS)[4:6])[0]
        d.close()
        print("layers before: bootloader key set at layer %d row %d col %d (was %04X, now %04X)"
              % (BOOT_POS + (old, got)), flush=True)
        print("WAITING for the RPI-RP2 drive: press the outer bottom-row corner key of the half on USB "
              "(bottom-right on the trackpad half, bottom-left on the knob half)", flush=True)
        t0 = time.time()
        while time.time() - t0 < wait:
            drv = rp2_drive()
            if drv:
                break
            time.sleep(0.5)
        if not drv:
            if find():
                d = Dev()
                d.x(0x05, *BOOT_POS, old >> 8, old & 0xFF)
                d.close()
                sys.exit("No bootloader drive within %d s; the key was put back (%04X)." % (wait, old))
            sys.exit("No bootloader drive within %d s and the keyboard is not on USB." % wait)
        print("bootloader drive %s after %.0f s" % (drv, time.time() - t0), flush=True)
    time.sleep(1.0)
    print(open(drv + "INFO_UF2.TXT").read().strip(), flush=True)
    try:
        shutil.copyfile(uf2, drv + "firmware.uf2")
        print("copy finished", flush=True)
    except OSError as e:
        print("copy ended with %r (normal when the board reboots as the write completes)" % (e,), flush=True)

    t0 = time.time()
    while time.time() - t0 < 60:
        if find() and not rp2_drive():
            break
        time.sleep(0.5)
    else:
        sys.exit("keyboard did not come back within 60 s (bootloader drive present: %s)" % rp2_drive())
    time.sleep(2.0)
    d = Dev()
    print("back after %.0f s: %s serial=%s" % (time.time() - t0, d.info["product_string"], d.info["serial_number"]))
    print("via protocol %s | layers %d | vial uid %s | layout options %#x"
          % (d.x(0x01)[1:3].hex(), d.x(0x11)[1], d.x(0xFE, 0x00)[4:12].hex(),
             struct.unpack(">I", d.x(0x02, 0x02)[2:6])[0]))
    d.close()


if __name__ == "__main__":
    main()
