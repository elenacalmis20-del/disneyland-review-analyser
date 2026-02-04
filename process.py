"""
This module is responsible for processing the data.  It will largely contain functions that will recieve the overall dataset and 
perfrom necessary processes in order to provide the desired result in the desired format.
It is likely that most sections will require functions to be placed in this module.
"""




from __future__ import annotations

import csv
from collections import defaultdict
from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional


@dataclass
class Review:
    branch: str
    rating: float
    year_month: str
    reviewer_location: str


def _safe_float(value: str) -> Optional[float]:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _normalise_branch(value: str) -> str:
    return (value or "").strip()


def _normalise_location(value: str) -> str:
    return (value or "").strip()


def _parse_year_month(value: str) -> Optional[Tuple[int, int]]:
    """
    Accepts strings like:
    - '2014-03'
    - '2014-03-15'
    - '2014/03'
    Returns (year, month) or None if invalid.
    """
    if not value:
        return None

    v = value.strip().replace("/", "-")
    parts = v.split("-")
    if len(parts) < 2:
        return None

    try:
        year = int(parts[0])
        month = int(parts[1])
    except ValueError:
        return None

    if year < 1900 or year > 2100:
        return None
    if month < 1 or month > 12:
        return None

    return year, month


def load_reviews(filepath: str) -> List[Review]:
    """
    Loads Disneyland reviews from CSV.
    Expected columns (case-insensitive):
    Branch, Rating, Year_Month, Reviewer_Location
    """
    reviews: List[Review] = []

    with open(filepath, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            return reviews

        # Map headers case-insensitively
        header_map = {h.lower().strip(): h for h in reader.fieldnames}

        def col(name: str) -> Optional[str]:
            return header_map.get(name.lower())

        branch_col = col("branch")
        rating_col = col("rating")
        ym_col = col("year_month")
        loc_col = col("reviewer_location")

        if not all([branch_col, rating_col, ym_col, loc_col]):
            # If columns not found, still try best-effort with common variants
            branch_col = branch_col or col("park") or col("branch_name")
            rating_col = rating_col or col("score")
            ym_col = ym_col or col("date") or col("yearmonth")
            loc_col = loc_col or col("location") or col("reviewerlocation")

        for row in reader:
            branch = _normalise_branch(row.get(branch_col, "")) if branch_col else ""
            location = _normalise_location(row.get(loc_col, "")) if loc_col else ""
            year_month = (row.get(ym_col, "") if ym_col else "").strip()

            rating_raw = row.get(rating_col, "") if rating_col else ""
            rating = _safe_float(rating_raw)

            if not branch or rating is None:
                continue

            reviews.append(
                Review(
                    branch=branch,
                    rating=rating,
                    year_month=year_month,
                    reviewer_location=location or "Unknown",
                )
            )

    return reviews


# -------------------------
# Section A: View Data
# -------------------------

def get_reviews_for_park(reviews: List[Review], park: str) -> List[Review]:
    park = park.strip()
    return [r for r in reviews if r.branch == park]


def count_reviews_by_park_and_location(reviews: List[Review]) -> Dict[str, Dict[str, int]]:
    """
    Returns:
    {
      "Disneyland_HongKong": {"USA": 12, "UK": 5, ...},
      ...
    }
    """
    counts: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for r in reviews:
        counts[r.branch][r.reviewer_location] += 1
    return {b: dict(loc_counts) for b, loc_counts in counts.items()}


def average_score_by_park_and_year(reviews: List[Review], park: str, year: int) -> float:
    ratings: List[float] = []
    for r in reviews:
        if r.branch != park:
            continue
        ym = _parse_year_month(r.year_month)
        if ym and ym[0] == year:
            ratings.append(r.rating)

    if not ratings:
        return 0.0
    return sum(ratings) / len(ratings)


def average_score_per_park_by_location(reviews: List[Review]) -> Dict[str, Dict[str, float]]:
    """
    Returns:
    {
      "Disneyland_HongKong": {"USA": 4.12, "UK": 3.88, ...},
      ...
    }
    """
    totals: Dict[str, Dict[str, float]] = defaultdict(lambda: defaultdict(float))
    counts: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))

    for r in reviews:
        totals[r.branch][r.reviewer_location] += r.rating
        counts[r.branch][r.reviewer_location] += 1

    result: Dict[str, Dict[str, float]] = {}
    for branch, loc_totals in totals.items():
        result[branch] = {}
        for loc, total in loc_totals.items():
            c = counts[branch][loc]
            result[branch][loc] = (total / c) if c else 0.0

    return result


# -------------------------
# Section B: Visualise Data
# -------------------------

def count_reviews_by_park(reviews: List[Review]) -> Dict[str, int]:
    counts: Dict[str, int] = defaultdict(int)
    for r in reviews:
        counts[r.branch] += 1
    return dict(counts)


def top_10_locations_by_avg_rating(reviews: List[Review], park: str) -> List[Tuple[str, float]]:
    totals: Dict[str, float] = defaultdict(float)
    counts: Dict[str, int] = defaultdict(int)

    for r in reviews:
        if r.branch != park:
            continue
        loc = r.reviewer_location or "Unknown"
        totals[loc] += r.rating
        counts[loc] += 1

    avgs = []
    for loc, total in totals.items():
        avgs.append((loc, total / counts[loc]))

    avgs.sort(key=lambda x: x[1], reverse=True)
    return avgs[:10]


def average_rating_by_month_for_park(reviews: List[Review], park: str) -> Dict[int, float]:
    """
    Returns: {1: avg, 2: avg, ..., 12: avg} for that park.
    Ignores rows with invalid Year_Month format.
    """
    totals: Dict[int, float] = defaultdict(float)
    counts: Dict[int, int] = defaultdict(int)

    for r in reviews:
        if r.branch != park:
            continue
        ym = _parse_year_month(r.year_month)
        if not ym:
            continue
        month = ym[1]
        totals[month] += r.rating
        counts[month] += 1

    result: Dict[int, float] = {}
    for month in range(1, 13):
        if counts.get(month, 0) == 0:
            continue
        result[month] = totals[month] / counts[month]

    return result


# -------------------------
# Section C: Export Data
# -------------------------

def export_summary_by_branch(reviews: List[Review]) -> List[Dict[str, object]]:
    """
    Produces a simple summary to export:
    [
      {"Branch": "...", "TotalReviews": 123, "AverageRating": 4.02},
      ...
    ]
    """
    totals: Dict[str, float] = defaultdict(float)
    counts: Dict[str, int] = defaultdict(int)

    for r in reviews:
        totals[r.branch] += r.rating
        counts[r.branch] += 1

    summary: List[Dict[str, object]] = []
    for branch in sorted(counts.keys()):
        c = counts[branch]
        avg = (totals[branch] / c) if c else 0.0
        summary.append(
            {
                "Branch": branch,
                "TotalReviews": c,
                "AverageRating": round(avg, 2),
            }
        )

    return summary