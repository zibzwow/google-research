"""Tiny synthetic benchmark for Research 011. No external embeddings or Google data.

Queries, hand-curated rewrite rules, and manually constructed labels share the
same synthetic source, so resulting metrics cannot measure generalization.
The point is integration, trace provenance and error visibility.
"""
from __future__ import annotations

from pathlib import Path
from collections import defaultdict
import json

from implementations.candidate_retrieval_010 import CanonicalDocument, CandidateIndex
from implementations.semantic_retrieval_011 import HybridCandidateRetriever, QueryPlanner, RewriteRule


def main():
    fixture = json.loads((Path(__file__).with_name('semantic_011_fixture.json')).read_text(encoding='utf-8'))
    docs = tuple(CanonicalDocument(d['url'], d['body'], d['title'], language=d['language'])
                 for d in fixture['documents'])
    index = CandidateIndex(docs)
    ids = {d['id']:d['url'] for d in fixture['documents']}
    tags = {d['url']:d['tags'] for d in fixture['documents']}
    rules = tuple(RewriteRule(rule_id,src,dest,'curated:synthetic-fixture-v1')
                  for rule_id,src,dest in fixture['rewrites'])
    modes = {
        'A_lexical': HybridCandidateRetriever(index),
        'B_curated_rewrite': HybridCandidateRetriever(index, planner=QueryPlanner(rules)),
        'D_rewrite_constraints': HybridCandidateRetriever(index, planner=QueryPlanner(rules),document_tags=tags),
    }
    totals = defaultdict(lambda: [0,0,0])
    table = []
    for case in fixture['queries']:
        row = {'case_id':case['id'],'query':case['text']}
        for mode, retriever in modes.items():
            opts = {}
            if mode == 'D_rewrite_constraints':
                opts = {'document_language':case.get('language'),
                        'required_tags':case.get('required_tags',()),
                        'forbidden_tags':case.get('forbidden_tags',()),
                        'block_negated_terms':case.get('block_negated_terms',False)}
            result = retriever.search(case['text'],top_k=10,per_source_limit=100,**opts)
            returned={candidate.url for candidate in result.candidates}
            gold={ids[id] for id in case['positive']}
            negative={ids[id] for id in case['hard_negative']}
            hit=len(returned & gold)
            hardneg=len(returned & negative)
            row[mode]={'positive_recalled':hit,'positive_total':len(gold),
                       'hard_negatives_returned':hardneg,'candidate_count':len(returned)}
            totals[mode][0] += hit
            totals[mode][1] += len(gold)
            totals[mode][2] += hardneg
        table.append(row)
    result={
        'warning':fixture['warning'],
        'important_limit':'No C/vector mode in measured benchmark: no independently trained or validated embeddings present.',
        'n_documents':len(docs), 'n_queries':len(table),
        'modes':{mode:{'constructed_recall_at_10':(v[0]/v[1] if v[1] else None),
                       'constructed_positive_hits':v[0],'constructed_positive_total':v[1],
                       'hard_negative_inclusions':v[2]} for mode,v in totals.items()},
        'cases':table,
    }
    return result


if __name__ == '__main__':
    print(json.dumps(main(),ensure_ascii=False,indent=2))
