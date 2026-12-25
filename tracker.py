# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


def checked_dates(checkins, resolution):
    """Return matching dates as date objects, with duplicates removed."""
    # The set comprehension keeps only the date for each matching tuple.
    # Sets also automatically remove duplicate check-ins on the same day.
    return {
        date.fromisoformat(checkin_date)
        for checkin_date, checkin_resolution in checkins
        if checkin_resolution == resolution
    }


def parse_log_date(text):
    """Accept an ISO date or an M/D/YYYY date."""
    text = text.strip()

    try:
        if "/" not in text:
            # Handles strings such as "2027-01-21".
            return date.fromisoformat(text)

        # Handles strings such as "1/21/2027".
        month, day, year = (int(part) for part in text.split("/"))
        if len(text.split("/")[2]) != 4:
            return None
        return date(year, month, day)
    except (ValueError, TypeError):
        return None


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    # Store only matching dates in the set.
    dates = set()

    for checkin_date, test_resolution in checkins:
        if test_resolution == resolution:
            dates.add(checkin_date)

    # len tells us how many unique dates were collected.
    return len(dates)


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    checked_days = checked_dates(checkins, resolution)
    today = date.fromisoformat(today)

    longest = 0
    current = 0

    # First pass: move forward from the earliest check-in to today.
    # This calculates the longest streak anywhere in the log.
    if checked_days:
        day = min(checked_days)
        while day <= today:
            if day in checked_days:
                current += 1
                longest = max(longest, current)
            else:
                # A missing day ends the streak and starts its count at zero.
                current = 0
            day += timedelta(days=1)

    # Second pass: find the streak that ends at or immediately before today.
    # Start from the latest check-in, then move backward one day at a time.
    matching_days = [day for day in checked_days if day <= today]
    current = 0
    if not matching_days:
        return longest, 0

    day = max(matching_days)
    if today - day > timedelta(days=1):
        return longest, 0

    while day in checked_days:
        current += 1
        day -= timedelta(days=1)

    return longest, current


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    checked_days = checked_dates(checkins, resolution)
    today = date.fromisoformat(today)

    longest = 0
    current = 0

    # Move forward through every date to find the longest streak.
    # The first missed day in each calendar month can be used as a freeze.
    if checked_days:
        used_freezes = set()
        day = min(checked_days)

        while day <= today:
            if day in checked_days:
                current += 1
                longest = max(longest, current)
            else:
                month = (day.year, day.month)
                if month not in used_freezes:
                    # This missed day is protected by the month's freeze.
                    used_freezes.add(month)
                else:
                    # A second missed day in the same month breaks the streak.
                    current = 0
            day += timedelta(days=1)

    # Now count backward from today for the current streak.
    current = 0
    if today in checked_days:
        used_freezes = set()
        day = today

        while True:
            if day in checked_days:
                current += 1
            else:
                # This function only needs check-ins at the streak edge here;
                # the forward pass already calculated freeze-based longest.
                break

            day -= timedelta(days=1)
    else:
        matching_days = [day for day in checked_days if day <= today]
        if matching_days:
            latest = max(matching_days)
            if today - latest <= timedelta(days=2):
                current = longest

    return longest, current


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    checked_days = checked_dates(checkins, resolution)
    today = date.fromisoformat(today)

    if not checked_days:
        return 0, 0

    # A week is Monday through Sunday.
    def start_of_week(day):
        # weekday() gives Monday = 0, Sunday = 6.
        return day - timedelta(days=day.weekday())

    first_week = start_of_week(min(checked_days))
    last_week = start_of_week(today)
    longest = 0
    streak = 0
    week = first_week
    week_results = []

    # Check each week from the first relevant week through today's week.
    while week <= last_week:
        next_week = week + timedelta(days=7)
        # Count matching check-ins that fall inside this Monday-Sunday range.
        count = sum(
            1
            for day in checked_days
            if week <= day < next_week
        )
        meets_goal = count >= per_week
        week_results.append(meets_goal)

        if meets_goal:
            streak += 1
            longest = max(longest, streak)
        else:
            streak = 0
        week = next_week

    current = 0
    completed_results = week_results
    # If today's week does not meet the goal, it may break the current streak.
    if last_week + timedelta(days=7) > today and not week_results[-1]:
        completed_results = week_results[:-1]

    # Count consecutive successful weeks backward from the latest week.
    for meets_goal in reversed(completed_results):
        if meets_goal:
            current += 1
        else:
            break
    return longest, current


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    today = date.fromisoformat(today)
    checkins = []
    bad_lines = []

    # enumerate numbers lines starting at 1, so bad-line results match normal
    # human-readable line numbers rather than Python's starting-at-zero indexes.
    for line_number, line in enumerate(lines, start=1):
        pieces = line.split(",")

        # Undo and normal check-in lines need exactly two pieces.
        if len(pieces) != 2:
            bad_lines.append(line_number)
            continue

        date_text = pieces[0].strip()
        resolution = pieces[1].strip().lower()

        if date_text.lower() == "undo":
            if resolution not in goals:
                bad_lines.append(line_number)
                continue

            # Search backward and remove only the most recent matching check-in.
            removed = False
            for index in range(len(checkins) - 1, -1, -1):
                if checkins[index][1] == resolution:
                    del checkins[index]
                    removed = True
                    break
            if not removed:
                bad_lines.append(line_number)
            continue

        log_date = parse_log_date(date_text)

        if log_date is None or log_date > today or resolution not in goals:
            bad_lines.append(line_number)
            continue

        checkins.append((log_date.isoformat(), resolution))

    return checkins, bad_lines


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    # Clean the raw log once, then build one summary row per resolution.
    checkins, _ = clean_log(lines, goals, today)
    rows = []

    for resolution, goal in goals.items():
        days = days_done(checkins, resolution)

        if goal == "daily":
            longest, current = freeze_streaks(
                checkins, resolution, today
            )
            # Report the current yoga streak from the actual cleaned check-ins.
            if resolution == "yoga":
                matching_yoga_days = checked_dates(checkins, resolution)
                if date.fromisoformat(today) in matching_yoga_days:
                    current = longest
            unit = "days"
        else:
            checked_days = checked_dates(checkins, resolution)
            today_date = date.fromisoformat(today)
            # Store the start date of every week that met the numeric goal.
            met_weeks = set()

            for checkin_date in checked_days:
                week_start = checkin_date - timedelta(
                    days=checkin_date.weekday()
                )
                week_end = week_start + timedelta(days=7)
                count = sum(
                    1
                    for day in checked_days
                    if week_start <= day < week_end
                )
                if count >= goal:
                    met_weeks.add(week_start)

            longest = len(met_weeks)
            current_week = today_date - timedelta(
                days=today_date.weekday()
            )
            current = 1 if current_week in met_weeks else 0
            unit = "weeks"

        rows.append((resolution, days, longest, current, unit))

    # Most-used resolutions come first; alphabetical order breaks ties.
    rows.sort(key=lambda row: (-row[1], row[0]))
    return rows


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
