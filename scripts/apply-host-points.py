#!/usr/bin/env python3
"""Move a mall's reference point in the released data/camera.json to the one the research master holds now (Camera Shops 0.7.31).

  python3 -I scripts/apply-host-points.py [--check]

scripts/host-points.json names each mall, its former point, the accepted one and the day it was checked. The mall and every
shop that stands on the mall's own reference point move together; a shop with a point of its own keeps it. Everything else
stays as built. A second run changes nothing; --check writes nothing.
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST_ROLES = {'host_complex_point_not_shopfront', 'existing_dataset_host_reference_not_shopfront'}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    rule = json.loads((ROOT / 'scripts/host-points.json').read_text(encoding='utf-8'))
    path = ROOT / 'data/camera.json'
    before = path.read_text(encoding='utf-8')
    data = json.loads(before)
    centers = {c['id']: c for c in data['centers']}
    moved = 0
    for h in rule['hosts']:
        for x in [centers[h['mallId']], *(r for r in data['rows'] if r['mallId'] == h['mallId'] and r['geometryRole'] in HOST_ROLES)]:
            now = [x['latitude'], x['longitude']]
            if now not in (h['from'], h['to']):
                raise SystemExit(f"STOP: {x['name']} stands at {now}, neither the former nor the accepted point of {h['name']}")
            x['latitude'], x['longitude'] = h['to']
            moved += 'brand' in x
        if moved and sum(r['mallId'] == h['mallId'] and [r['latitude'], r['longitude']] == h['to'] for r in data['rows']) != h['rows']:
            raise SystemExit(f"STOP: {h['name']} does not hold {h['rows']} shops on its reference point")
    data['meta']['hostPointsReadOn'] = rule['readOn']
    after = json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ('\n' if before.endswith('\n') else '')
    if a.check:
        raise SystemExit(0 if after == before else 'the reference points were not moved: run scripts/apply-host-points.py')
    path.write_text(after, encoding='utf-8')
    print(f"{len(rule['hosts'])} malls, {moved} shops")


if __name__ == '__main__':
    main()
