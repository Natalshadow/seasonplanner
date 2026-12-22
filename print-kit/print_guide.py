#!/usr/bin/env python3
"""Interactive step-by-step printing guide for the Winter 2026-27 print kit.

Run with Python 3:  python print_guide.py
The PDFs are expected next to this script. Press Enter to advance between steps.
Uses the single print_all.pdf file with the printer's manual odd/even page setting.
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
    print("You will print ONE file twice: once for odd pages, once for even pages,")
    print("always with the same stack of paper.")
    input("\nPress Enter to start...")

    section("STEP 1 - Print settings and odd pages (front sides)")
    print("In your printer dialog choose:")
    print("  - Paper: A4")
    print("  - Scale: Actual size / 100% (NOT 'fit to page')")
    print("  - Single-sided")
    print("  - Pages: ODD pages only")
    pause(f"Open {HERE / 'print_all.pdf'} and print its odd pages")
    print("This prints file pages 1, 3, 5, ... = all 32 front sides (32 sheets).")

    section("STEP 2 - Even pages (back sides), same stack")
    print("Do NOT reshuffle or flip the stack manually beyond what your printer")
    print("manual duplex instructions say. Keep the same printed stack.")
    print("In the printer dialog choose:  Pages: EVEN pages only")
    pause(f"Print the even pages of {HERE / 'print_all.pdf'} onto the same stack")
    print("This prints file pages 2, 4, 6, ... = all 32 back sides.")

    section("STEP 3 - Check the back of sheet 1")
    while True:
        choice = input(
            "\nLook at the back of the first sheet:\n"
            "  [c] back is correct (page 2 content, upright when turned like a book page)\n"
            "  [u] back is upside down\n"
            "  [m] back is mirrored\n"
            "Your choice: "
        ).strip().lower()
        if choice == "c":
            break
        if choice == "u":
            print(f"Redo STEP 2 using the even pages of {HERE / 'print_all_rot180.pdf'} instead.")
            pause("Redo the even-page pass with print_all_rot180.pdf")
        elif choice == "m":
            print("Flip the whole stack the other way (over the top edge instead of the side)")
            print("and redo STEP 2 with the even pages of print_all.pdf.")
            pause("Redo the even-page pass, flipped the other way")
        else:
            print("Please answer c, u or m.")

    section("STEP 4 - Cut out the notebook pages")
    print("  - Cut each 5.1 x 7.5 in page out on the crop marks.")
    print("  - Cut the middle of each A4 sheet on the dashed line (there is a gap).")
    print("  - Rotate every cut page 90 degrees clockwise so all headers are upright.")
    print("  - Each finished page must measure exactly 5.1 x 7.5 in.")
    pause("Cut all sheets and rotate the pages")

    section("STEP 5 - Stack the pages in reading order")
    print("Because the leaves are cut individually (not folded signatures), order is simply 1, 2, 3, 4...")
    print("On each printed side (rotated upright), the left page is earlier than the right page.")
    print("For each A4 sheet, in sheet order 1 to 32:")
    print("  1. bottom-slot leaf (the earlier leaf)")
    print("  2. top-slot leaf (the later leaf)")
    print("Each sheet's top margin labels which notebook pages are in each slot.")
    pause("Stack all leaves in that order")

    section("STEP 6 - Bind the spine")
    print("With all 64 leaves aligned, bind along the LEFT spine:")
    print("  - Stapler: 2 staples, near the top and bottom, or")
    print("  - Thread: punch 3 holes and sew through them.")
    pause("Staple or thread the spine")

    section("DONE")
    print("Your Winter 2026-27 season planner is ready. Enjoy!")


if __name__ == "__main__":
    main()
