"""Flash one half of the wired Corne (crkbd rev1, Pro Micro / Caterina) without the reset button.

    python tools/flash_hex.py backup <file.json>     save the live VIA keymap of the half on USB
    python tools/flash_hex.py flash <firmware.hex>   bootloader jump over VIA, then avrdude

Plug USB into ONE half with the TRRS cable unplugged. `flash` asks the running firmware to jump to
the bootloader (VIA command 0x0B). The keebv2 builds answer "unhandled" to that, so it then turns
the outer top corner key of that half (Base layer, matrix row 0, col 0) into a bootloader key over
VIA and asks for it to be pressed. It waits for the Caterina COM port and writes the hex with the
avrdude from QMK MSYS. If the old key is still there after the flash (same VIA build id), it is put
back. With no VIA keyboard on USB it waits for a COM port anyway, so a double-tap on the reset
button still works. Run it once per half, same hex on both.
Add `--wait 600` to either command to wait that many seconds for the keyboard to be plugged in,
or `--replug 600` to wait for the half now on USB to be unplugged and the next one plugged in.
A new build resets the VIA keymap to keymap.c, so run `backup` first if live VIA edits matter.
"""
import json
import os
import subprocess
import sys
import time

QMK_BIN = "C:/Program Files/QMK_MSYS/mingw64/bin"
os.add_dll_directory(QMK_BIN)
import hid  # noqa: E402
import serial.tools.list_ports as list_ports  # noqa: E402

VID, PID = 0x4653, 0x0001
QK_BOOT = 0x7C00
ROWS, COLS = 8, 6
WAIT_PORT_S = 180


def find():
    return [d for d in hid.enumerate(VID, PID) if d.get("usage_page") == 0xFF60]


class Via:
    def __init__(self):
        raw = find()
        if not raw:
            raise SystemExit("No wired Corne on USB (VID 4653, PID 0001, VIA interface).")
        self.dev = hid.Device(path=raw[0]["path"])

    def cmd(self, *data, reply=True):
        msg = bytes(data) + bytes(32 - len(data))
        self.dev.write(b"\x00" + msg)
        if not reply:
            return None
        out = self.dev.read(32, 1000)
        if not out:
            raise SystemExit("The keyboard did not answer over VIA.")
        return bytes(out)

    def layers(self):
        return self.cmd(0x11)[1]

    def keymap(self):
        n = self.layers()
        total = n * ROWS * COLS * 2
        buf = b""
        while len(buf) < total:
            size = min(28, total - len(buf))
            off = len(buf)
            buf += self.cmd(0x12, off >> 8, off & 0xFF, size)[4:4 + size]
        codes = [(buf[i] << 8) | buf[i + 1] for i in range(0, total, 2)]
        return [[codes[(layer * ROWS + r) * COLS:(layer * ROWS + r + 1) * COLS] for r in range(ROWS)]
                for layer in range(n)]

    def get_key(self, layer, row, col):
        out = self.cmd(0x04, layer, row, col)
        return (out[4] << 8) | out[5]

    def set_key(self, layer, row, col, code):
        self.cmd(0x05, layer, row, col, code >> 8, code & 0xFF)

    def close(self):
        self.dev.close()


def backup(path):
    via = Via()
    proto = via.cmd(0x01)
    data = {"protocol": (proto[1] << 8) | proto[2], "rows": ROWS, "cols": COLS,
            "layers": [[["0x%04X" % k for k in row] for row in layer] for layer in via.keymap()]}
    via.close()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=1)
    print("saved %d layers to %s" % (len(data["layers"]), path))
    return data


def ports():
    return {p.device for p in list_ports.comports()}


def flash(hex_path):
    if not os.path.isfile(hex_path):
        raise SystemExit("No such file: " + hex_path)
    before = ports()
    old_key = None
    if find():
        via = Via()
        answer = via.cmd(0x0B)  # id_bootloader_jump; 0xFF = unhandled by this firmware
        if answer and answer[0] == 0xFF:
            old_key = via.get_key(0, 0, 0)
            via.set_key(0, 0, 0, QK_BOOT)
            print("PRESS the outer top corner key of this half now (it is a bootloader key, was 0x%04X)"
                  % old_key, flush=True)
        else:
            print("asked the keyboard to enter the bootloader", flush=True)
        via.close()
    else:
        print("no VIA keyboard found: double-tap the reset button now", flush=True)
    deadline = time.time() + WAIT_PORT_S
    port = None
    while time.time() < deadline:
        new = ports() - before
        if new:
            port = sorted(new)[0]
            break
        before &= ports()  # a port that went away may come back as the bootloader
        time.sleep(0.2)
    if not port:
        raise SystemExit("No bootloader COM port appeared within %d s." % WAIT_PORT_S)
    print("bootloader on " + port)
    time.sleep(0.5)
    cmd = [QMK_BIN + "/avrdude.exe", "-p", "atmega32u4", "-c", "avr109", "-P", port,
           "-U", "flash:w:%s:i" % hex_path.replace("\\", "/")]
    result = subprocess.run(cmd, capture_output=True, text=True)
    tail = (result.stderr or result.stdout).strip().splitlines()[-12:]
    print("\n".join(tail))
    if result.returncode != 0:
        raise SystemExit("avrdude failed (exit %d)." % result.returncode)
    for _ in range(100):
        if find():
            time.sleep(1.5)
            if old_key is not None:
                via = Via()
                if via.get_key(0, 0, 0) == QK_BOOT:
                    via.set_key(0, 0, 0, old_key)
                    print("the VIA keymap survived the flash: corner key put back to 0x%04X" % old_key)
                via.close()
            print("flashed and verified by avrdude; the keyboard is back on USB")
            return
        time.sleep(0.2)
    print("flashed and verified by avrdude; the keyboard has not come back on USB yet")


def wait_for_keyboard(seconds, replug=False):
    deadline = time.time() + seconds
    if replug:
        print("waiting for the half on USB to be unplugged", flush=True)
        while find() and time.time() < deadline:
            time.sleep(0.3)
    print("waiting up to %d s for the keyboard on USB" % seconds, flush=True)
    while time.time() < deadline:
        if find():
            time.sleep(1.5)  # let Windows finish setting the device up
            return
        time.sleep(0.3)
    raise SystemExit("No wired Corne appeared on USB.")


if __name__ == "__main__":
    args = sys.argv[1:]
    for flag in ("--wait", "--replug"):  # --replug: wait for an unplug first, then for a plug-in
        if flag in args:
            i = args.index(flag)
            wait_for_keyboard(int(args[i + 1]), replug=(flag == "--replug"))
            del args[i:i + 2]
    if len(args) == 2 and args[0] == "backup":
        backup(args[1])
    elif len(args) == 2 and args[0] == "flash":
        flash(args[1])
    else:
        raise SystemExit(__doc__)
