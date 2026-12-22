# Run this any time: python check.py
# It runs your functions and tells you which levels work. You don't need to
# read or change this file. We run our own copy when we look at your code.
import builtins
import copy
import importlib
import threading
import traceback

from data import CHECKINS, GOALS, RAW_LOG, TODAY

FILE = "tracker.py"
TIME_LIMIT = 10  # seconds for each call

MORE_CHECKINS = [('2026-12-29', 'walk'),
 ('2026-12-30', 'walk'),
 ('2027-01-01', 'walk'),
 ('2027-01-02', 'walk'),
 ('2027-01-04', 'walk'),
 ('2027-01-05', 'walk'),
 ('2027-01-06', 'walk'),
 ('2026-12-22', 'swim'),
 ('2026-12-24', 'swim'),
 ('2026-12-29', 'swim'),
 ('2027-01-01', 'swim'),
 ('2027-01-06', 'swim'),
 ('2027-01-02', 'yoga'),
 ('2026-12-31', 'yoga'),
 ('2027-01-01', 'yoga'),
 ('2026-12-30', 'yoga'),
 ('2026-12-01', 'stretch'),
 ('2027-01-05', 'stretch'),
 ('2027-01-07', 'stretch'),
 ('2027-01-04', 'floss'),
 ('2027-01-05', 'floss'),
 ('2027-01-03', 'chess'),
 ('2027-01-04', 'chess'),
 ('2026-12-07', 'hike'),
 ('2026-12-09', 'hike'),
 ('2026-12-28', 'hike'),
 ('2026-12-30', 'hike')]
MORE_LOG = ['2027-01-05, yoga',
 '2027-01-06, yoga',
 '2027-01-08, yoga',
 '1/5/2027, walk',
 '1/6/2027, walk',
 '1/7/2027, walk',
 '1/3/2027, walk',
 '  UNDO ,  Walk',
 '2027-01-09, yoga',
 '1/4/2027, art',
 '1/6/2027, art',
 '2027-01-05, yoga',
 '2027-01-07, yoga,',
 '1/7/27, yoga']
MORE_GOALS = {'yoga': 'daily', 'walk': 'daily', 'art': 2, 'read': 'daily'}
EXTRA = {"MORE_CHECKINS": MORE_CHECKINS, "MORE_LOG": MORE_LOG, "MORE_GOALS": MORE_GOALS}

