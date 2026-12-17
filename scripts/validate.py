"""Check the public 2024 tables against the data embedded in the plate."""
import csv
import json
from decimal import Decimal
from pathlib import Path

root = Path(__file__).resolve().parents[1]
page = (root / 'index.html').read_text(encoding='utf-8')

def embedded(marker):
    return json.JSONDecoder().raw_decode(page.split(marker, 1)[1])[0]

def rows(table):
    with (root / 'data' / 'processed' / f'{table}-2024.csv').open(encoding='utf-8') as f:
        reader = csv.reader(f)
        next(reader)
        for area, year, *values in reader:
            assert year == '2024'
            yield area, [Decimal(x) if x else None for x in values]

protein = embedded(',data=')
meat = embedded('const meatData=')
assert len(protein) == 182 and set(protein) == set(meat) and 'World' in protein
for name, dataset in [('protein', protein), ('meat', meat)]:
    seen = set()
    for area, v in rows(name):
        assert area not in seen
        seen.add(area)
        if name == 'protein':
            assert sum(v[1:]) == v[0], area
            assert [v[i]*100 for i in (1,5,3,2,4,6)] == dataset[area]['2024'], area
        else:
            assert [float(v[i]) if v[i] is not None else None for i in (1,6,4,5,3,2)] == dataset[area], area
    assert seen == set(dataset)
    print(name, len(seen), 'rows verified')

for area in ['India', 'Pakistan', 'United States', 'World']:
    values = protein[area]['2024']
    print(f'{area}: {sum(values)/100:.2f} g/day, plants {values[0]/sum(values):.1%}, meat {values[2]/sum(values):.1%}')
