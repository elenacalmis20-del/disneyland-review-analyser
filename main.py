"""
This module is responsible for the overall program flow. It controls how the user interacts with the
program and how the program behaves. It uses the other modules to interact with the user, carry out
processing, and for visualising information.

Note:   any user input/output should be done in the module 'tui'
        any processing should be done in the module 'process'
        any visualisation should be done in the module 'visual'
"""
"""
main.py
Entry point for the Disneyland Reviews project.

Main Menu:
[A] View Data
[B] Visualise Data
[C] Export Data (Task 14)
[X] Exit
"""

import process
import tui
import visual
import exporter


def main() -> None:
    """Main entry point for the Disneyland Reviews program."""
    # Load data once at start
    reviews = process.load_reviews("data/disneyland_reviews.csv")
    print("-" * 30)
    print("Disneyland Review Analyser")
    print("-" * 30)
    print("Finished reading in the dataset.")
    print(f"Rows in dataset: {len(reviews)}")
    print()

    while True:
        # ------------------- Main menu -------------------
        tui.display_main_menu()
        choice = tui.get_choice()
        tui.confirm_main_choice(choice)

        # ------------------- A: View Data -------------------
        if choice == "A":
            while True:
                tui.display_view_data_submenu()
                sub_choice = tui.get_choice()
                tui.confirm_view_subchoice(sub_choice)

                if sub_choice == "A":
                    park = tui.ask_park()
                    park_reviews = process.get_reviews_for_park(reviews, park)
                    tui.display_reviews_for_park(park, park_reviews)

                elif sub_choice == "B":
                    counts = process.count_reviews_by_park_and_location(reviews)
                    tui.display_review_count_by_park_and_location(counts)

                elif sub_choice == "C":
                    park = tui.ask_park()
                    year = tui.ask_year()
                    avg = process.average_score_by_park_and_year(reviews, park, year)
                    tui.display_average_score(park, year, avg)

                elif sub_choice == "D":
                    avg_data = process.average_score_per_park_by_location(reviews)
                    tui.display_avg_score_per_park_by_location(avg_data)

                elif sub_choice == "X":
                    break

                else:
                    print("Invalid submenu choice. Please try again.")

        # ------------------- B: Visualise Data -------------------
        elif choice == "B":
            while True:
                tui.display_visualise_data_submenu()
                sub_choice = tui.get_choice()
                tui.confirm_visual_subchoice(sub_choice)

                if sub_choice == "A":
                    counts = process.count_reviews_by_park(reviews)
                    visual.pie_reviews_by_park(counts)

                elif sub_choice == "B":
                    park = tui.ask_park()
                    top10 = process.top_10_locations_by_avg_rating(reviews, park)
                    visual.bar_top10_locations(top10, park)

                elif sub_choice == "C":
                    park = tui.ask_park()
                    month_avgs = process.average_rating_by_month_for_park(reviews, park)
                    visual.bar_avg_rating_by_month(month_avgs, park)

                elif sub_choice == "X":
                    break

                else:
                    print("Invalid submenu choice. Please try again.")

        # ------------------- C: Export Data (Task 14) -------------------
        elif choice == "C":
            while True:
                fmt = tui.get_export_format()  # must return "TXT" / "CSV" / "JSON" or "X"
                if fmt == "X":
                    break

                summary = process.export_summary_by_branch(reviews)
                filename = f"disney_export.{fmt.lower()}"

                exp = exporter.get_exporter(fmt)
                exp.export(summary, filename)

                print(f"\nExport complete ✅ File saved as: {filename}\n")
                break

        # ------------------- X: Exit -------------------
        elif choice == "X":
            print("Exiting program...")
            break

        else:
            print("Invalid menu choice. Please try again.")


if __name__ == "__main__":
    main()