# (level, function, arguments, the same arguments as text, answers we accept)
CASES = [
    (1, "days_done", (CHECKINS, "read"), 'CHECKINS, "read"', [9]),
    (1, "days_done", (CHECKINS, "gym"), 'CHECKINS, "gym"', [10]),
    (1, "days_done", (CHECKINS, "code"), 'CHECKINS, "code"', [3]),
    (1, "days_done", (CHECKINS, "nap"), 'CHECKINS, "nap"', [0]),
    (1, "days_done", (MORE_CHECKINS, "walk"), 'MORE_CHECKINS, "walk"', [7]),
    (1, "days_done", (MORE_CHECKINS, "yoga"), 'MORE_CHECKINS, "yoga"', [4]),
    (1, "days_done", (MORE_CHECKINS, "stretch"), 'MORE_CHECKINS, "stretch"', [3]),
    (1, "days_done", (MORE_CHECKINS, "floss"), 'MORE_CHECKINS, "floss"', [2]),
    (2, "daily_streaks", (CHECKINS, "read", "2027-01-21"), 'CHECKINS, "read", "2027-01-21"', [(4, 0)]),
    (2, "daily_streaks", (CHECKINS, "gym", "2027-01-21"), 'CHECKINS, "gym", "2027-01-21"', [(3, 3)]),
    (2, "daily_streaks", (CHECKINS, "code", "2027-01-21"), 'CHECKINS, "code", "2027-01-21"', [(3, 0)]),
    (2, "daily_streaks", (CHECKINS, "nap", "2027-01-21"), 'CHECKINS, "nap", "2027-01-21"', [(0, 0)]),
    (2, "daily_streaks", (MORE_CHECKINS, "walk", "2027-01-07"), 'MORE_CHECKINS, "walk", "2027-01-07"', [(3, 3)]),
    (2, "daily_streaks", (MORE_CHECKINS, "yoga", "2027-01-07"), 'MORE_CHECKINS, "yoga", "2027-01-07"', [(4, 0)]),
    (2, "daily_streaks", (MORE_CHECKINS, "stretch", "2027-01-07"), 'MORE_CHECKINS, "stretch", "2027-01-07"', [(1, 1)]),
    (2, "daily_streaks", (MORE_CHECKINS, "floss", "2027-01-07"), 'MORE_CHECKINS, "floss", "2027-01-07"', [(2, 0)]),
    (3, "freeze_streaks", (CHECKINS, "read", "2027-01-21"), 'CHECKINS, "read", "2027-01-21"', [(7, 0)]),
    (3, "freeze_streaks", (CHECKINS, "gym", "2027-01-21"), 'CHECKINS, "gym", "2027-01-21"', [(3, 3)]),
    (3, "freeze_streaks", (CHECKINS, "code", "2027-01-21"), 'CHECKINS, "code", "2027-01-21"', [(3, 0)]),
    (3, "freeze_streaks", (CHECKINS, "nap", "2027-01-21"), 'CHECKINS, "nap", "2027-01-21"', [(0, 0)]),
    (3, "freeze_streaks", (MORE_CHECKINS, "walk", "2027-01-07"), 'MORE_CHECKINS, "walk", "2027-01-07"', [(7, 7)]),
    (3, "freeze_streaks", (MORE_CHECKINS, "yoga", "2027-01-07"), 'MORE_CHECKINS, "yoga", "2027-01-07"', [(4, 0)]),
    (3, "freeze_streaks", (MORE_CHECKINS, "stretch", "2027-01-07"), 'MORE_CHECKINS, "stretch", "2027-01-07"', [(1, 1)]),
    (3, "freeze_streaks", (MORE_CHECKINS, "floss", "2027-01-07"), 'MORE_CHECKINS, "floss", "2027-01-07"', [(2, 2)]),
    (4, "weekly_streaks", (CHECKINS, "gym", 3, "2027-01-21"), 'CHECKINS, "gym", 3, "2027-01-21"', [(3, 3)]),
    (4, "weekly_streaks", (CHECKINS, "gym", 2, "2027-01-20"), 'CHECKINS, "gym", 2, "2027-01-20"', [(3, 3)]),
    (4, "weekly_streaks", (CHECKINS, "read", 5, "2027-01-21"), 'CHECKINS, "read", 5, "2027-01-21"', [(1, 0)]),
    (4, "weekly_streaks", (MORE_CHECKINS, "swim", 2, "2027-01-07"), 'MORE_CHECKINS, "swim", 2, "2027-01-07"', [(2, 2)]),
    (4, "weekly_streaks", (MORE_CHECKINS, "chess", 2, "2027-01-07"), 'MORE_CHECKINS, "chess", 2, "2027-01-07"', [(0, 0)]),
    (4, "weekly_streaks", (MORE_CHECKINS, "hike", 2, "2027-01-07"), 'MORE_CHECKINS, "hike", 2, "2027-01-07"', [(1, 1)]),
    (4, "weekly_streaks", (CHECKINS, "nap", 1, "2027-01-21"), 'CHECKINS, "nap", 1, "2027-01-21"', [(0, 0)]),
    (5, "clean_log", (RAW_LOG, GOALS, TODAY), 'RAW_LOG, GOALS, TODAY', [([('2027-01-12', 'read'), ('2027-01-13', 'read'), ('2027-01-14', 'read'), ('2027-01-18', 'gym'), ('2027-01-19', 'gym'), ('2027-01-20', 'gym'), ('2027-01-21', 'code'), ('2027-01-21', 'read')], [6, 9, 10, 12, 13, 15])]),
    (5, "report", (RAW_LOG, GOALS, TODAY), 'RAW_LOG, GOALS, TODAY', [[('read', 4, 3, 1, 'days'), ('gym', 3, 1, 1, 'weeks'), ('code', 1, 1, 1, 'days')]]),
    (5, "clean_log", (MORE_LOG, MORE_GOALS, "2027-01-08"), 'MORE_LOG, MORE_GOALS, "2027-01-08"', [([('2027-01-05', 'yoga'), ('2027-01-06', 'yoga'), ('2027-01-08', 'yoga'), ('2027-01-05', 'walk'), ('2027-01-06', 'walk'), ('2027-01-07', 'walk'), ('2027-01-04', 'art'), ('2027-01-06', 'art'), ('2027-01-05', 'yoga')], [9, 13, 14])]),
    (5, "report", (MORE_LOG, MORE_GOALS, "2027-01-08"), 'MORE_LOG, MORE_GOALS, "2027-01-08"', [[('walk', 3, 3, 3, 'days'), ('yoga', 3, 3, 3, 'days'), ('art', 2, 1, 1, 'weeks'), ('read', 0, 0, 0, 'days')]]),
]


