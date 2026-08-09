# ContrastChecker

WCAG 2.x contrast ratio between two colours, with AA/AAA pass-fail for normal & large text.
Operationalises CurbCut (WCAG 2.2 AA) at design/test time. SwiftBar/xbar plugin + CLI. Stdlib only.

## Install (SwiftBar)
```bash
ln -sf "$PWD/contrastcheckerbar.py" \
  "$HOME/SUDARSHAN_CODE/sudarshan_repos/Config/AILaunchers/cockpit/plugins/contrastcheckerbar.py"
```

## Use
- 🎯 → **Check Contrast…** → enter foreground + background hex → dialog shows ratio + AA/AAA.
- CLI: `python3 contrast.py "#e8e9f0" "#1a1d27"` · `--about`

Thresholds: AA normal ≥4.5, AA large ≥3.0, AAA normal ≥7.0, AAA large ≥4.5.
