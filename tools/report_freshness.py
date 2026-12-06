"""Disclose saved report age; this does not diagnose runner failures."""
import json
import re
from datetime import datetime, date
from pathlib import Path
from zoneinfo import ZoneInfo

def assess(names, now):
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError('A timezone aware clock is required')
    today = now.astimezone(ZoneInfo('America/New_York')).date()
    dates = []
    for name in names:
        if re.fullmatch(r'\d{4}-\d{2}-\d{2}(?:-\d{6})?\.md', name):
            try:
                dates.append(date.fromisoformat(name[:10]))
            except ValueError:
                continue
    latest = max(dates) if dates else None
    age = (today-latest).days if latest else None
    issue = ('missing_report' if latest is None else 'future_report' if age < 0
             else 'stale_report' if age > 0 else None)
    return {'review_date':str(today), 'latest_report_date':str(latest) if latest else None,
            'age_days':age, 'current':issue is None, 'issue':issue}

def main():
    result = assess([p.name for p in Path('reports').glob('*.md')], datetime.now(ZoneInfo('America/New_York')))
    print(json.dumps(result, indent=2))
    return int(not result['current'])

if __name__ == '__main__':
    raise SystemExit(main())
