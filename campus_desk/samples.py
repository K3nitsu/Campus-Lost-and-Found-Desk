"""Load the demonstration reports into a desk."""

import csv
from pathlib import Path

from .desk import LostAndFoundDesk


def load_samples(desk: LostAndFoundDesk) -> None:
    sample_path = Path(__file__).resolve().parents[1] / "data" / "sample_reports.csv"
    with sample_path.open(encoding="utf-8", newline="") as sample:
        for row in csv.DictReader(sample):
            desk.report(row["name"], row["location"])
