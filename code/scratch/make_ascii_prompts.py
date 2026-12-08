"""Render the frozen paper prompts with ASCII quotes. Pass --apply to write."""

import argparse
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
REFS = ROOT / 'references/eval'


def render():
    """Load source records and render YAML with only the four quote mappings in text."""
    rows = yaml.safe_load((REFS / 'fig9_11_prompts.yaml').read_text(encoding='utf-8'))
    table = str.maketrans({'“': '"', '”': '"', '‘': "'", '’': "'"})
    mapped = [dict(row, text=row['text'].translate(table)) for row in rows]
    return yaml.safe_dump(mapped, sort_keys=False, allow_unicode=True, width=10000)


def main():
    """Preview the derived prompt file or write it when explicitly requested."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    target = REFS / 'fig9_11_prompts_ascii_v1.yaml'
    content = render()
    if args.apply:
        target.write_text(content, encoding='utf-8')
    print(('wrote' if args.apply else 'would write'), target.name)


if __name__ == '__main__':
    main()
