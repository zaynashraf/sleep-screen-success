import re
import pandas as pd

def to_decimal_hours(t):
    if pd.isna(t):
        return None
    try:
        h, m, s = map(int, str(t).split(":"))
        return h + m/60 + s/3600
    except:
        return None

def parse_hour_range(s):
    """
    Parse strings like '22-23 hs' or '13-14 hs' and return the midpoint hour as float.
    Returns None if parsing fails.
    """
    if pd.isna(s):
        return None
    s = str(s)
    match = re.search(r"(\d{1,2})-(\d{1,2})", s)
    if match:
        start, end = map(int, match.groups())
        if end < start:
            end += 24
        return (start + end) / 2
    return None