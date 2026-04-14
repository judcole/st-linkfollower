# 2026-04-14    About command

import sublime
import sublime_plugin

from .constants import __author__, __version__, PACKAGE_NAME


class AboutLinkFollowerCommand(sublime_plugin.WindowCommand):
    def run(self):
        sublime.message_dialog(
            PACKAGE_NAME + "\nVersion: " + __version__ + "\nAuthor: " + __author__
        )
