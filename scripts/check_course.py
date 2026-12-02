"""Check curriculum coverage, source links and included PreTeXt files.

Run from the project root: python scripts/check_course.py
This is a content-integrity check, not a RelaxNG schema validator.
"""
from collections import Counter
from pathlib import Path
from lxml import etree as ET
import json

ROOT=Path(__file__).resolve().parents[1]
XML='{http://www.w3.org/XML/1998/namespace}'
tree=ET.parse(str(ROOT/'source/main.ptx'), ET.XMLParser(collect_ids=False))
tree.xinclude()
ids=[e.get(XML+'id') for e in tree.iter() if e.get(XML+'id')]
duplicates=[i for i,n in Counter(ids).items() if n>1]
if duplicates:raise AssertionError(f'Duplicate identifiers: {duplicates}')
id_set=set(ids)
missing=sorted({e.get('ref') for e in tree.iter('xref') if e.get('ref') not in id_set})
if missing:raise AssertionError(f'Unresolved cross-references: {missing}')
by_id={e.get(XML+'id'):e for e in tree.iter() if e.get(XML+'id')}
report=[]
for path in sorted((ROOT/'source/learning-outcomes').glob('outcomes*.json')):
    data=json.loads(path.read_text(encoding='utf-8'))
    coverage_path=path.with_name(path.name.replace('outcomes','coverage',1))
    coverage=json.loads(coverage_path.read_text(encoding='utf-8'))
    codes=[o['code'] for o in data['outcomes']]
    if len(codes)!=data['outcome_count'] or len(codes)!=len(set(codes)):
        raise AssertionError(f'Wrong outcome count or duplicate codes in {path.name}')
    if set(codes)!={c['code'] for c in coverage}:
        raise AssertionError(f'Incomplete coverage map for {path.name}')
    for outcome, item in zip(data['outcomes'],coverage):
        if outcome['code']!=item['code']:raise AssertionError('Coverage ordering has drifted')
        entry=by_id[item['xml_id']]
        official=''.join(entry.findall('p')[0].itertext())
        if official!='Official learning outcome. '+outcome['official_text']:
            raise AssertionError(f'Official wording drift: {item["xml_id"]}')
        if item['teaching_ref'] not in id_set:
            raise AssertionError(f'Broken teaching link: {item["code"]}')
        progress_element=entry.findall('p')[2]
        if progress_element.find('xref').get('ref')!=item['teaching_ref']:
            raise AssertionError(f'Teaching link drift: {item["code"]}')
        progress=''.join(progress_element.itertext()).lower()
        if item['status'].lower() not in progress:
            raise AssertionError(f'Progress label drift: {item["code"]}')
        if not entry.xpath('.//url[starts-with(@href,"https://www.curriculumonline.ie/")]'):
            raise AssertionError(f'Missing official source link: {item["code"]}')
    report.append(f'{path.name}: {len(codes)} outcomes, every entry sourced and linked')
for im in tree.iter('image'):
    source=im.get('source','')
    if source and '://' not in source and not (ROOT/'assets'/source.removeprefix('external/')).is_file():
        raise AssertionError(f'Missing image: {source}')
print('\n'.join(report))
print(f'{len(ids)} unique identifiers; all cross-references and external images resolve.')
print('Content integrity passed. Native HTML/PDF builds and visual review remain separate checks.')
