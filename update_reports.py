"""Refresh only the public High Star News links. Python 3.10+, no dependencies."""
from datetime import date
import json
from pathlib import Path
import re
from urllib.request import urlopen

REPO = 'yirenyinjiuzui/high-star-news'
ROOT = f'https://raw.githubusercontent.com/{REPO}/main'
WEB = f'https://github.com/{REPO}/blob/main/reports/'
BEGIN = '<!-- recent-reports:start -->'
END = '<!-- recent-reports:end -->'
README = Path(__file__).with_name('README.md')


def fetch(path):
    with urlopen(f'{ROOT}/{path}', timeout=25) as response:
        return response.read().decode('utf-8')


def latest(source):
    # This file is a JSON array wrapped in a single JavaScript assignment.
    # Treat it as data. No scripts from the feed run in this repository.
    prefix = 'window.REPORTS ='
    source = source.strip()
    if not source.startswith(prefix):
        raise ValueError('Unexpected reports.js format')
    records = json.loads(source[len(prefix):].removesuffix(';'))
    issues = {}
    for issue in records:
        day = date.fromisoformat(issue['date']).isoformat()
        if day in issues:
            raise ValueError('Duplicate edition')
        issues[day] = issue
    if len(issues) < 3:
        raise ValueError('Incomplete report index')
    return [issues[k] for k in sorted(issues, reverse=True)[:3]]


def refresh(original, read=fetch):
    if original.count(BEGIN) != 1 or original.count(END) != 1:
        raise ValueError('Expected exactly one feed section')
    before, rest = original.split(BEGIN)
    previous, after = rest.split(END)
    items = latest(read('reports.js'))
    old_days = re.findall(r'/reports/(\d{4}-\d\d-\d\d)\.md', previous)
    lines = []
    for i, issue in enumerate(items):
        day = date.fromisoformat(issue['date']).isoformat()
        if i < len(old_days) and day < old_days[i]:
            raise ValueError('Refusing to replace newer links with an older index')
        path = f'reports/{day}.md'
        if not read(path).strip().startswith('# High Star News'):
            raise ValueError(f'No published article at {path}')
        names = []
        for project in issue['projects'][:5]:
            name = ' '.join(project['name'].split())
            if not re.fullmatch(r'[\w .+#/()-]{1,46}', name):
                name = project['repo'].split('/')[-1]
            if not re.fullmatch(r'[\w .+#/()-]{1,46}', name):
                raise ValueError('Unsafe project name')
            names.append(name.replace('_', r'\_'))
        if not names:
            raise ValueError('Empty edition')
        lines.append(f'- [{day}]({WEB}{day}.md) · ' + ', '.join(names))
    return before + BEGIN + '\n' + '\n'.join(lines) + '\n' + END + after


if __name__ == '__main__':
    original = README.read_text(encoding='utf-8')
    updated = refresh(original)
    if updated != original:
        README.write_text(updated, encoding='utf-8', newline='\n')
        print('Updated the three most recent editions.')
    else:
        print('No new editions.')

