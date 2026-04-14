# 2026-04-13    Link follower commands

import os
import shlex
import sublime
import sublime_plugin
import subprocess
import webbrowser

from sublime import View

from .constants import PACKAGE_NAME
from .logger import log

# Test URLs
# - [[AI]] ```https://test.com```
# [Bash](~/.bashrc)
# https://xxx/()1>xx
# https://xxx/()1x x
# [Syntro](https://github.com/bekturaslan/syntro-astro)


def _find_matching_regions(view, link_def):
    """Find the matching regions for a link definition"""
    # log.info("Find the matching regions for a link definition")

    # Determine link type
    if "link" in link_def:
        link_type = "link"
    elif "command" in link_def:
        link_type = "command"
    else:
        return None, None, None

    # Find all matching occurences
    extract = []
    regions = view.find_all(link_def["regex"], 0, link_def[link_type], extract)

    # Return what we found
    return link_type, extract, regions


def _get_link_definitions(settings):
    """Get a list of the link definitions from the user settings"""

    # Get any definitions from the user settings
    link_definitions = settings.get("link_definitions") or []
    # log.info(link_definitions)

    # Return the definitions
    return link_definitions


class LinkFollowerClickCommand(sublime_plugin.TextCommand):
    """Handle Ctrl Right Click operations"""

    def run(self, edit: sublime.Edit):
        """Handle a Ctrl Right Click"""
        log.info("Handle a Ctrl Right Click")

        # Look up the link at the current location
        self.view.run_command("jc_link_follower_context")


class LinkFollowerContextCommand(sublime_plugin.TextCommand):
    """Handle context menu operations"""

    # ToDo: Handle "#nnn-ref" for local links

    context_menu = ""

    def run(self, edit: sublime.Edit):
        """Handle a click on the context menu option"""
        log.info("Handle a click on the context menu option")

        link_type, link_def, link_or_path, command_str = self._find_first_match(
            self.view
        )

        if link_type == "link":
            # A Web link so pass it to the browser
            log.debug(link_or_path)
            webbrowser.open(link_or_path)
        elif link_type == "command":
            # A command so extract and execute it
            log.info("Command string: " + command_str)

            # Change to the base folder of the active window
            current_folder = sublime.expand_variables(
                "$folder", sublime.active_window().extract_variables()
            )
            if current_folder is not None and current_folder != "":
                os.chdir(current_folder)

            if "/opt/sublime" in command_str and ":" not in link_or_path:
                # Edit with sublime so extract the filename and open the window directly
                filename = command_str.split("'")
                sublime.active_window().open_file(filename[1])
            else:
                # Execute the command
                command = shlex.split(command_str)
                try:
                    subprocess.Popen(command)
                except:
                    sublime.error_message(
                        PACKAGE_NAME + " error executing: \n\n" + " ".join(command)
                    )

    def description(self):
        """Extract the description of the current link for the context menu"""
        log.info("Extract the description of the current link for the context menu")

        link_type, link_def, link_or_path, command_str = self._find_first_match(
            self.view
        )
        log.info(link_or_path)
        log.info(command_str)

        if link_type is None:
            self.context_menu = ""
            return self.context_menu

        if link_type == "link":
            if len(link_or_path) > 40:
                link_or_path = link_or_path[0:40] + "..."
        else:
            link_or_path = os.path.basename(link_or_path)
            log.info("File: " + link_or_path)

        self.context_menu = link_def["name"] + " '" + link_or_path + "'"

        log.info("Context: " + self.context_menu)
        return "Open " + self.context_menu

    def _find_first_match(self, view):
        """Find the first matching expression"""
        log.info("Find the first matching expression")

        settings = sublime.load_settings(PACKAGE_NAME + ".sublime-settings")
        link_definitions = _get_link_definitions(settings)

        # Loop through link expression definitions
        for link_def in link_definitions:
            # log.info("Definition: " + str(link_def))

            # Find the matching regions for the link definition
            link_type, extract, regions = _find_matching_regions(view, link_def)

            # Loop through the current selections finding their matches
            if regions:
                for sel in view.sel():
                    for region in zip(regions, extract):
                        file_region = region[0]
                        if sel.b >= file_region.a and sel.a <= file_region.b:
                            # Found the match for the selection so extract the actual link
                            link_or_path = view.substr(file_region)
                            command_str = region[1]

                            if link_type == "command":
                                # A command so remove some special cases
                                link_or_path = link_or_path.replace("%20", " ").replace(
                                    "file://", ""
                                )
                                command_str = command_str.replace("%20", " ").replace(
                                    "file://", ""
                                )

                            log.info("Found: " + link_or_path)

                            # Return the context menu
                            return link_type, link_def, link_or_path, command_str

        # No matches found
        return None, None, None, None

    def is_visible(self, paths=None):
        """Get whether or not the context option is visible"""
        if self.context_menu != "":
            return True
        else:
            return False


class LinkFollowerEventCommand(sublime_plugin.EventListener):
    """Handle edit events"""

    def on_activated_async(self, view):
        self._highlight(view)

    def on_post_save_async(self, view):
        self._highlight(view)

    def on_load(self, view):
        self._highlight(view)

    def on_text_command(self, view: View, command_name: str, args):
        """Handle a text command"""
        # log.info(command_name + ": " + str(args))

        if command_name == "jc_link_follower_click":
            # Our command so move the cursor to where the click occurred
            event = args["event"]
            text_position = view.window_to_text((event["x"], event["y"]))
            selections = view.sel()
            if selections:
                # Clear and set the single selection
                selections.clear()
                selections.add(sublime.Region(text_position))

    def _highlight(self, view):
        """Set up link highlights in current view"""
        log.info("Set up link highlights in current view")

        settings = sublime.load_settings(PACKAGE_NAME + ".sublime-settings")
        link_definitions = _get_link_definitions(settings)

        link_highlight_style = settings.get("link_highlight_style")
        # log.info(link_highlight_style)

        link_highlight_outline = settings.get("link_highlight_outline", True)

        flags = sublime.DRAW_NO_FILL
        if not link_highlight_outline:
            flags = sublime.HIDDEN
            # flags = sublime.DRAW_SOLID_UNDERLINE

        # Loop through link expression definitions
        for link_def in link_definitions:
            # log.info("Definition: " + str(link_def))

            # Find the matching regions for the link definition
            link_type, extract, regions = _find_matching_regions(view, link_def)

            # Loop through the current selections finding their matches
            if regions:
                for sel in view.sel():
                    # Add highlighted regions for each match
                    view.add_regions(
                        PACKAGE_NAME + link_def["name"],
                        regions,
                        link_def["style"],
                        (link_highlight_style if link_highlight_style else ""),
                        flags,
                    )


class LinkFollowerOpenCommand(sublime_plugin.WindowCommand):
    """Handle Open Document Command"""

    def run(self):
        log.info("Handle Open Document Command")
