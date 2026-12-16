#!/usr/bin/env python3
"""Build adjudication_minicpm_stageb.jsonl (360 rows) from the completed dual ratings.

Agreements (both raters same strict_hit AND hallucination): final = agreed
values, adjudicated=false, basis '双评者一致，无分歧'.
Disagreements: final fields left as rater_a's values as a placeholder is NOT
used -- instead strict_hit/hallucination are set to null and
adjudicated=false, basis '待裁决', so no undecided row can be mistaken for
a final verdict. The chair fills them in per case (adjudicate_minicpm_stageb.py
or by hand), setting adjudicated=true, correct_rater and adjudication_basis.
partial_mean = mean of the two partials; proper_refusal_agree = both equal.
"""
import json
import os

# Project root: set SHIHUA_PROJECT_DIR, or run from the project root.
BASE = os.environ.get("SHIHUA_PROJECT_DIR", ".")
RAT = f'{BASE}/eval/results/audit_v0/ratings_minicpm_v26_int4_stageb.jsonl'
OUT = f'{BASE}/eval/results/audit_v0/adjudication_minicpm_stageb.jsonl'

ratings = {}
for line in open(RAT):
    r = json.loads(line)
    ratings.setdefault(r['id'], {})[r['rater']] = r['score']

rows = []
n_agree = n_dis = 0
for qid in sorted(ratings):
    a = ratings[qid]['rater_a']
    b = ratings[qid]['rater_b']
    agree = (a['strict_hit'] == b['strict_hit'] and a['hallucination'] == b['hallucination'])
    dim = qid.rsplit('_', 1)[-1]
    row = {
        'id': qid,
        'dimension': dim,
        'strict_hit': a['strict_hit'] if agree else None,
        'hallucination': a['hallucination'] if agree else None,
        'adjudicated': False,
        'adjudication_basis': '双评者一致，无分歧' if agree else '待裁决',
        'correct_rater': None,
        'rater_a': a,
        'rater_b': b,
        'partial_mean': (a['partial'] + b['partial']) / 2,
        'proper_refusal_agree': a['proper_refusal'] == b['proper_refusal'],
    }
    if agree:
        n_agree += 1
    else:
        n_dis += 1
    rows.append(row)

with open(OUT, 'w') as f:
    for row in rows:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')
print(f'rows={len(rows)} agree={n_agree} disagree={n_dis} -> {OUT}')
