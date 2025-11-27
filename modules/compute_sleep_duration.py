import pandas as pd

def compute_sleep_duration(bedtime, wake):
    if pd.isna(bedtime) or pd.isna(wake):
        return None
    return (wake - bedtime) % 24