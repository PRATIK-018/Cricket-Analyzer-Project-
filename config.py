# config.py
# ---------
# Settings used across the whole project.
# Change the data file name or colours here.

# The JSON file where all player and match data is saved
DATA_FILE = "cricket_data.json"

# Terminal colours (ANSI codes)
# These make text appear in different colours in the terminal
RESET  = "\033[0m"   # back to normal
BOLD   = "\033[1m"   # bold text
DIM    = "\033[2m"   # faint text
YELLOW = "\033[93m"  # yellow  — used for prompts
GREEN  = "\033[92m"  # green   — used for success messages
CYAN   = "\033[96m"  # cyan    — used for headings
RED    = "\033[91m"  # red     — used for warnings
WHITE  = "\033[97m"  # white   — used for data values
