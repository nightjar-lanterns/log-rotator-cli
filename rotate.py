import gzip
import shutil
from pathlib import Path

def compress_log(src: Path) -> Path:
    dst = src.with_suffix(src.suffix + ".gz")
    with src.open("rb") as f_in, gzip.open(dst, "wb") as f_out:
        shutil.copyfileobj(f_in, f_out)
    return dst
