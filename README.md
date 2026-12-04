# Herdr Layouts

Two workspace layouts for [Herdr Desktop](https://github.com/herdrdev/herdr-app). Pick a terminal-first workspace with session detail, or a compact everyday layout.

[![CI](https://github.com/oleg-koval/herdr-layouts/actions/workflows/ci.yml/badge.svg)](https://github.com/oleg-koval/herdr-layouts/actions/workflows/ci.yml)

| Layout | Use it for |
| --- | --- |
| [Fielddesk](fielddesk/RECIPE.md) | Working across agents with a persistent queue, worktree toolbar, session tree and handoff panel. |
| [Shared](shared/RECIPE.md) | Keeping project context, terminals and a collapsible side panel in a familiar desktop layout. |

## Install

1. Open the recipe and install its required [Herdr Mods](https://github.com/oleg-koval/herdr-mods) packs.
2. Copy the selected recipe's `layouts/` files into your Herdr app home's `layouts/` directory. Pick a new name if the destination already exists.
3. When using the original filename, register the pack by copying `herdr.json` into `packs/oleg-koval/fielddesk/` or `packs/oleg-koval/shared/` under your Herdr app home.
4. In a running Herdr window, switch with `herdr-app do layout.switch --name fielddesk` or `herdr-app do layout.switch --name shared`.

The recipes were extracted from a working Herdr Desktop 0.1.17 setup on macOS. Each layout uses Herdr's bundled components for tabs, panes and spaces.

## Contribute

Run `python3 -m unittest discover -s tests` before opening a pull request. Include the viewport and Herdr version for rendering issues. See [license](LICENSE) and [notices](NOTICE).
