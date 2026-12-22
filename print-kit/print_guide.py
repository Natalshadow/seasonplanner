#!/usr/bin/env python3
"""Interactive step-by-step printing guide for the Winter 2026-27 print kit.

Run with Python 3:  python print_guide.py
The PDFs are expected next to this script. Press Enter to advance between steps.
Saddle-stitch booklet: print one file twice (odd = outer sides, even = inner sides),
fold the sheets, nest them and staple through the middle fold.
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
    print("You will print ONE file twice: odd pages = outer sides,")
    print("even pages = inner sides, always with the same stack.")
    print("Then fold, nest and staple through the middle fold.")
    input("\nPress Enter to start...")

    section("STEP 1 - Print settings and outer sides (odd pages)")
    print("In your printer dialog choose:")
    print("  - Paper: A4, LANDSCAPE orientation")
    print("  - Scale: Actual size / 100% (NOT 'fit to page')")
    print("  - Single-sided")
    print("  - Pages: ODD pages only")
    pause(f"Open {HERE / 'print_all.pdf'} and print its odd pages")
    print("This prints file pages 1, 3, 5, ... = all 32 outer sides (32 sheets).")

    section("STEP 2 - Inner sides (even pages), same stack")
    print("Keep the same printed stack.")
    print("In the printer dialog choose:  Pages: EVEN pages only")
    pause(f"Print the even pages of {HERE / 'print_all.pdf'} onto the same stack")
    print("This prints file pages 2, 4, 6, ... = all 32 inner sides.")

    section("STEP 3 - Test by folding sheet 1")
    print("Fold sheet 1 on the dashed middle line.")
    print("Outside should show: 128 | 1   Inside should show: 2 | 127, all upright.")
    while True:
        choice = input(
            "\nCheck the folded sheet 1:\n"
            "  [c] correct\n"
            "  [u] inner side is upside down\n"
            "  [m] inner side is mirrored\n"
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

    section("STEP 4 - Fold all sheets")
    print("Fold every sheet on the dashed middle line.")
    pause("Fold all 32 sheets")

    section("STEP 5 - Trim to notebook size")
    print("Trim each folded sheet on the crop marks to exactly 5.1 x 7.5 in.")
    print("The excess A4 margins are cut away.")
    pause("Trim all sheets")

    section("STEP 6 - Nest and staple through the middle fold")
    print("Nest the sheets in order: sheet 1 outermost, sheet 32 innermost.")
    print("Staple through the middle fold: 2 staples (top and bottom of the fold),")
    print("or thread through 3 holes along the fold.")
    pause("Nest the sheets and staple/thread the middle fold")

    section("DONE")
    print("Your Winter 2026-27 season planner is ready. Add your own covers and enjoy!")


if __name__ == "__main__":
    main()
