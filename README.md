# New Year's Resolution Tracker

The Code2College coding assessment for winter break.

You're building the part of a habit app that counts streaks for New Year's resolutions.

Every time someone does a resolution they check in, which adds a (date, resolution) pair. Someone can check in twice on one day, and that still counts as one day. Each resolution has a goal: "daily", or a number of days a week.

## Make it yours

This is your chance to go above and beyond. The levels are the starting point. Build something cool on the theme, add extras you come up with, and show us what you can do and what you understand.

What we look for:

- **Understand what you turn in.** You can use AI, but you should be able to say what every part does and why it's there.
- **Work on it steadily.** Commit as you go, at least once for each level you finish. Your repo should show the project growing over time, not one big commit at the last minute.
- **Be ready to explain it.** In your video and the quiz, you'll explain how your project works in your own words.

## Start here

1. Press **Use this template**, then **Create a new repository**. Pick your own account and choose **Public**.
2. In your new repo, press **Code**, then **Codespaces**, then **Create codespace**.
3. Write your code in `tracker.py`. Start with a short plan in the comments at the top. Put any `input()` or menu under `if __name__ == "__main__":` so the checker can run.
4. Run `python check.py` any time. It tells you which levels work.
5. Commit and push each time you finish a piece, at least once per level.
6. When you're done, go to the Coding assessment page on Homeroom, paste your repo link, record your video and take the quiz.

## Files

- `tracker.py`: your program. This is the file you turn in.
- `data.py`: test data. Don't change it.
- `check.py`: checks your levels. Don't change it.

## Levels

Do them in order and get as far as you can. Level 1 is the least you can turn in.

### Level 1: Days done

`days_done(checkins, resolution)`

Return how many different days have a check in for that resolution.

- A resolution with no check ins is 0.

**Check yourself:** read is 9, gym is 10 and code is 3.

### Level 2: Daily streaks

`daily_streaks(checkins, resolution, today)`

Return (longest, current): the longest run of days in a row with a check in, and the run still going today.

- Check ins may not be in date order.
- Today isn't over yet. If there's no check in today, the current streak is the one that was going yesterday.
- A resolution with no check ins is (0, 0).

**Check yourself:** read is (4, 0), gym is (3, 3) and code is (3, 0).

### Level 3: Streak freezes

`freeze_streaks(checkins, resolution, today)`

Return (longest, current) like Level 2, but with one freeze per calendar month.

- Start counting at the resolution's first check in.
- The first missed day in a month uses that month's freeze, even if no streak is going. It doesn't break the streak, but it doesn't add a day to it either.
- A freeze yesterday keeps the current streak going.
- Any other missed day in the same month breaks the streak.
- Today isn't over, so it never counts as a missed day.

**Check yourself:** read is now (7, 0). code is still (3, 0).

### Level 4: Weekly goals

`weekly_streaks(checkins, resolution, per_week, today)`

For a goal like "3 days a week", return (longest, current) counted in weeks that met the goal, not days.

- Weeks run Monday to Sunday.
- Two check ins on one day are still one day.
- This week isn't over, so it never breaks a streak. It adds to the streak if the goal is already met.
- There are no freezes for weekly goals.

**Check yourself:** gym with a goal of 3 is (3, 3). read with a goal of 5 is (1, 0).

### Level 5: The messy log

`clean_log(lines, goals, today)`  
`report(lines, goals, today)`

People type check ins by hand, so the real log is messy. clean_log returns (checkins, bad_lines). report uses it, with your other levels, to return one row per resolution.

- A good line is a date, a comma and a resolution. Dates look like 2027-01-13 or 1/13/2027; save them as 2027-01-13. Ignore extra spaces and capital letters. Keep repeat check ins.
- "undo, read" removes one check in: the read line typed most recently before it, even if its date is earlier than the others.
- Bad lines: a date that doesn't exist, a date after today, a resolution that isn't in goals, an undo with nothing to undo, and any line in another format, like a blank line, an extra comma or a two digit year.
- bad_lines is a list of line numbers, starting at 1. A bad line never stops the program.
- Each report row is (resolution, days, longest, current, unit). Daily goals use Level 3 and "days"; weekly goals use Level 4 and "weeks".
- Sort the report by most days done, then by name.

**Check yourself:** RAW_LOG has 8 check ins left after the undo, and the bad lines are 6, 9, 10, 12, 13 and 15. The first report row is ("read", 4, 3, 1, "days").

## What each level shows

| Level | What it shows |
| --- | --- |
| 1 | You can loop through data and use if statements. |
| 2 | You can look at neighboring items, not just one at a time. |
| 3 | You can turn a set of written rules into code that handles ties and edges. |
| 4 | You can plan a program out of several functions that work together. |
| 5 | You can solve a problem where the first idea that comes to mind gives the wrong answer. |

## Bonuses

Optional. Pick any, in any order, or come up with your own. Show them off in your video.

- **Friendly report.** Print the report in full sentences, like "read: 9 days done, longest streak 7 days".
- **Check in menu.** A menu in the terminal to check in, undo and see streaks.
- **Month view.** Draw a calendar of the month that shows hits, misses and freezes.
- **Save it.** Save check ins to a file so they're still there when the program restarts.
- **Your own tests.** Write at least 5 tests for cases check.py doesn't cover, and say why each one matters.
- **A real app.** A web page where someone checks in with a click and watches their streaks change.
- **A coach.** Your program looks at someone's history and suggests a goal they can actually keep, with the reason.

AI tools like Copilot can help a lot here, and the AI Training Track shows you how to use them well. Put bonuses in their own files and keep your five levels in tracker.py. The quiz only covers tracker.py. Never put an API key or password in your repo, because it's public.

## Using AI

AI tools are allowed, but you need to understand every line you turn in. The quiz is on your own code, 45 seconds a question, and you explain your code in the video.

## If you get stuck

- Write a simpler version first. For Level 2, find the longest streak before the current one.
- Use small helper functions. Later levels can call your earlier ones.
- If a level doesn't work yet, leave your attempt in with comments on what you tried.
