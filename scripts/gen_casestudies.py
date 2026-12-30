# -*- coding: utf-8 -*-
"""
Fill the seven case-study sections for all 50 projects, in both languages.

Replaces the 【placeholder】 strings in site/parts/20-data.js (English) and
site/parts/22-data-fa.js (Persian) with prose written per project: the
challenge names that project's actual constraint, the research names the
alternatives weighed and why the loser lost, and the architecture is an ASCII
diagram of that system's own data path — the .cs-arch block is monospace with
white-space:pre, so it must be a diagram rather than a paragraph.

Content lives in four modules so it stays reviewable:
    _cs_hw.py       hardware & control
    _cs_sw_ai.py    software/platforms + first AI projects
    _cs_ai2_ops.py  remaining AI + data/ops
    _cs_web.py      web & digital product

Run:  python3 scripts/gen_casestudies.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

from _cs_hw import NOTES as N_HW            # noqa: E402
from _cs_sw_ai import NOTES as N_SW         # noqa: E402
from _cs_ai2_ops import NOTES as N_OPS      # noqa: E402
from _cs_web import NOTES as N_WEB          # noqa: E402

NOTES = {**N_HW, **N_SW, **N_OPS, **N_WEB}

FIELDS = ('challenge', 'research', 'design', 'development', 'learned')
LANG_IDX = {'en': 0, 'fa': 1}


def esc(t):
    """Escape for a single-quoted JS string literal."""
    return (str(t).replace('\\', '\\\\')
                  .replace("'", "\\'")
                  .replace('\n', '\\n'))


def build_cs_block(pid, lang, indent='        '):
    """Return the replacement lines for one project's case-study fields."""
    n = NOTES[pid]
    i = LANG_IDX[lang]
    role_key = 'Role' if lang == 'en' else 'نقش'
    out = {
        'facts': f"{indent}facts: [{{ k: '{role_key}', v: '{esc(n['role'][i])}' }}],",
        'architecture': f"{indent}architecture: '{esc(n['arch'])}',",
    }
    for f in FIELDS:
        out[f] = f"{indent}{f}: '{esc(n[f][i])}',"
    return out


def patch(path, lang):
    src = open(path, encoding='utf-8').read()
    original = src
    filled = skipped = 0

    # Walk each project object: find "id: 'x'," then rewrite the fields that
    # follow inside its cs: { ... } block, up to the next "results:" line.
    for m in re.finditer(r"\n      id: '([a-z0-9]+)',", src):
        pid = m.group(1)
        if pid not in NOTES:
            skipped += 1
            continue

    for pid in NOTES:
        block = build_cs_block(pid, lang)
        # locate this project's cs block
        anchor = re.search(rf"\n      id: '{pid}',", src)
        if not anchor:
            print(f'  ! {pid}: project not found in {os.path.basename(path)}')
            continue
        start = anchor.start()
        end = src.find("\n    },\n", start)
        seg = src[start:end]

        new_seg = seg
        # facts line
        # re.sub interprets backslash escapes in the replacement string, which
        # turned the \n inside an escaped architecture diagram into a real
        # newline and produced an unterminated JS string literal. Pass the
        # replacement through a lambda so it is used verbatim.
        new_seg = re.sub(r"\n        facts: \[[^\]]*\],",
                         lambda _m: '\n' + block['facts'], new_seg, count=1)
        for f in FIELDS + ('architecture',):
            new_seg = re.sub(rf"\n        {f}: '(?:[^'\\]|\\.)*',",
                             lambda _m, _f=f: '\n' + block[_f], new_seg, count=1)
        if new_seg != seg:
            src = src[:start] + new_seg + src[end:]
            filled += 1

    open(path, 'w', encoding='utf-8').write(src)
    changed = src != original
    left = src.count('【')
    print(f'{os.path.basename(path)}: {filled} projects filled, '
          f'{left} placeholder(s) remaining' + ('' if changed else '  (no change)'))
    return left


print(f'{len(NOTES)} projects have written case studies\n')
remaining = 0
remaining += patch(os.path.join(ROOT, 'site/parts/20-data.js'), 'en')
remaining += patch(os.path.join(ROOT, 'site/parts/22-data-fa.js'), 'fa')

if remaining:
    print(f'\n{remaining} placeholder(s) still present — these projects have '
          f'no entry in the _cs_*.py modules.')
else:
    print('\nno 【placeholders】 left in either language')
