# LinkFollower

A Sublime Text plugin to follow Web and file links.

## Features

- Recognizes:
  - Markdown style references to:
    - Web pages that start with `http://` or `https://`.
    - Local files with relative or absolute paths.
    - Local `.md` files with short form references e.g. `[[README]]`.
  - Raw links to:
    - Web pages that start with `http://` or `https://`.
    - Local files that start with `file://`.
- Right-click on a link shows context menu with:
  - Open Web links in the default browser.
  - Open local files in the Sublime Text editor.
- Ctrl right-click on a link immediately follows the link.
- Configuration:
  - Optionally outline all detected links.
  - Optionally add other regular expressions and associated commands.

## Installation

- Clone this repo into a folder named `LinkFollower` in your Sublime Text `Packages` folder:

  ```sh
  cd ~/.config/sublime-text/Packages
  git clone https://github.com/judcole/st-linkfollower ./LinkFollower
  ```

- Ensure that Package Control accepts the package:
  - Preferences | Package Settings | Package Control | Settings
    - `"installed_packages": [ ... "LinkFollower" ... ]`
