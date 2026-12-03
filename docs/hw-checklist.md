# Hardware verification checklist

Items that host tests cannot verify, with the procedure and, once run, the date, the board or phone and the result. A milestone adds an item here when it ships something that needs a board to check.

**2026-11-30: the earlier list (items 1-89) is closed.** Both boards (Waveshare ESP32-S3-ePaper-1.54 V2 and ostb-xiaozhi-3st) run the released firmware daily without issues, so the user closed the open items. The full list with its procedures and recorded results is in git history (`git log -- docs/hw-checklist.md`); the "checklist N" references in older docs and code comments point there. New items start at 90.

Daily use does not exercise the failure paths. If one of these matters for a change, add it back as an item:

- firmware updates: rollback after a failed self-check, a power cut during a download or install;
- asset uploads cut off by a reset or a power cut;
- battery accuracy against a multimeter, and measured drain or current figures.

| # | Item | From | Procedure | Result |
| --- | --- | --- | --- | --- |
| 90 | Saved networks and paired phones from the phone (contract 0.19.0) | [M9](milestone-notes/M9.md) | Both boards, with an Android phone or the test client over BLE (`tools/test_client --ble ADDRESS run`, flows `wifi_list` and `bonds`, which change nothing but the test client's bond name): `WIFI_LIST` lists the saved networks newest first, also right after a `WIFI_SET`; `BONDS_LIST` marks the linked phone; `BOND_SET_NAME` shows the name on the board's Paired phones page (Vietnamese letters too, a 32-byte name fits or is cut cleanly); the same id after a reboot and after quiet hours switched Bluetooth off; `BOND_FORGET` of another phone; `BOND_FORGET` of the linked phone: the phone gets `OK`, then the link ends and the bond is gone (the phone then needs its own bond removed); a fourth phone replacing the oldest takes the oldest's name away. | |
