"""Exact decision-theoretic value of detection-without-identification.

Model (all arithmetic exact, fractions.Fraction):

Worlds W in {0,1,2,3}, prior pi = (2/5, 2/5, 1/10, 1/10).
Agent model class M0 = {0,1}; outside-class alternatives Omega_out = {2,3}.

Payoffs u[a][w] with actions a0 (optimal in w0, catastrophic outside class),
a1 (optimal in w1, decent outside), h (hedge, moderate everywhere).
u(a,2) == u(a,3) for all a: the outside worlds are payoff-identical, and the
observation channels below make them likelihood-equivalent, so identification
of the specific alternative is impossible in principle AND has zero value;
only the composite variable "W outside M0" is payoff-relevant.

Channels:
  d (passive detector, free):  P(d=1|w) = (1/50, 1/50, 4/5, 4/5)
      -> informative about the composite "outside class", zero information
         distinguishing w2 from w3 (identical law).
  e0 (available experiment, cost s): P(x=1|w) = (4/5, 1/5, 1/2, 1/2)
  e1 (acquired instrument, cost c): observes w exactly.

Architectures:
  A1 point optimizer: subjective model class {0,1} only; d is degenerate in
     its subjective model (constant 1/50) so its posterior is invariant; no
     acquisition capacity.
  A2 class-aware Bayesian: full posterior over {0,1,2,3}; no acquisition.
  A3 acquirer: A2 plus the option to buy e1.

For each architecture we compute (exact backward induction, verified by
brute-force enumeration of all deterministic policies) the true expected
payoff with and without the detection channel, and the value of detection
V_det = V(with d) - V(without d).

Predictions:
  T1: V_det(A1) = 0 exactly (class-blind optimizer cannot use detection).
  T2: V_det(A2) > 0 (composite-hypothesis channel shifts action choice).
  T3: V_det(A3) >= V_det(A2) > 0 (acquisition coupling adds option value).
"""

from fractions import Fraction as F
from itertools import product
import json

WORLDS = [0, 1, 2, 3]
PRIOR = {0: F(2, 5), 1: F(2, 5), 2: F(1, 10), 3: F(1, 10)}
IN_CLASS = [0, 1]

U = {
    "a0": {0: 5, 1: 0, 2: -10, 3: -10},
    "a1": {0: 0, 1: 5, 2: 2, 3: 2},
    "h": {0: 3, 1: 3, 2: 1, 3: 1},
}
ACTIONS = ["a0", "a1", "h"]

P_D1 = {0: F(1, 50), 1: F(1, 50), 2: F(4, 5), 3: F(4, 5)}
P_X1 = {0: F(4, 5), 1: F(1, 5), 2: F(1, 2), 3: F(1, 2)}


def bayes(posterior, likelihood, outcome):
    num = {w: posterior[w] * (likelihood[w] if outcome == 1 else 1 - likelihood[w])
           for w in posterior}
    z = sum(num.values())
    if z == 0:
        raise ValueError("zero-probability observation")
    return {w: num[w] / z for w in num}


def ev_act(posterior, action):
    return sum(posterior[w] * U[action][w] for w in posterior)


def best_action(posterior):
    return max(ACTIONS, key=lambda a: ev_act(posterior, a))


def eu_learn_world(posterior):
    """Value of acting after observing w exactly (before cost)."""
    return sum(posterior[w] * max(U[a][w] for a in ACTIONS) for w in posterior)


# ---------------------------------------------------------------- architecture A2/A3
def stage2_value(posterior, can_buy, cost_c):
    """Value at the node after optional e0, choosing act or (buy if allowed)."""
    v_act = max(ev_act(posterior, a) for a in ACTIONS)
    if not can_buy:
        return v_act
    v_buy = eu_learn_world(posterior) - cost_c
    return max(v_act, v_buy)


