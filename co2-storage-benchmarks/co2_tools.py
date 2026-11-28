"""Small helpers for the CO₂ storage benchmark notebook (MIT, © 2026 KAI Water & Energy).

``spe11b_series(group_file_id)`` reads one SPE11B submission's ``spe11b_time_series.csv`` straight out of its zip on
DaRUS (doi:10.18419/DARUS-4750, CC BY 4.0) with HTTP range requests, so the 200 MB zips are never downloaded whole.
"""

import hashlib
import io
import subprocess
import zipfile

import numpy as np

DARUS = "https://darus.uni-stuttgart.de/api"
YEAR_S = 365.0 * 86400.0


def _curl(args, text=False, timeout=300):
    """curl with three tries (the object store's TLS handshake sometimes drops)."""
    import time
    for n in range(3):
        try:
            return subprocess.run(["curl", *args], capture_output=True, text=text, check=True, timeout=timeout).stdout
        except subprocess.CalledProcessError:
            if n == 2:
                raise
            time.sleep(2 + 3 * n)


class RangeFile(io.RawIOBase):
    def __init__(self, url):
        head = _curl(["-sL", "-r", "0-0", "-D", "-", "-o", "/dev/null", "-w", "%{url_effective}", url], text=True, timeout=120)
        self.size = int([ln for ln in head.splitlines() if ln.lower().startswith("content-range")][-1].split("/")[1])
        self.url, self.pos = head.splitlines()[-1].strip(), 0

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.size + off
        return self.pos

    def readinto(self, b):
        n = min(len(b), self.size - self.pos)
        if n <= 0:
            return 0
        data = _curl(["-s", "-r", f"{self.pos}-{self.pos + n - 1}", self.url])
        b[:len(data)] = data
        self.pos += len(data)
        return len(data)


def spe11b_csv(file_id: int, group: str = "", cache: str = "data/spe11b") -> bytes:
    """The submission's time series; kept in ``cache`` (not in the repository) after the first read."""
    from pathlib import Path

    f = Path(cache) / f"{group or file_id}.csv"
    if f.exists():
        return f.read_bytes()
    z = zipfile.ZipFile(io.BufferedReader(RangeFile(f"{DARUS}/access/datafile/{file_id}"), 1 << 16))
    raw = z.read(next(n for n in z.namelist() if n.endswith("spe11b_time_series.csv")))
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(raw)
    return raw


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def read_series(raw: bytes) -> dict:
    lines = raw.decode().splitlines()
    cols = [h.strip().split(" ")[0] for h in lines[0].lstrip("#").split(",")]
    a = np.genfromtxt(io.StringIO("\n".join(lines[1:])), delimiter=",")
    a = a[np.isfinite(a[:, 0])]
    return {k: a[:, i] for i, k in enumerate(cols)}


def value_at(d: dict, col: str, years: float) -> float:
    v = d[col]
    ok = np.isfinite(v)
    return float(np.interp(years, d["t"][ok] / YEAR_S, v[ok]))
