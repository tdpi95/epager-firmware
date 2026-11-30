# Hardware verification checklist

Items that host tests cannot verify, with the procedure and, once run, the date, the board or phone and the result. A milestone adds an item here when it ships something that needs a board to check.

**2026-11-30: the earlier list (items 1-89) is closed.** Both boards (Waveshare ESP32-S3-ePaper-1.54 V2 and ostb-xiaozhi-3st) run the released firmware daily without issues, so the user closed the open items. The full list with its procedures and recorded results is in git history (`git log -- docs/hw-checklist.md`); the "checklist N" references in older docs and code comments point there. New items start at 90.

Daily use does not exercise the failure paths. If one of these matters for a change, add it back as an item:

- firmware updates: rollback after a failed self-check, a power cut during a download or install;
- asset uploads cut off by a reset or a power cut;
- battery accuracy against a multimeter, and measured drain or current figures.

| # | Item | From | Procedure | Result |
| --- | --- | --- | --- | --- |
