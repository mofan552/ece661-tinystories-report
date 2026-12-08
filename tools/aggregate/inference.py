"""Five-training-run inference without item-level pseudoreplication."""

import math
from statistics import mean, stdev

SEEDS = tuple(range(661, 666))
T95 = 2.7764451051977987
T90 = 2.131846786326649


def paired_interval(result, confidence):
    """Return a t4 interval from a paired result and confidence; preserve existing outputs.

    Args: result from paired(), confidence in (0, 1). Returns: (low, high) or pending Nones.
    """
    if not 0 < confidence < 1:
        raise ValueError('Confidence must be strictly between zero and one')
    if result['df'] != 4 or result['expected_n'] != 5:
        raise ValueError('Paired interval requires five pairs and df=4')
    if result['status'] != 'complete':
        return None, None
    # Preserve the frozen constants for the existing 90% and 95% intervals.
    critical = {0.90: T90, 0.95: T95}.get(confidence)
    if critical is None:
        low, high = 0.0, 1.0
        while t4_pvalue(high) > 1 - confidence:
            high *= 2
        for _ in range(80):
            midpoint = (low + high) / 2
            if t4_pvalue(midpoint) > 1 - confidence:
                low = midpoint
            else:
                high = midpoint
        critical = (low + high) / 2
    half_width = critical * result['sd'] / math.sqrt(5)
    return result['mean'] - half_width, result['mean'] + half_width


def holm(p_values, family_size):
    """Adjust named two-sided p values; retain pending slots in family_size."""
    if len(p_values) != family_size:
        raise ValueError('All family slots, including pending outcomes, must be supplied')
    if any(p is not None and (not math.isfinite(p) or not 0 <= p <= 1)
           for p in p_values.values()):
        raise ValueError('p-values must be finite in [0, 1] or pending None')
    ordered = sorted((p, key) for key, p in p_values.items() if p is not None)
    result = dict.fromkeys(p_values)
    previous = 0.0
    for rank, (p, key) in enumerate(ordered):
        previous = max(previous, min(1.0, (family_size - rank) * p))
        result[key] = previous
    return result


def t4_pvalue(t_value):
    """Return the regularized beta I_z(2, 1/2), z=4/(4+t²), for a two-sided t4 tail.

    Its exact integral is (1-x)²(1+x/2), x=sqrt(1-z). Evaluate 1-x as
    z/(1+x), avoiding tail cancellation; hypot and divided products avoid overflow.
    Args: t_value, a real statistic (infinity allowed, NaN rejected). Returns: p in [0,1].
    """
    if math.isnan(t_value):
        raise ValueError('NaN t statistic')
    if math.isinf(t_value):
        return 0.0
    hypotenuse = math.hypot(t_value, 2)
    x = abs(t_value) / hypotenuse
    z = (2 / hypotenuse) ** 2
    complement = z / (1 + x)
    return complement ** 2 * (1 + x / 2)


def describe(values, seeds=SEEDS):
    """Summarize a seed-indexed mapping; incomplete runs remain pending, never zero-filled."""
    available = {s: values[s] for s in seeds if s in values and math.isfinite(values[s])}
    result = {'n': len(available), 'expected_n': len(seeds),
              **{f'seed_{s}': available.get(s) for s in seeds},
              'status': 'complete' if len(available) == len(seeds) else 'pending'}
    result.update(mean=mean(available.values()) if available else None,
                  sd=stdev(available.values()) if len(available) > 1 else None)
    return result


def paired(left, right, seeds=SEEDS):
    """Return seed differences, paired t4 interval/p and TOST90 equivalence assessment."""
    seeds = tuple(seeds)
    if len(seeds) != 5 or len(set(seeds)) != 5:
        raise ValueError('Paired df=4 inference requires exactly 5 distinct seeds')
    differences = {s: left[s] - right[s] for s in seeds if s in left and s in right}
    result = describe(differences, seeds)
    result.update(method='paired t', df=4, interval='95% pointwise, unadjusted',
                  p=None, ci95_low=None, ci95_high=None, ci90_low=None, ci90_high=None,
                  practical='inconclusive', threshold_nats=0.03,
                  practical_scope='pointwise (TOST not multiplicity-adjusted)')
    if result['status'] != 'complete':
        return result
    se = result['sd'] / math.sqrt(5)
    delta = result['mean']
    statistic = delta / se if se else (math.copysign(math.inf, delta) if delta else 0)
    result.update(p=t4_pvalue(statistic), ci95_low=delta - T95 * se,
                  ci95_high=delta + T95 * se, ci90_low=delta - T90 * se,
                  ci90_high=delta + T90 * se)
    if result['ci95_low'] > 0.03:
        result['practical'] = 'meaningful increase'
    elif result['ci95_high'] < -0.03:
        result['practical'] = 'meaningful decrease'
    elif result['ci90_low'] > -0.03 and result['ci90_high'] < 0.03:
        result['practical'] = 'practically equivalent'
    result['point_estimate_class'] = ('increase' if delta > .03 else
                                      'decrease' if delta < -.03 else 'within +/-0.03')
    return result
