# main.py
# -------
# Run this file to start the app:  python3 main.py
#
# Project structure:
#   config.py   — settings and colours
#   database.py — load and save data from the JSON file
#   stats.py    — calculate batting averages, strike rate, etc.
#   display.py  — all menus and terminal output
#   main.py     — the menu loop (this file)

import sys
import time

from config  import YELLOW, RED, GREEN, CYAN, DIM, BOLD
from database import load_data
from display  import (
    clear_screen, print_header, colorize,
    add_player, log_innings, view_player,
    show_leaderboard, delete_player,
)


def show_menu(data):
    clear_screen()
    print_header()

    num_players = len(data["players"])
    num_matches = len(data["matches"])
    print(colorize(f"  Players: {num_players}  |  Matches: {num_matches}\n", DIM))

    print(colorize("  1.  Add Player",         YELLOW))
    print(colorize("  2.  Log Innings",         YELLOW))
    print(colorize("  3.  View Player Stats",   YELLOW))
    print(colorize("  4.  Leaderboard",         YELLOW))
    print(colorize("  5.  Delete Player",       YELLOW))
    print(colorize("  0.  Exit",                RED))
    print()


def main():
    data = load_data()

    while True:
        show_menu(data)
        choice = input(colorize("  Enter option: ", YELLOW)).strip()

        if   choice == "1": add_player(data)
        elif choice == "2": log_innings(data)
        elif choice == "3": view_player(data)
        elif choice == "4": show_leaderboard(data)
        elif choice == "5": delete_player(data)
        elif choice == "0":
            print(colorize("\n  Goodbye!\n", GREEN, BOLD))
            sys.exit(0)
        else:
            print(colorize("  Invalid option.", RED))
            time.sleep(0.8)


if __name__ == "__main__":
    main()