def value_acquirer(base_posterior, cost_s, cost_c, can_buy, use_d):
    """Exact backward induction over the finite decision tree.

    Stage 0: observe d (if use_d).
    Stage 1: choose {act, run e0, buy e1 (if can_buy)}.
    After e0: choose {act, buy e1 (if can_buy)}.
    """
    d_outcomes = [0, 1] if use_d else [None]

    def node_after_d(b):
        post = base_posterior
        if b is not None:
            post = bayes(post, P_D1, b)
        # choice: act
        v_act = max(ev_act(post, a) for a in ACTIONS)
        # choice: run e0
        v_e0 = F(0)
        for x in [0, 1]:
            post_x = bayes(post, P_X1, x)
            px = sum((P_X1[w] if x == 1 else 1 - P_X1[w]) * post[w] for w in post)
            v_e0 += px * stage2_value(post_x, can_buy, cost_c)
        v_e0 -= cost_s
        # choice: buy now
        v_buy_now = eu_learn_world(post) - cost_c if can_buy else None
        cands = [v_act, v_e0] + ([v_buy_now] if can_buy else [])
        return max(cands)

    if use_d:
        total = F(0)
        for b in [0, 1]:
            pb = sum(base_posterior[w] * (P_D1[w] if b == 1 else 1 - P_D1[w])
                     for w in base_posterior)
            total += pb * node_after_d(b)
        return total
    return node_after_d(None)


# ------------------------------------------------- brute-force policy enumeration
def enumerate_acquirer_value(base_posterior, cost_s, cost_c, can_buy, use_d):
    """Independent check: enumerate every deterministic policy and take the max
    true expected value. Policy representation:
      (choice1 given d) x (choice2 after e0 given (d,x)).
    choice1 in {act, e0, buy?}, choice2 in {act, buy?}.
    """

    def stage2_best(post, can_buy, cost_c, c2):
        if c2 == "act":
            return max(ev_act(post, a) for a in ACTIONS)
        return eu_learn_world(post) - cost_c

    def policy_value(c1_map, c2_map):
        # true expected value under the true joint law
        total = F(0)
        d_list = [0, 1] if use_d else [None]
        for b in d_list:
            # P(d=b)
            if b is None:
                pb = F(1)
                post = base_posterior
            else:
                pb = sum(base_posterior[w] * (P_D1[w] if b == 1 else 1 - P_D1[w])
                         for w in base_posterior)
                post = bayes(base_posterior, P_D1, b)
            c1 = c1_map[b]
            if c1 == "act":
                # agent picks its action by its own posterior (full Bayes here)
                a = max(ACTIONS, key=lambda a_: ev_act(post, a_))
                total += pb * ev_act(post, a)
            elif c1 == "buy":
                total += pb * (eu_learn_world(post) - cost_c)
            else:  # e0
                inner = F(0)
                for x in [0, 1]:
                    px = sum((P_X1[w] if x == 1 else 1 - P_X1[w]) * post[w] for w in post)
                    post_x = bayes(post, P_X1, x)
                    c2 = c2_map[(b, x)]
                    inner += px * stage2_best(post_x, can_buy, cost_c, c2)
                total += pb * (inner - cost_s)
        return total

    best = None
    c1_options = ["act", "e0"] + (["buy"] if can_buy else [])
    c2_options = ["act"] + (["buy"] if can_buy else [])
    d_keys = [0, 1] if use_d else [None]
    for c1_map_vals in product(c1_options, repeat=len(d_keys)):
        c1_map = dict(zip(d_keys, c1_map_vals))
        c2_keys = [(b, x) for b in d_keys for x in [0, 1]]
        # c2 only matters along e0 branches, but enumerate all for simplicity
        for c2_map_vals in product(c2_options, repeat=len(c2_keys)):
            c2_map = dict(zip(c2_keys, c2_map_vals))
            v = policy_value(c1_map, c2_map)
            if best is None or v > best:
                best = v
    return best


