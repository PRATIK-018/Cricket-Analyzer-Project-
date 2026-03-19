# display.py
# ----------
# All terminal printing: colours, input prompts, and menu screens.


import os
from datetime import datetime
from tabulate import tabulate

from config import RESET, BOLD, DIM, YELLOW, GREEN, CYAN, RED, WHITE
from database import save_data, get_player_matches
from stats import calculate_stats


# ── Colour helper ──────────────────────────────

def colorize(text, *codes):
    # Wrap text in colour codes so it prints coloured in the terminal.
    # Example: colorize("Hello", GREEN, BOLD)  ->  bold green text
    return "".join(codes) + str(text) + RESET


# ── Screen helpers ─────────────────────────────

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def print_header():
    print()
    print(colorize("=========================================", CYAN, BOLD))
    print(colorize("      CRICKET STATS ANALYZER  v2.0      ", CYAN, BOLD))
    print(colorize("=========================================", CYAN, BOLD))
    print()

def wait_for_enter():
    input(colorize("\n  Press Enter to continue...", DIM))


# ── Input helpers ──────────────────────────────

def ask_text(prompt, required=True):
    # Ask the user to type text. Keeps asking if the field is required and left blank.
    while True:
        answer = input(colorize(f"  {prompt}: ", YELLOW)).strip()
        if answer:
            return answer
        if not required:
            return ""
        print(colorize("  This field is required.", RED))


def ask_number(prompt, minimum=0, maximum=9999, default=None):
    # Ask the user to type a whole number within a range.
    # If a default is given, pressing Enter uses it.
    while True:
        hint = f" [{default}]" if default is not None else ""
        raw  = input(colorize(f"  {prompt}{hint}: ", YELLOW)).strip()

        if raw == "" and default is not None:
            return default
        try:
            number = int(raw)
            if minimum <= number <= maximum:
                return number
            print(colorize(f"  Enter a number between {minimum} and {maximum}.", RED))
        except ValueError:
            print(colorize("  Please enter a whole number.", RED))


def ask_choice(prompt, options):
    # Show a numbered list and return the option the user picks.
    # Example:
    #   ask_choice("Match Type", ["T20", "ODI", "Test"])
    #   -> shows  1. T20  2. ODI  3. Test
    #   -> returns "ODI" if the user types 2
    print(colorize(f"\n  {prompt}", CYAN))
    for i, option in enumerate(options, start=1):
        print(colorize(f"    {i}. {option}", WHITE))

    while True:
        raw = input(colorize(f"  Choice [1-{len(options)}]: ", YELLOW)).strip()
        try:
            index = int(raw) - 1
            if 0 <= index < len(options):
                return options[index]
        except ValueError:
            pass
        print(colorize("  Invalid choice.", RED))


# ── Menu Screen 1: Add Player ──────────────────

def add_player(data):
    clear_screen()
    print_header()
    print(colorize("  -- ADD PLAYER --\n", CYAN, BOLD))

    name = ask_text("Player Name")

    if name in data["players"]:
        print(colorize(f"  '{name}' is already registered.", RED))
        wait_for_enter()
        return

    age   = ask_number("Age", minimum=5, maximum=60, default=0)
    role  = ask_choice("Role", ["Batsman", "Bowler", "All-rounder", "Wicket-keeper"])
    team  = ask_text("Team / Club (optional)", required=False) or "-"

    data["players"][name] = {
        "name":       name,
        "age":        age or "-",
        "role":       role,
        "team":       team,
        "registered": datetime.now().strftime("%d %b %Y"),
    }
    save_data(data)
    print(colorize(f"\n  Player '{name}' added!", GREEN, BOLD))
    wait_for_enter()


# ── Menu Screen 2: Log Innings ─────────────────

def log_innings(data):
    clear_screen()
    print_header()
    print(colorize("  -- LOG INNINGS --\n", CYAN, BOLD))

    if not data["players"]:
        print(colorize("  No players yet. Add a player first.", RED))
        wait_for_enter()
        return

    player_name = ask_choice("Select Player", list(data["players"].keys()))
    runs        = ask_number("Runs Scored", minimum=0, maximum=999)
    balls       = ask_number("Balls Faced", minimum=1, maximum=999)
    fours       = ask_number("Fours (4s)", minimum=0, maximum=99, default=0)
    sixes       = ask_number("Sixes (6s)", minimum=0, maximum=99, default=0)
    dismissal   = ask_choice("How Dismissed", [
        "Caught", "Bowled", "LBW", "Run Out", "Stumped", "Not Out", "Retired"
    ])
    match_type  = ask_choice("Match Type", ["T20", "ODI", "Test", "Club"])
    opponent    = ask_text("Opponent (optional)", required=False) or "-"

    strike_rate = round((runs / balls) * 100, 1)

    data["matches"].append({
        "player":      player_name,
        "runs":        runs,
        "balls":       balls,
        "fours":       fours,
        "sixes":       sixes,
        "dismissal":   dismissal,
        "type":        match_type,
        "opponent":    opponent,
        "date":        datetime.now().strftime("%d-%m-%Y"),
        "strike_rate": strike_rate,
    })
    save_data(data)

    print(colorize(f"\n  Saved: {runs} runs off {balls} balls (SR: {strike_rate})", GREEN, BOLD))
    wait_for_enter()


