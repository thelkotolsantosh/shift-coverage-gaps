# Shift Coverage Gaps

Find the minutes when nobody is scheduled to cover a desk, shop or support queue. Give the tool one day's shift intervals and the hours when service is required.

## Run the example

Download the repository and open its root directory with Python 3.9 or newer. All dependencies ship with Python.

```sh
python coverage.py examples/shifts.csv --window 09:00 17:00
python -m unittest discover -s tests -v
```

The sample has two gaps, 12:00–12:30 and 16:45–17:00, totaling 45 minutes. Redirect stdout to save the JSON report.

## Prepare the roster

Use a UTF-8 CSV with the header start,end. Enter one interval per row using two-digit 24-hour times. Split shifts at breaks and midnight before exporting. Use 24:00 for end of day. A header-only roster means the whole window is unstaffed. Use one date, location, role and local clock per run.

coverage.py clips each shift to the requested window, sorts the intervals and tracks the latest covered minute. Touching shifts provide continuous coverage. Overlapping or duplicate shifts do not inflate covered time. The report measures scheduled presence with a minimum of one worker. It does not measure attendance or capacity. Sorting takes O(n log n) time and O(n) space.

examples contains the synthetic roster and tests covers interval handling and validation. See faq.md for reporting rules and CONTRIBUTING.md for development. MIT license.
