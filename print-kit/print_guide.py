#!/usr/bin/env python3
"""Interactive step-by-step printing guide for the Winter 2026-27 print kit.

Run with Python 3:  python print_guide.py
The PDFs are expected next to this script. Press Enter to advance between steps.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent


def section(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def pause(message):
    input(f"\n{message}\nPress Enter when you are done...")


def main():
    section("WINTER 2026-27 HOBONICHI PRINT GUIDE")
    print("Files folder:", HERE)
    print("You need: A4 paper, a printer, scissors or a craft knife,")
    print("and a stapler or needle + thread for binding.")
    input("\nPress Enter to start...")

    section("STEP 1 - Print settings and odd pages (front side)")
    print("In your printer dialog choose:")
    print("  - Paper: A4")
    print("  - Scale: Actual size / 100% (NOT 'fit to page')")
    print("  - Pages: all, single-sided")
    pause(f"Open and print all of {HERE / 'print_odd.pdf'}")

    section("STEP 2 - One-sheet duplex test (back side)")
    print("Manual duplex flip direction differs between printers, so test one sheet first.")
    even_file = "print_even.pdf"
    while True:
        pause(f"Take one printed sheet, reload it for the back side, and print page 1 of {HERE / even_file}")
        choice = input(
            "\nCheck the back of the test sheet:\n"
            "  [u] back is upside down\n"
            "  [m] back is mirrored\n"
            "  [c] back is correct\n"
            "Your choice: "
        ).strip().lower()
        if choice == "u":
            even_file = "print_even_rot180.pdf"
            print("Using print_even_rot180.pdf from now on. Reload the same test sheet and try again.")
        elif choice == "m":
            print("Flip the sheets the other way (over the top edge instead of the side) and try again.")
        elif choice == "c":
            break
        else:
            print("Please answer u, m or c.")

    section("STEP 3 - Print the remaining even pages")
    pause(f"Print the remaining pages of {HERE / even_file}, skipping the test page you already printed")

    section("STEP 4 - Cut out the notebook pages")
    print("  - Cut each 5.1 x 7.5 in page out on the crop marks.")
    print("  - Cut the middle of each A4 sheet on the dashed line (there is a gap).")
    print("  - Rotate every cut page 90 degrees clockwise so all headers are upright.")
    print("  - Each finished page must measure exactly 5.1 x 7.5 in.")
    pause("Cut all sheets and rotate the pages")

    section("STEP 5 - Stack the pages in reading order")
    print("Because the leaves are cut individually (not folded signatures), order is simply 1, 2, 3, 4...")
    print("For each A4 sheet, in sheet order:")
    print("  1. top-slot leaf (odd page on front, even page on back)")
    print("  2. bottom-slot leaf")
    print("The top margin of each sheet labels which notebook pages are in each slot.")
    pause("Stack all leaves in that order")

    section("STEP 6 - Bind the spine")
    print("With all leaves aligned, bind along the LEFT spine:")
    print("  - Stapler: 2 staples, near the top and bottom, or")
    print("  - Thread: punch 3 holes and sew through them.")
    pause("Staple or thread the spine")

    section("DONE")
    print("Your Winter 2026-27 season planner is ready. Enjoy!")


if __name__ == "__main__":
    main()
