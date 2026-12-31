"""Tie every result to the exact data and settings it came from."""
import hashlib
import json

import numpy as np
import pandas as pd


def fingerprint(*parts):
    """Short hash of tables, arrays and settings; any changed value changes it."""
    h = hashlib.sha256()
    for p in parts:
        if isinstance(p, (pd.DataFrame, pd.Series)):
            h.update(pd.util.hash_pandas_object(p).to_numpy().tobytes())
        elif isinstance(p, np.ndarray) and p.dtype != object:
            h.update(str((p.dtype, p.shape)).encode() + p.tobytes())
        elif isinstance(p, np.ndarray):
            h.update(pd.util.hash_array(p, categorize=False).tobytes())
        else:
            h.update(json.dumps(p, sort_keys=True).encode())
        h.update(b"|")
    return h.hexdigest()[:12]


def finished(path, key, version):
    """Keys of the runs in a results file that were made with this version; others have to be repeated."""
    if not path.exists():
        return set()
    rows = map(json.loads, path.read_text().splitlines())
    return {tuple(r[k] for k in key) for r in rows if r.get("version") == version}


def one_version(d, column):
    """Stop when rows of different data or settings would be compared."""
    found = set(d[column].astype(object).where(d[column].notna(), None)) if column in d else {None}
    if len(found) != 1 or None in found:
        raise ValueError(f"rows with different or missing {column}: {found}; remove the outdated rows and rerun")
