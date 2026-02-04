"""
TUI is short for Text-User Interface. This module is responsible for communicating with the user.
The functions in this module will display information to the user and/or retrieve a response from the user.
Each function in this module should utilise any parameters and perform user input/output.
A function may also need to format and/or structure a response e.g. return a list, tuple, etc.
Any errors or invalid inputs should be handled appropriately.
Please note that you do not need to read the data file or perform any other such processing in this module.
"""

from __future__ import annotations

from typing import Dict, List


PARK_OPTIONS = ["Disneyland_HongKong", "Disneyland_California", "Disneyland_Paris"]


def _line() -> None:
    print("-" * 50)


def get_choice() -> str:
    return input("> ").strip().upper()


# ---------------- Main menu ----------------

def display_main_menu() -> None:
    _line()
    print("Please enter the letter which corresponds with your desired menu choice:")
    print("[A] View Data")
    print("[B] Visualise Data")
    print("[C] Export Data")
    print("[X] Exit")
    _line()


def confirm_main_choice(choice: str) -> None:
    if choice == "A":
        print("You have chosen option A - View Data")
    elif choice == "B":
        print("You have chosen option B - Visualise Data")
    elif choice == "C":
        print("You have chosen option C - Export Data")
    elif choice == "X":
        print("Exiting program...")
    else:
        print("Invalid menu choice. Please try again.")


# ---------------- Section A submenu ----------------

def display_view_data_submenu() -> None:
    _line()
    print("A: View Data")
    print("Please enter one of the following options:")
    print("[A] View Reviews by Park")
    print("[B] Number of Reviews by Park and Reviewer Location")
    print("[C] Average Score per Year by Park")
    print("[D] Average Score per Park by Reviewer Location")
    print("[X] Back")
    _line()


def confirm_view_subchoice(choice: str) -> None:
    if choice == "A":
        print("You have chosen option A - View Reviews by Park")
    elif choice == "B":
        print("You have chosen option B - Reviews by Park and Reviewer Location")
    elif choice == "C":
        print("You have chosen option C - Average Score per Year by Park")
    elif choice == "D":
        print("You have chosen option D - Avg Score per Park by Reviewer Location")
    elif choice == "X":
        print("Returning to main menu...")
    else:
        print("Invalid submenu choice. Please try again.")


# ---------------- Section B submenu ----------------

def display_visualise_data_submenu() -> None:
    _line()
    print("B: Visualise Data")
    print("Please enter one of the following options:")
    print("[A] Most reviewed Parks (Pie chart)")
    print("[B] Park Ranking by Nationality (Top 10 locations by avg rating)")
    print("[C] Most Popular Month by Park (Avg rating by month)")
    print("[X] Back")
    _line()


def confirm_visual_subchoice(choice: str) -> None:
    if choice == "A":
        print("You have chosen option A - Most reviewed Parks")
    elif choice == "B":
        print("You have chosen option B - Park Ranking by Nationality")
    elif choice == "C":
        print("You have chosen option C - Most Popular Month by Park")
    elif choice == "X":
        print("Returning to main menu...")
    else:
        print("Invalid submenu choice. Please try again.")


# ---------------- Inputs ----------------

def ask_park() -> str:
    while True:
        print("\nWhich park do you want to view?")
        print(f"Options: {', '.join(PARK_OPTIONS)}")
        park = input("> ").strip()
        if park in PARK_OPTIONS:
            return park
        print("Invalid park name. Please type it exactly as shown.")


def ask_year() -> int:
    while True:
        year_str = input("\nEnter year (e.g., 2019): ").strip()
        if year_str.isdigit() and len(year_str) == 4:
            return int(year_str)
        print("Invalid year. Please enter a 4-digit year.")


# ---------------- Output formatting ----------------

def display_reviews_for_park(park: str, park_reviews: List[object]) -> None:
    print(f"\nShowing reviews for: {park}")
    print(f"Total reviews found: {len(park_reviews)}\n")

    if len(park_reviews) == 0:
        print("No reviews found for that park.\n")
        return

    # Show first 10 only to keep output readable
    for r in park_reviews[:10]:
        # Works with both dataclass Review and dict-like
        rating = getattr(r, "rating", None)
        ym = getattr(r, "year_month", None)
        loc = getattr(r, "reviewer_location", None)
        print(f"Rating: {rating} | Year_Month: {ym} | Location: {loc}")

    if len(park_reviews) > 10:
        print("\n(Showing first 10 reviews only...)\n")


def display_review_count_by_park_and_location(counts: Dict[str, Dict[str, int]]) -> None:
    print("\nNumber of reviews per park by reviewer location:\n")
    for park, locs in counts.items():
        print(f"--- {park} ---")
        # Top 10 locations by count
        for loc, num in sorted(locs.items(), key=lambda x: x[1], reverse=True)[:10]:
            print(f"{loc}: {num}")
        print()


def display_average_score(park: str, year: int, avg: float) -> None:
    if avg == 0:
        print(f"\nNo reviews found for {park} in {year}.\n")
    else:
        print(f"\nAverage rating for {park} in {year}: {avg:.2f}\n")


def display_avg_score_per_park_by_location(avg_data: Dict[str, Dict[str, float]]) -> None:
    print("\nAverage score per park by reviewer location:\n")
    for park, locs in avg_data.items():
        print(f"--- {park} ---")
        for loc, avg in sorted(locs.items(), key=lambda x: x[1], reverse=True)[:10]:
            print(f"{loc}: {avg:.2f}")
        print()


# ---------------- Export menu ----------------

def display_export_menu() -> None:
    _line()
    print("Export Data - choose format:")
    print("[1] TXT")
    print("[2] CSV")
    print("[3] JSON")
    print("[X] Back")
    _line()


def get_export_format() -> str:
    """
    Returns one of: 'TXT', 'CSV', 'JSON', 'X'
    """
    while True:
        display_export_menu()
        choice = input("> ").strip().upper()

        if choice == "1":
            return "TXT"
        if choice == "2":
            return "CSV"
        if choice == "3":
            return "JSON"
        if choice == "X":
            return "X"

        print("Invalid choice. Please try again.")


