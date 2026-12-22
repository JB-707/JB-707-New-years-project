# Test data. Don't change this file; check.py uses it.

TODAY = "2027-01-21"   # a Thursday

# (date, resolution). Checking in twice on one day still counts as one day.
CHECKINS = [
    ("2027-01-01", "read"), ("2027-01-02", "read"), ("2027-01-03", "read"),
    ("2027-01-05", "read"), ("2027-01-06", "read"), ("2027-01-07", "read"),
    ("2027-01-08", "read"), ("2027-01-08", "read"), ("2027-01-10", "read"),
    ("2027-01-11", "read"),
    ("2027-01-01", "gym"), ("2027-01-04", "gym"), ("2027-01-06", "gym"),
    ("2027-01-08", "gym"), ("2027-01-11", "gym"), ("2027-01-13", "gym"),
    ("2027-01-15", "gym"), ("2027-01-19", "gym"), ("2027-01-20", "gym"),
    ("2027-01-21", "gym"),
    ("2027-01-02", "code"), ("2027-01-03", "code"), ("2027-01-04", "code"),
]

# "daily", or how many different days a week.
GOALS = {"read": "daily", "gym": 3, "code": "daily"}

# Level 5: the log as people really typed it.
RAW_LOG = [
    "2027-01-12, Read",
    "1/13/2027, read",
    "2027-01-14,  READ ",
    "2027-01-16, read",
    "undo, read",
    "2027-01-32, read",
    "1/18/2027, Gym",
    "2027-01-19, gym",
    "2027-02-20, gym",
    "gym",
    "1/20/2027, gym",
    "2027-01-20, swim",
    "undo, code",
    "2027-01-21, code",
    "",
    "2027-01-21, read",
]
