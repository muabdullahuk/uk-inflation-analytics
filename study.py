"""Compare like months to avoid treating a missing release as a zero."""
from pathlib import Path
import json
import re
import math


def check(series):
    rates = {}
    errors = []
    for month, (level, reported) in sorted(series.items()):
        if not re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", month):
            raise ValueError("Invalid calendar month")
        if not math.isfinite(level) or level <= 0 or not math.isfinite(reported):
            raise ValueError("Invalid index or rate")
        year, mm = month.split("-")
        prior = f'{int(year)-1}-{mm}'
        if prior not in series:
            continue
        computed = 100 * (level / series[prior][0] - 1)
        errors.append(abs(computed - reported))
        rates[month] = reported
    if not rates:
        raise ValueError("No year-on-year pairs")
    peak = max(rates, key=rates.get)
    last = max(rates)
    return dict(months=len(rates), peak_month=peak, peak_rate=rates[peak],
                end=last, end_rate=rates[last], peak_index=series[peak][0],
                end_index=series[last][0], max_rounding_gap_pp=round(max(errors),3),
                price_change_since_peak=round(100*(series[last][0]/series[peak][0]-1),2))


if __name__ == '__main__':
    print(json.dumps(check(json.loads(Path(__file__).with_name('monthly.json').read_text())), indent=2))
