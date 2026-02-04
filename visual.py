"""
This module is responsible for visualising the data using Matplotlib.
Any visualisations should be generated via functions in this module.
"""

from __future__ import annotations

from typing import Dict, List, Tuple

import matplotlib.pyplot as plt


def pie_reviews_by_park(counts: Dict[str, int]) -> None:
    if not counts:
        print("No data available for pie chart.")
        return

    labels = list(counts.keys())
    values = list(counts.values())

    plt.figure()
    plt.title("Number of Reviews per Park")
    plt.pie(values, labels=labels, autopct="%1.1f%%")
    plt.show()


def bar_top10_locations(top10: List[Tuple[str, float]], park: str) -> None:
    if not top10:
        print("No data available for bar chart.")
        return

    locations = [x[0] for x in top10]
    avgs = [x[1] for x in top10]

    plt.figure()
    plt.title(f"Top 10 Locations by Avg Rating ({park})")
    plt.bar(locations, avgs)
    plt.xticks(rotation=45, ha="right")
    plt.ylabel("Average Rating")
    plt.tight_layout()
    plt.show()


def bar_avg_rating_by_month(month_avgs: Dict[int, float], park: str) -> None:
    if not month_avgs:
        print("No valid month data found (Year_Month may be missing/invalid).")
        return

    months = sorted(month_avgs.keys())
    avgs = [month_avgs[m] for m in months]

    plt.figure()
    plt.title(f"Average Rating by Month ({park})")
    plt.bar([str(m) for m in months], avgs)
    plt.xlabel("Month")
    plt.ylabel("Average Rating")
    plt.tight_layout()
    plt.show()