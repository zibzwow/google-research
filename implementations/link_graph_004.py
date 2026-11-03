"""Research 004: auditable link-graph models, NOT Google's production implementation.

Three variants:
  classic  -- equal transition probability per distinct linked target
  weighted -- externally supplied, synthetic/experimental per-link weights
  seeded   -- personalized teleport distribution, otherwise classic transitions

No automatic treatment of nofollow/ugc/sponsored: Google's real link handling is
not specified by public formula. These attributes are retained as metadata.
"""
from __future__ import annotations
from dataclasses import dataclass
from collections import defaultdict
from typing import Mapping, Iterable
import math


@dataclass(frozen=True)
class Link:
    source: str
    target: str
    weight: float = 1.0
    anchor: str = ""
    rel: str = ""  # metadata only, not interpreted as a numeric Google weight


@dataclass(frozen=True)
class GraphRank:
    scores: dict[str, float]
    iterations: int
    residual_l1: float
    mode: str
    dangling_nodes: tuple[str, ...]


def compute_pagerank(
    nodes: Iterable[str],
    links: Iterable[Link],
    *,
    mode: str = "classic",
    damping: float = 0.85,
    teleport: Mapping[str, float] | None = None,
    tol: float = 1e-12,
    max_iter: int = 10000,
) -> GraphRank:
    """Compute a stationary random-surfer distribution over an explicit graph.

    All documents MUST be supplied as nodes. Duplicate source-target hyperlinks
    count once (first occurrence), except in weighted mode where their weights
    are aggregated; this is our modeling choice, NOT a Google implementation fact.
    Dangling mass follows teleport distribution; teleport defaults to uniform.
    """
    names = tuple(sorted(set(nodes)))
    if not names or any(not n for n in names):
        raise ValueError("nodes must be nonempty and contain no blank identifiers")
    if mode not in ("classic", "weighted", "seeded"):
        raise ValueError("mode must be classic, weighted or seeded")
    if not (0.0 < damping < 1.0) or not math.isfinite(damping):
        raise ValueError("damping must be finite and strictly between 0 and 1")
    if not (tol > 0 and math.isfinite(tol) and max_iter > 0):
        raise ValueError("invalid solver tolerance or iteration limit")

    n = len(names)
    known = set(names)
    if teleport is None:
        p = {name: 1.0 / n for name in names}
    else:
        if any(name not in known for name in teleport):
            raise ValueError("teleport references unknown node")
        if any((v < 0 or not math.isfinite(v)) for v in teleport.values()):
            raise ValueError("teleport weights must be finite and nonnegative")
        z = sum(teleport.values())
        if not (z > 0 and math.isfinite(z)):
            raise ValueError("teleport distribution requires positive finite total")
        p = {name: teleport.get(name, 0.0) / z for name in names}

    adj = {name: {} for name in names}
    for e in links:
        if e.source not in known or e.target not in known:
            raise ValueError(f"edge outside explicit graph: {e.source} -> {e.target}")
        if e.weight < 0 or not math.isfinite(e.weight):
            raise ValueError("link weight must be finite and nonnegative")
        if mode == "weighted":
            adj[e.source][e.target] = adj[e.source].get(e.target, 0.0) + e.weight
        else:
            adj[e.source][e.target] = 1.0
    transitions = {}
    for src, dests in adj.items():
        total = sum(dests.values())
        transitions[src] = {dst: val / total for dst, val in dests.items() if val > 0} if total > 0 else {}
    dangling = tuple(name for name in names if not transitions[name])
    rank = dict(p)
    last_delta = float("inf")
    for iteration in range(1, max_iter + 1):
        dangling_mass = sum(rank[node] for node in dangling)
        next_rank = {name: (1 - damping) * p[name] + damping * dangling_mass * p[name] for name in names}
        for src, out in transitions.items():
            for dst, transition_probability in out.items():
                next_rank[dst] += damping * rank[src] * transition_probability
        # no post hoc renormalization: conservation of probability is tested
        last_delta = sum(abs(next_rank[k] - rank[k]) for k in names)
        rank = next_rank
        if last_delta <= tol:
            break
    return GraphRank(scores=rank, iterations=iteration, residual_l1=last_delta,
                     mode=mode, dangling_nodes=dangling)


def demo():
    nodes = ["trusted", "reference", "guide", "portal", "product", "isolated"]
    links = [
        Link("trusted", "guide", 3.0, "useful guide"),
        Link("trusted", "portal", 1.0),
        Link("reference", "trusted", 2.0),
        Link("reference", "guide", 1.0),
        Link("guide", "product", 2.0),
        Link("portal", "product", 1.0),
        Link("product", "guide", 1.0),
    ]
    outputs = {
        "classic": compute_pagerank(nodes, links, mode="classic"),
        "weighted": compute_pagerank(nodes, links, mode="weighted"),
        "seeded": compute_pagerank(nodes, links, mode="seeded", teleport={"trusted": 0.7, "reference": 0.3}),
    }
    print("SIMULATED GRAPH: six invented nodes, invented edges and weights; NOT Google output")
    print(f"{'node':<12} {'classic':>12} {'weighted':>12} {'seeded':>12}")
    for name in sorted(nodes):
        print(f"{name:<12} " + " ".join(f"{outputs[m].scores[name]:>12.6f}" for m in ("classic", "weighted", "seeded")))
    print("Mass and convergence:")
    for m, out in outputs.items():
        print(f"  {m:<8}: sum={sum(out.scores.values()):.12f} residual={out.residual_l1:.3g} iterations={out.iterations}")


if __name__ == "__main__":
    demo()
