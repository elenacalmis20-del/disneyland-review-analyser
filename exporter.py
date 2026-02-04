from __future__ import annotations

import csv
import json
from abc import ABC, abstractmethod
from typing import Any, Dict, List


class Exporter(ABC):
    @abstractmethod
    def export(self, data: List[Dict[str, Any]], filepath: str) -> None:
        pass


class TxtExporter(Exporter):
    def export(self, data: List[Dict[str, Any]], filepath: str) -> None:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("Disneyland Export Summary\n")
            f.write("=" * 30 + "\n\n")

            for row in data:
                branch = row.get("Branch", "")
                total = row.get("TotalReviews", "")
                avg = row.get("AverageRating", "")
                f.write(f"Branch: {branch}\n")
                f.write(f"  TotalReviews: {total}\n")
                f.write(f"  AverageRating: {avg}\n\n")


class CsvExporter(Exporter):
    def export(self, data: List[Dict[str, Any]], filepath: str) -> None:
        fieldnames = ["Branch", "TotalReviews", "AverageRating"]
        with open(filepath, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for row in data:
                writer.writerow(
                    {
                        "Branch": row.get("Branch", ""),
                        "TotalReviews": row.get("TotalReviews", ""),
                        "AverageRating": row.get("AverageRating", ""),
                    }
                )


class JsonExporter(Exporter):
    def export(self, data: List[Dict[str, Any]], filepath: str) -> None:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)


def get_exporter(fmt: str) -> Exporter:
    fmt = fmt.strip().upper()

    if fmt == "TXT":
        return TxtExporter()
    if fmt == "CSV":
        return CsvExporter()
    if fmt == "JSON":
        return JsonExporter()

    raise ValueError(f"Unsupported export format: {fmt}")