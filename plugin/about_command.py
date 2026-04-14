# 2026-04-12    About command

import sublime
import sublime_plugin

from .constants import __author__, __version__, PACKAGE_NAME


class About_jc_linkerCommand(sublime_plugin.WindowCommand):
    def run(self):
        sublime.message_dialog(
            PACKAGE_NAME + "\nVersion: " + __version__ + "\nAuthor: " + __author__
        )
