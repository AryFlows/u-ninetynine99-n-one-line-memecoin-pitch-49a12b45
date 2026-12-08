import os as _os

COIN_NAME = "MicrowaveSecond"
TICKER = "$0:01"
PITCH = "the first coin backed one-to-one by the last second nobody lets finish, so every holder stops one beep before disaster."
ENTRY = f"{COIN_NAME} ({TICKER}): {PITCH}"

_out_dir = _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
_os.makedirs(_out_dir, exist_ok=True)
with open(_os.path.join(_out_dir, "entry.txt"), "w", encoding="utf-8") as _fh:
    _fh.write(ENTRY)
