# 2026-04-12    Constant definitions

import sublime

__author__ = "Jud Cole (judcole)"
__version__ = "0.0.1"

IS_WINDOWS = sublime.platform() == "windows"
PACKAGE_NAME = __package__.partition(".")[0]