# ── Menu Screen 3: View Player ─────────────────

def view_player(data):
    clear_screen()
    print_header()
    print(colorize("  -- PLAYER STATS --\n", CYAN, BOLD))

    if not data["players"]:
        print(colorize("  No players yet.", RED))
        wait_for_enter()
        return

    name    = ask_choice("Select Player", list(data["players"].keys()))
    profile = data["players"][name]
    matches = get_player_matches(data, name)
    stats   = calculate_stats(matches)

    clear_screen()
    print_header()

    # Player profile
    print(colorize(f"  Name   : {name}", WHITE, BOLD))
    print(colorize(f"  Age    : {profile['age']}", WHITE))
    print(colorize(f"  Role   : {profile['role']}", WHITE))
    print(colorize(f"  Team   : {profile['team']}", WHITE))

    if not stats:
        print(colorize("\n  No innings logged yet.", DIM))
        wait_for_enter()
        return

    # Batting stats
    print()
    print(colorize("  BATTING STATS", YELLOW, BOLD))
    print(colorize(f"  Innings      : {stats['innings']}", WHITE))
    print(colorize(f"  Total Runs   : {stats['total_runs']}", WHITE))
    print(colorize(f"  Average      : {stats['average']}", WHITE))
    print(colorize(f"  Strike Rate  : {stats['strike_rate']}", WHITE))
    print(colorize(f"  Best Score   : {stats['best']}", WHITE))
    print(colorize(f"  Centuries    : {stats['hundreds']}", WHITE))
    print(colorize(f"  Half-Cents   : {stats['fifties']}", WHITE))
    print(colorize(f"  Ducks        : {stats['ducks']}", WHITE))
    print(colorize(f"  Not Outs     : {stats['not_outs']}", WHITE))

    # Match history table
    if matches:
        print()
        print(colorize("  MATCH HISTORY", YELLOW, BOLD))
        print()
        rows = []
        for m in sorted(matches, key=lambda x: x["date"], reverse=True):
            rows.append([
                m["date"],
                m.get("opponent", "-"),
                m["type"],
                m["runs"],
                m["balls"],
                m["strike_rate"],
                m.get("dismissal", "-"),
            ])
        print(tabulate(
            rows,
            headers=["Date", "Opponent", "Type", "Runs", "Balls", "SR", "Dismissal"],
            tablefmt="simple_outline",
        ))

    wait_for_enter()


# ── Menu Screen 4: Leaderboard ─────────────────

def show_leaderboard(data):
    clear_screen()
    print_header()
    print(colorize("  -- LEADERBOARD --\n", CYAN, BOLD))

    rows = []
    for name, profile in data["players"].items():
        matches = get_player_matches(data, name)
        stats   = calculate_stats(matches)
        if stats:
            rows.append([
                name,
                profile["role"],
                stats["innings"],
                stats["total_runs"],
                stats["average"],
                stats["strike_rate"],
                stats["best"],
            ])

    if not rows:
        print(colorize("  No match data yet.", DIM))
        wait_for_enter()
        return

    # Sort by average, best player first
    rows.sort(key=lambda r: r[4], reverse=True)

    # Add rank numbers
    ranked = [[i + 1] + row for i, row in enumerate(rows)]

    print(tabulate(
        ranked,
        headers=["#", "Player", "Role", "Inn", "Runs", "Avg", "SR", "Best"],
        tablefmt="simple_outline",
    ))
    wait_for_enter()


# ── Menu Screen 5: Delete Player ───────────────

def delete_player(data):
    clear_screen()
    print_header()
    print(colorize("  -- DELETE PLAYER --\n", CYAN, BOLD))

    if not data["players"]:
        print(colorize("  No players to delete.", RED))
        wait_for_enter()
        return

    name    = ask_choice("Select Player", list(data["players"].keys()))
    confirm = input(colorize(f"  Delete '{name}'? Type yes to confirm: ", RED)).strip().lower()

    if confirm == "yes":
        del data["players"][name]
        data["matches"] = [m for m in data["matches"] if m["player"] != name]
        save_data(data)
        print(colorize(f"  '{name}' deleted.", GREEN))
    else:
        print(colorize("  Cancelled.", DIM))

    wait_for_enter()
