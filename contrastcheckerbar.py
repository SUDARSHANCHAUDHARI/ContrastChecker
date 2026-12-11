#!/usr/bin/env python3
# <xbar.title>ContrastChecker</xbar.title>
# <xbar.version>1.0</xbar.version>
# <xbar.author>Sudarshan</xbar.author>
# <xbar.desc>WCAG contrast ratio between two colours; AA/AAA pass-fail.</xbar.desc>
# <xbar.dependencies>python3</xbar.dependencies>
"""ContrastChecker — SwiftBar/xbar plugin. Prompts for two colours, shows the WCAG report."""
import os
import sys

HELPER = os.path.join(os.path.dirname(os.path.realpath(__file__)), "contrast.py")
PY = sys.executable or "/usr/bin/python3"

print("🎯")
print("---")
print(f'Check Contrast… | shell="{PY}" param1="{HELPER}" terminal=false')
print("---")
print("About ContrastChecker")
print("-- Version: 1.0")
print("-- Author: Sudarshan Chaudhari")
print("-- Company: SudarshanTechLabs")
print("-- © 2026 SudarshanTechLabs. All rights reserved.")
print("-- sunny.sudarshan@gmail.com | href=mailto:sunny.sudarshan@gmail.com")
print("Refresh | refresh=true")
