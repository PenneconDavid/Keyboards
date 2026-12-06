# HPD v2 layer sheets

`propose_v5.py` draws one dark sheet per layer of the current keymap into `proposal-v5/` and writes
`proposal-v5/mapping-proposal.json`, which `scripts/generate-hpd-v5.py` turns into the firmware.
It starts from `proposal-v4/mapping-proposal.json` (the previous approved mapping, also used by
`scripts/verify-hpd-v5.py`). `render_review.py` holds the shared drawing code and reads
`../hpd_v2_gaming.vil`.

For a new version: copy `propose_v5.py` to `propose_v6.py`, base it on `proposal-v5`, draw, get
David's approval, then build. Older proposals (v2 to v4 pictures) are in git at tag
`before-cleanup-2026-12-06`.