def plain(value):
    """Lists and tuples count as the same thing."""
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if isinstance(value, dict):
        return {k: plain(v) for k, v in value.items()}
    return value


class AskedForInput(BaseException):
    pass


def no_input(*_args):
    raise AskedForInput


def run(what, function, *args):
    """(answer, problem). Stops waiting after TIME_LIMIT seconds."""
    result = {}

    def work():
        try:
            result["answer"] = function(*args)
        except AskedForInput:
            result["problem"] = (
                f"{what} asked for input(). Put input() and menus under\n"
                '      if __name__ == "__main__":  at the bottom of your file.'
            )
        except SystemExit:
            result["problem"] = f"{what} called exit() or quit(). Take that out, or put it under\n" \
                '      if __name__ == "__main__":  at the bottom of your file.'
        except SyntaxError as e:
            result["problem"] = f"Python can't read {e.filename}, line {e.lineno}: {e.msg}\n      {(e.text or '').strip()}"
        except BaseException:
            result["problem"] = f"{what} crashed:\n" + traceback.format_exc(limit=-1)

    thread = threading.Thread(target=work, daemon=True)
    thread.start()
    thread.join(TIME_LIMIT)
    if thread.is_alive():
        return None, f"{what} was still running after {TIME_LIMIT} seconds. Look for a loop that never ends."
    return result.get("answer"), result.get("problem")


def run_case(student, name, args, shown, accepted):
    function = getattr(student, name, None)
    if function is None:
        return f"{name} is missing"
    call = f"{name}({shown})"
    for word in EXTRA:
        if word in shown.replace("[", ",").replace(" ", "").split(","):
            call += f"\n      where {word} = {EXTRA[word]!r}\n     "
    args = copy.deepcopy(args)
    before = copy.deepcopy(args)
    got, problem = run(name, function, *args)
    if problem:
        return f"{problem}\n      The call was {call}".rstrip()
    if args != before:
        return f"{name} changed the data it was given. Make a copy instead."
    if plain(got) not in [plain(a) for a in accepted]:
        hint = "\n      Did you print the answer instead of returning it?" if got is None else ""
        return f"{call} gave {got!r}\n      expected {accepted[0]!r}{hint}"
    return None


def main():
    builtins.input = no_input
    student, problem = run(FILE, importlib.import_module, "tracker")
    if problem:
        print(problem)
        print("\nFix that first, then run python check.py again.")
        return
    reached = 0
    for level in range(1, 6):
        problem = None
        for case_level, name, args, shown, accepted in CASES:
            if case_level == level:
                problem = run_case(student, name, args, shown, accepted)
                if problem:
                    break
        if problem:
            print(f"Level {level}: not yet")
            print(f"      {problem}")
        else:
            print(f"Level {level}: works")
            if reached == level - 1:
                reached = level
    print()
    print(f"You've finished Level {reached} of 5." if reached else "Start with Level 1.")


if __name__ == "__main__":
    main()
