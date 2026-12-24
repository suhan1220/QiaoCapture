"""Refresh upstream records without treating lookup failure as a clean scan."""
import csv
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests


def lookup(key):
    if key.startswith('CVE'):
        _, year, num = key.split('-')
        url = f'https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/{year}/{num[:-3]}xxx/{key}.json'
    elif key.startswith('GHSA'):
        url = 'https://api.github.com/advisories/' + key
    else:
        url = f'https://pypi.org/pypi/{key}/json'
    try:
        r = requests.get(url, timeout=15)
        r.raise_for_status()
        data = r.json()
        if key.startswith('CVE'):
            cna = data['containers']['cna']
            versions = [a.get('product','') + ' ' + str(a.get('versions', [])) for a in cna.get('affected', [])]
            return key, data['cveMetadata']['state'], cna.get('title',''), ' | '.join(versions), url
        if key.startswith('GHSA'):
            return key, data['withdrawn_at'] or 'listed', data['summary'], str(data['vulnerabilities']), url
        return key, data['info']['version'], 'PyPI latest', ' '.join(v['id'] for v in data['vulnerabilities']), url
    except (requests.RequestException, KeyError, ValueError) as err:
        return key, 'pending', type(err).__name__, '', url


if __name__ == '__main__':
    source = Path('SECURITY_UPDATE_REPORT.md').read_text('utf8') + Path('SBOM/filelock.csv').read_text('utf8')
    keys = set(re.findall(r'CVE-\d+-\d+|GHSA-[\w-]{14}', source))
    keys.update('CVE-2026-' + n for n in
                '147483 103995 141413 141414 141415 73681 154751 154753 154763 154764 154765 156404 156405 156415'.split())
    keys.update(line.split('==')[0] for line in Path('requirements-lock.txt').read_text().splitlines() if line)
    with ThreadPoolExecutor(5) as pool, open('monitor.csv','x',encoding='utf8',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['key','status_or_latest','title','upstream_ranges_or_ids','source'])
        writer.writerows(pool.map(lookup, sorted(keys)))
