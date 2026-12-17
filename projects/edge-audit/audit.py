"""Synthetic directed gene-edge benchmark protocol audit."""
from math import isfinite
from itertools import groupby
import json

def evaluate(universe, positives, scores):
    u, p = set(universe), set(positives)
    if not p or not p <= u or not set(scores) <= u or any(not isfinite(x) for x in scores.values()):
        raise ValueError('invalid universe, reference or scores')
    ranked = sorted(scores, key=scores.get, reverse=True)
    tp = n = 0
    ap = 0.0
    for _, group in groupby(ranked, key=scores.get):
        batch = list(group)
        hits = sum(e in p for e in batch)
        tp += hits
        n += len(batch)
        ap += hits / len(p) * tp / n
    # Missing edges contribute no recall credit, rather than interpolating.
    return dict(candidates=len(u), positives=len(p), prevalence=len(p)/len(u), coverage=n/len(u), recall=tp/len(p), retrieved_ap=ap, lift=ap/(len(p)/len(u)))

def demo():
    genes = ['TF','A','B','C','D']
    u = {(a,b) for a in genes for b in genes if a != b}
    p = {('TF','A'),('TF','B')}
    tf = {e for e in u if e[0]=='TF'}
    scores = {e: float(e[0]=='TF') for e in u}
    return {'all_pairs':evaluate(u,p,scores), 'tf_only':evaluate(tf,p,{e:scores[e] for e in tf}), 'truncated':evaluate(u,p,{('TF','A'):1})}

if __name__ == '__main__':
    print(json.dumps(demo(),indent=2,sort_keys=True))
