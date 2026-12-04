"""Workout day definitions shared by the main app and the Weight Adjustment page.

Each workout day is a tab in the "Workout DB" Google Sheet with the columns
Exercise Name | Sets | Reps | Weight | Description. If a tab is missing, it is
created from DEFAULT_TEMPLATES below the first time the app loads it.
"""
import gspread

# Current trainer schedule: two solo days, one upper and one lower.
WORKOUT_DAYS = ["Upper 1", "Lower 2"]

DAY_ICONS = {
    "Upper 1": "🟣",
    "Lower 2": "🔵",
}

HEADERS = ["Exercise Name", "Sets", "Reps", "Weight", "Description"]

# Starting weights carry over from earlier days where the exercise matches;
# 0 means "not set yet" (adjust on the Weight Adjustment page).
DEFAULT_TEMPLATES = {
    "Upper 1": [
        ["Lat pull downs", 3, 12, 70, "Lats"],
        ["Cable rows close grip", 3, 8, 0, "Mid back"],
        ["Face pulls", 2, 15, 22.5, "Rear delts"],
        ["Incline press machine", 3, 12, 0, "Upper chest"],
        ["MTS shoulder press", 3, 12, 0, "Front delts"],
        ["Lateral raises machine", 2, 15, 30, "Side delts"],
        ["Bicep cable curls", 3, 15, 0, "Biceps"],
        ["Triceps overhead DB", 3, 15, 30, "Triceps"],
    ],
    "Lower 2": [
        ["Glute bridges bench", 3, 15, 0, "Glutes"],
        ["Goblet squats DB", 3, 12, 35, "Quads"],
        ["Leg extensions", 2, 15, 0, "Quads"],
        ["Leg curls lying", 3, 12, 40, "Hamstrings"],
        ["Hyperextensions", 2, 15, "BW", "Lower back / Glutes"],
        ["Calf raises seated", 3, 15, 47.5, "Calves"],
        ["Ab crunch machine", 3, 15, 10, "Core"],
        ["KB farmer's carry", 2, "1 round", "Yellow KB", "Grip / Core - yellow KB"],
    ],
}


def get_or_create_worksheet(sheet, day):
    """Return the worksheet for a day, creating it from the default template if missing."""
    try:
        return sheet.worksheet(day)
    except gspread.WorksheetNotFound:
        rows = DEFAULT_TEMPLATES.get(day, [])
        worksheet = sheet.add_worksheet(title=day, rows=max(len(rows) + 5, 20), cols=len(HEADERS))
        worksheet.update([HEADERS] + rows, "A1")
        return worksheet
