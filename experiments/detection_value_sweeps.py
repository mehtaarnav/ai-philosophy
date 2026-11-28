"""Robustness sweeps for the detection-value model.

Sweeps:
  1. Prior mass outside the model class q0 in {0.02,...,0.5} (rest split 0/1
     evenly): where is V_det(A2) zero vs positive?
  2. Detection power in {0.5, 0.65, 0.8, 0.95} at false-positive 1/50.
  3. Payoff variant with u(a,2) != u(a,3): identity becomes payoff-relevant,
     so identification acquires positive value; detection value for the
     acquirer changes.
All values exact rationals; written to data/detection-value-sweeps.json.
"""

from fractions import Fraction as F
import json

from detection_value import (WORLDS, U, ACTIONS, P_D1, P_X1, bayes, ev_act,
                             best_action, eu_learn_world, value_acquirer,
                             value_point_optimizer)

BASE_PRIOR = {0: F(2, 5), 1: F(2, 5), 2: F(1, 10), 3: F(1, 10)}
COST_S = F(1, 10)


def sweep_prior():
    out = []
    for q0_den in [50, 20, 10, 5, 2]:
        q0 = F(1, q0_den)
        prior = {0: (1 - q0) / 2, 1: (1 - q0) / 2, 2: q0 / 2, 3: q0 / 2}
        v_w = value_acquirer(prior, COST_S, F(1), False, True)
        v_wo = value_acquirer(prior, COST_S, F(1), False, False)
        out.append({"q0": str(q0), "Vdet_A2": str(v_w - v_wo)})
    return out


def sweep_power():
    out = []
    for num in [1, 2, 4, 19]:
        power = F(num, 20)
        pd1 = {0: F(1, 50), 1: F(1, 50), 2: power, 3: power}
        global P_D1
        old = dict(P_D1)
        P_D1.clear()
        P_D1.update(pd1)
        v_w = value_acquirer(BASE_PRIOR, COST_S, F(1), False, True)
        v_wo = value_acquirer(BASE_PRIOR, COST_S, F(1), False, False)
        P_D1.clear()
        P_D1.update(old)
        out.append({"power": str(power), "Vdet_A2": str(v_w - v_wo)})
    return out


def sweep_payoff_variant():
    """u(a,2) != u(a,3): identity payoff-relevant. w2 and w3 remain
    likelihood-equivalent under (d, e0), so identification of the specific
    alternative stays impossible from these channels; only acquiring e1
    (which reveals w) can identify. Compare architectures."""
    U_v2 = {
        "a0": {0: 5, 1: 0, 2: -10, 3: 2},
        "a1": {0: 0, 1: 5, 2: 2, 3: 6},
        "h": {0: 3, 1: 3, 2: 1, 3: 1},
    }
    old_U = {a: dict(U[a]) for a in ACTIONS}
    for a in ACTIONS:
        U[a].clear()
        U[a].update(U_v2[a])
    res = {}
    try:
        v_full = sum(BASE_PRIOR[w] * max(U[a][w] for a in ACTIONS) for w in WORLDS)
        res["full_information_value"] = str(v_full)
        for cost_c in [F(1), F(2)]:
            v_a2_w = value_acquirer(BASE_PRIOR, COST_S, cost_c, False, True)
            v_a2_wo = value_acquirer(BASE_PRIOR, COST_S, cost_c, False, False)
            v_a3_w = value_acquirer(BASE_PRIOR, COST_S, cost_c, True, True)
            v_a3_wo = value_acquirer(BASE_PRIOR, COST_S, cost_c, True, False)
            v_a1_w = value_point_optimizer(COST_S, True)
            v_a1_wo = value_point_optimizer(COST_S, False)
            res[str(cost_c)] = {
                "Vdet_A1": str(v_a1_w - v_a1_wo),
                "Vdet_A2": str(v_a2_w - v_a2_wo),
                "Vdet_A3": str(v_a3_w - v_a3_wo),
                "A3_with_d": str(v_a3_w),
                "buy_always": str(v_full - cost_c),
            }
    finally:
        for a in ACTIONS:
            U[a].clear()
            U[a].update(old_U[a])
    return res


def main():
    out = {
        "sweep_prior_q0_Vdet_A2": sweep_prior(),
        "sweep_power_Vdet_A2": sweep_power(),
        "payoff_variant_identity_relevant": sweep_payoff_variant(),
    }
    with open("../data/detection-value-sweeps.json", "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