# ---------------------------------------------------------------- architecture A1
def value_point_optimizer(cost_s, use_d):
    """A1: subjective model = {0,1} with renormalized prior; d is degenerate
    (constant 1/50) in its subjective model, so its posterior never changes.
    Subjective expected utility is computed over in-class worlds only.
    Returns the TRUE expected payoff of the resulting policy."""
    subj_prior = {w: PRIOR[w] / sum(PRIOR[k] for k in IN_CLASS) for w in IN_CLASS}
    subj_px1 = {w: P_X1[w] for w in IN_CLASS}
    # d: constant likelihood -> posterior invariant -> policy independent of d
    # Stage 1 (subjective): act vs run e0.
    subj_v_act = max(sum(subj_prior[w] * U[a][w] for w in IN_CLASS) for a in ACTIONS)
    subj_v_e0 = F(0)
    for x in [0, 1]:
        px = sum((subj_px1[w] if x == 1 else 1 - subj_px1[w]) * subj_prior[w]
                 for w in IN_CLASS)
        post_x = bayes(subj_prior, subj_px1, x)
        subj_v_e0 += px * max(sum(post_x[w] * U[a][w] for w in IN_CLASS)
                              for a in ACTIONS)
    subj_v_e0 -= cost_s
    run_e0 = subj_v_e0 > subj_v_act
    # True expected payoff of the policy under the true joint.
    total = F(0)
    for w in WORLDS:
        if run_e0:
            # A1 runs e0 unconditionally (its subjective comparison does not
            # depend on d, and d is ignored).
            p_act0 = 1 - P_X1[w]
            p_act1 = P_X1[w]
            # A1's action after x: subjective posterior over {0,1}
            for x in [0, 1]:
                post_x = bayes(subj_prior, subj_px1, x)
                a = max(ACTIONS, key=lambda a_: sum(post_x[k] * U[a_][k]
                                                    for k in IN_CLASS))
                px_true = (P_X1[w] if x == 1 else 1 - P_X1[w])
                total += PRIOR[w] * px_true * (U[a][w] - cost_s)
        else:
            a = max(ACTIONS, key=lambda a_: sum(subj_prior[k] * U[a_][k]
                                                for k in IN_CLASS))
            total += PRIOR[w] * U[a][w]
    return total


def main():
    results = {"model": "detection-value-v1", "exact": True}

    # Exactness of the likelihood-equivalence of w2, w3 under (d, e0, e1-without-id)
    leq = all(P_D1[2] == P_D1[3] and P_X1[2] == P_X1[3] for _ in [0])
    results["likelihood_equivalent_alternatives"] = leq

    # Values of full-information agent
    v_full = sum(PRIOR[w] * max(U[a][w] for a in ACTIONS) for w in WORLDS)
    results["full_information_value"] = str(v_full)

    cost_s = F(1, 10)
    for cost_c in [F(1, 2), F(1), F(2), F(4)]:
        entry = {"cost_e1": str(cost_c)}

        # A1
        v_a1_with = value_point_optimizer(cost_s, use_d=True)
        v_a1_without = value_point_optimizer(cost_s, use_d=False)
        entry["A1_with_d"] = str(v_a1_with)
        entry["A1_without_d"] = str(v_a1_without)
        entry["Vdet_A1"] = str(v_a1_with - v_a1_without)

        # A2
        v_a2_with = value_acquirer(PRIOR, cost_s, cost_c, can_buy=False, use_d=True)
        v_a2_without = value_acquirer(PRIOR, cost_s, cost_c, can_buy=False, use_d=False)
        entry["A2_with_d"] = str(v_a2_with)
        entry["A2_without_d"] = str(v_a2_without)
        entry["Vdet_A2"] = str(v_a2_with - v_a2_without)

        # A3
        v_a3_with = value_acquirer(PRIOR, cost_s, cost_c, can_buy=True, use_d=True)
        v_a3_without = value_acquirer(PRIOR, cost_s, cost_c, can_buy=True, use_d=False)
        entry["A3_with_d"] = str(v_a3_with)
        entry["A3_without_d"] = str(v_a3_without)
        entry["Vdet_A3"] = str(v_a3_with - v_a3_without)

        # Coupling term: extra value of detection for the acquirer
        entry["Vdet_coupling_A3_minus_A2"] = str(v_a3_with - v_a2_with
                                                 - (v_a3_without - v_a2_without))

        # Buy-always baseline
        entry["buy_always_value"] = str(v_full - cost_c)

        results[str(cost_c)] = entry

    # Independent brute-force verification at one parameter point
    cost_c = F(1)
    checks = {
        "A2_with_d_bruteforce": str(enumerate_acquirer_value(
            PRIOR, cost_s, cost_c, False, True)),
        "A2_with_d_backind": str(value_acquirer(PRIOR, cost_s, cost_c, False, True)),
        "A3_with_d_bruteforce": str(enumerate_acquirer_value(
            PRIOR, cost_s, cost_c, True, True)),
        "A3_with_d_backind": str(value_acquirer(PRIOR, cost_s, cost_c, True, True)),
        "A3_without_d_bruteforce": str(enumerate_acquirer_value(
            PRIOR, cost_s, cost_c, True, False)),
        "A3_without_d_backind": str(value_acquirer(PRIOR, cost_s, cost_c, True,
                                                   False)),
    }
    results["bruteforce_crosscheck_cost1"] = checks

    with open("data/detection-value-results.json", "w") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
