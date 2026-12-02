"""ingest.py
Utilities to load the sample graph and (optionally) download the full SNAP email-Eu-core dataset.
"""
import os
import gzip
import shutil
import pandas as pd
from pathlib import Path

SNAP_URL = "https://snap.stanford.edu/data/email-Eu-core.txt.gz"
DEFAULT_RAW = Path(__file__).resolve().parents[1] / "data" / "raw"

def download_snap_email_eu_core(dest_dir=None, timeout=30):
    """Download the official email-Eu-core dataset from SNAP and unpack it.
    NOTE: this function uses requests; if your environment blocks network access,
    run the wget command in the README manually.
    """
    import requests
    dest_dir = Path(dest_dir or DEFAULT_RAW)
    dest_dir.mkdir(parents=True, exist_ok=True)
    gz_path = dest_dir / "email-Eu-core.txt.gz"
    txt_path = dest_dir / "email-Eu-core.txt"
    print(f"Downloading {SNAP_URL} to {gz_path} ...")
    r = requests.get(SNAP_URL, stream=True, timeout=timeout)
    r.raise_for_status()
    with open(gz_path, "wb") as f:
        for chunk in r.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
    # unpack
    import gzip
    with gzip.open(gz_path, "rb") as f_in:
        with open(txt_path, "wb") as f_out:
            shutil.copyfileobj(f_in, f_out)
    print("Downloaded and unpacked to", txt_path)
    return txt_path

def load_edge_list(path=None, directed=False, comment_prefix="#"):
    path = Path(path or (DEFAULT_RAW / "email-Eu-core-sample.csv"))
    # SNAP text files are whitespace-delimited; bundled CSV files use commas.
    sep = "," if path.suffix.lower() == ".csv" else r"\s+"
    df = pd.read_csv(path, sep=sep, comment=comment_prefix, header=None, dtype=str)
    if len(df.columns) not in (2, 3):
        raise ValueError("Expected source, target and optional weight")
    if len(df) and list(df.iloc[0, :2]) == ["source", "target"]:
        df = df.iloc[1:].reset_index(drop=True)
    df.columns = ["source", "target"] + (["weight"] if len(df.columns) == 3 else [])
    if df.isna().any().any():
        raise ValueError("Incomplete edge list")
    for col in ("source", "target"):
        numeric = pd.to_numeric(df[col], errors="coerce")
        if numeric.notna().all():
            df[col] = numeric
    if "weight" in df:
        df["weight"] = pd.to_numeric(df["weight"], errors="raise")
    return df

if __name__ == "__main__":
    print("ingest utilities. Use download_snap_email_eu_core() to fetch the full dataset or load_edge_list() to load sample.")
