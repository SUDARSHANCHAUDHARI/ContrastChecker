<h1 align="center">ContrastChecker</h1>

<p align="center">Computes the WCAG 2.x contrast ratio between two colours and reports AA/AAA pass/fail for normal and large text</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Computes the WCAG 2.x contrast ratio between two colours and reports AA/AAA pass/fail for normal and large text. Operationalises CurbCut (WCAG 2.2 AA) at design/test time. Stdlib only.

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="ContrastChecker screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Requires [SwiftBar](https://github.com/swiftbar/SwiftBar) (or xbar). Clone the repo, symlink the plugin into your SwiftBar plugins folder, then refresh SwiftBar.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/ContrastChecker.git
# use your SwiftBar plugins folder (set in SwiftBar → Preferences)
ln -sf "$PWD/ContrastChecker/contrastcheckerbar.py" "$HOME/Library/Application Support/SwiftBar/Plugins/contrastcheckerbar.py"
```

## Usage

```bash
python3 contrast.py "#1a1d27" "#e8e9f0"     # report
python3 contrast.py                          # dialog prompts for two colours
python3 contrast.py --about
```

## Requirements

- Python 3 (standard library only — no dependencies)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**ContrastChecker** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
