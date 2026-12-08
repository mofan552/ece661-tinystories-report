"""Condition-level overlap keys; keep per-run corpus provenance unchanged."""

import re
import warnings


def condition_overlap(row):
    """Return a derived E2 row keyed by own subset, warning on foreign/invalid subset labels.

    Args: row, one per-run summary or histogram with metric and training seed.
    Returns: original row for unrelated metrics, otherwise a copy; never mutates input.
    """
    parts = row['metric'].split('/')
    if len(parts) != 8 or parts[0] != 'E2' or not parts[6].startswith('train_random_s'):
        return row
    corpus = parts[6]
    match = re.fullmatch(r'train_random_s([0-9]+)', corpus)
    if match and row['seed'] is not None and int(match[1]) == row['seed']:
        parts[6] = 'train_random_own'
        return row | {'corpus': parts[6], 'metric': '/'.join(parts)}
    issue = f'{corpus}: corpus seed does not match training seed {row["seed"]}'
    if 'corpus_warning' not in row:
        warnings.warn(issue, UserWarning, stacklevel=2)
    return row | {'corpus_warning': issue}
