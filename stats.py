# stats.py
# --------
# Calculates batting statistics from a list of match records.
# No printing, no file access — just pure calculations.


def calculate_stats(matches):
    # Returns a dictionary of batting stats, or None if there are no matches.
    #
    # Formulas:
    #   Batting Average = Total Runs / Number of Innings
    #   Strike Rate     = (Total Runs / Total Balls) x 100

    if not matches:
        return None

    runs_list  = [m["runs"]  for m in matches]
    balls_list = [m["balls"] for m in matches]

    total_runs  = sum(runs_list)
    total_balls = sum(balls_list)
    num_innings = len(matches)
    average     = total_runs / num_innings
    strike_rate = (total_runs / total_balls * 100) if total_balls > 0 else 0

    return {
        "innings":     num_innings,
        "total_runs":  total_runs,
        "average":     round(average, 2),
        "strike_rate": round(strike_rate, 1),
        "best":        max(runs_list),
        "hundreds":    sum(1 for r in runs_list if r >= 100),
        "fifties":     sum(1 for r in runs_list if 50 <= r < 100),
        "ducks":       sum(1 for r in runs_list if r == 0),
        "not_outs":    sum(1 for m in matches if m.get("dismissal") == "Not Out"),
    }
