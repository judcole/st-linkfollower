# 2026-04-14    LinkFollower Sublime plugin initialization

from sys import version_info

import sublime

from .about_command import AboutLinkFollowerCommand
from .constants import __version__, PACKAGE_NAME
from .link_commands import (
    LinkFollowerClickCommand,
    LinkFollowerContextCommand,
    LinkFollowerEventCommand,
    LinkFollowerOpenCommand,
)
from .logger import log


__all__ = (
    "AboutLinkFollowerCommand",
    "LinkFollowerClickCommand",
    "LinkFollowerContextCommand",
    "LinkFollowerEventCommand",
    "LinkFollowerOpenCommand",
)


def entry() -> None:
    ready = True

    log.info(
        "%s version: %s (Python %s)",
        PACKAGE_NAME,
        __version__,
        ".".join(map(str, version_info[:3])),
    )
    log.debug("Plugin initialization " + ("succeeded." if ready else "failed."))


def plugin_loaded() -> None:

    def call_entry():
        sublime.set_timeout_async(lambda: entry(), 100)

    try:
        from package_control import events

        if events.install(PACKAGE_NAME) or events.post_upgrade(PACKAGE_NAME):
            call_entry()
        else:
            call_entry()
    except ImportError:
        call_entry()


def plugin_unloaded() -> None:
    log.debug("Plugin unloaded")
