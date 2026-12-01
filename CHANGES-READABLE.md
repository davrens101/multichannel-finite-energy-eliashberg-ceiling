# Readable revision record

- Added a plain-language Overview and a Results at a glance table before the technical introduction. The headline Theorem 1 remains in the main text; supporting reductions and proofs remain in the appendices. Added a short proof sketch and cross-references to the figures.
- Byline now gives the corresponding email `davisrens@gmail.com`; the affiliation is unchanged and carries the requested submission-confirmation comment.
- Pages: 15 in `origin/main`'s manuscript PDF; 18 in this local build. No manuscript PDF is tracked by the repository, so the reviewed PDF remains untracked at `_readable/main.pdf`.
- Reviewed PDF: `_readable/main.pdf`; 252,337 bytes; SHA-256 `f031323f28a5769a88599eec868d4274669646805941c18489b94ed83f993088`.

## Figures and sources

- `paper/figures/cascade-schematic.pdf` and `.png`: schematic of the two-stage reflected-frequency argument, drawn by `paper/figures/build_figures.py` from the proof structure in Appendix A; no data are plotted.
- `paper/figures/ceiling-coefficients.pdf` and `.png`: the scalar reference and two proved coefficients. The generator uses the exact coefficient formulas in Table 2 of `paper/main.tex` (the scalar reference is the table's quoted decimal); the manuscript caption links the plot to equation `eq:overview-ceiling` and states these are model ceilings, not measurements. Both PNG exports are below 1400 px wide.

## Verbatim check

Command run from the repository root, comparing `origin/main` (not the revised HEAD) with `paper/main.tex`. It extracts theorem, lemma, proposition, corollary, and conjecture environments including optional titles, removes `\\label`/`\\ref`/`\\eqref`/`\\autoref`, normalizes whitespace, and compares the sorted statements:

```sh
python - <<'PY'
import re, subprocess
from pathlib import Path
base = subprocess.check_output(['git', 'show', 'origin/main:paper/main.tex'], text=True)
new = Path('paper/main.tex').read_text()
backslash = re.escape(chr(92))
env = re.compile(backslash + r'begin\{(theorem|lemma|proposition|corollary|conjecture)\}(?:\[([^\]]*)\])?(.*?)' + backslash + r'end\{\1\}', re.S)
ref = re.compile(backslash + r'(?:label|ref|eqref|autoref)\{[^{}]*\}')
def extract(s):
    out=[]
    for m in env.finditer(s):
        text=' '.join([m.group(1), m.group(2) or '', m.group(3)])
        text=ref.sub('', text)
        out.append((m.group(1), ' '.join(text.split())))
    return sorted(out)
a,b=extract(base),extract(new)
print(f'origin/main environments: {len(a)}; revised environments: {len(b)}')
print('normalized theorem-like diff: ' + ('EMPTY' if a==b else 'NONEMPTY'))
if a!=b: raise SystemExit(1)
PY
```

Output:

```text
origin/main environments: 8; revised environments: 8
normalized theorem-like diff: EMPTY
```

The manuscript was built locally with Tectonic. The recorded build-log scan found 0 overfull boxes, 0 underfull boxes, 0 undefined references, and 0 undefined citations. Every one of the 18 final PDF pages was rendered at 2x and visually reviewed; the final page layout keeps the certificate table with its complete lead-in and continuation paragraph.
