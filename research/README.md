# Deep Research planning

NOVIKO's research design starts with a short project brief, converts goals into research questions, and asks the owner to review assumptions before evidence is gathered.

## Prototype

The Python planner creates five initial questions about demand, audience, competition, channels and content. It produces a JSON plan with unanswered questions and a review flag.

```bash
cd research
python3 planner.py example.json
python3 -m unittest -v
```

## Workflow design

1. Capture the goal, market and audience hypothesis.
2. Review research questions and refine the scope.
3. Identify candidate competitors and assess evidence of relevance.
4. Gather sources and distinguish observations from hypotheses.
5. Review findings before transferring approved decisions into Project Brain.

## Limits

The prototype uses templates. It does not browse, call an AI model, collect evidence or validate competitors. The broader Deep Research workflow is a product design. Example data is synthetic.

The code in this directory is available under the [MIT license](LICENSE).

## Evidence records

`evidence.validate_evidence` validates a claim, its kind and optional source URL. Observations require an HTTP(S) source. Every returned record remains pending review. URL validation does not verify source accuracy or accessibility.

```python
from evidence import validate_evidence

record = validate_evidence({
    "claim": "Learners may prefer short lessons",
    "kind": "hypothesis",
})
```

## Competitor candidates

`competitors.rank_candidates` sorts candidates by three reviewer-supplied scores from 0 to 5: audience fit, offer similarity and market overlap. Scores have equal weight. Incomplete candidates appear last with `needs_review` set. The ranking does not discover competitors or establish their market strength.
