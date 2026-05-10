import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from pipeline.ingest import fetch
from pipeline.transform import transform
from pipeline.load import load

if __name__ == "__main__":
    raw = fetch()
    clean = transform(raw)
    load(clean)
