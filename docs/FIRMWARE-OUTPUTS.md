# OLED work from this chat

> Written 2026-10-18 about that day's OLED cleanup. For where each keyboard's current firmware is, see the root `README.md`. The wired Corne files named below moved to `firmware-out/wired-corne/` on 2026-12-04.

Cleanup is limited to files created during this chat. Existing user files remain in their
original locations, including the HPD/Vial bundle, photo, original Corne firmware, options
note and flash guide in `firmware-out/`.

The approved Corne image remains
[`crkbd_rev1_keebv2_v4-1_oled-luna-cards-orientation-fix.hex`](../firmware-out/wired-corne/crkbd_rev1_keebv2_v4-1_oled-luna-cards-orientation-fix.hex).
The HPD/Vial file is restored at `firmware-out/hpd-v2/hpd_v2_gaming.vil`.
Both files retain their original checksums.

- [Flash guide](../firmware-out/wired-corne/FLASH-WIRED-CORNE.md) and [OLED build report](OLED-FIRMWARE-BUILD.md).
- [OLED previews/tools](oled-previews/README.md) and [verification](oled-previews/verification/README.md).
- Chat-created logs, ELF files, checksums and manifests: `docs/builds/wired-corne/2026-10-18/`.
- Superseded chat-created OLED candidates: `archive/firmware/wired-corne/2026-10-18/`.

The move inventory records the cleanup and the reversed moves of pre-existing files.
The broad cleanup-only additions to the project's AGENTS.md and README.md were removed.
No firmware binaries were edited, no files were discarded, and no flashing was performed.
