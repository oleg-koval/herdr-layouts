# Fielddesk

A terminal-first workspace. Spaces and the agent queue sit to the left, the active terminal and repository toolbar in the center, and the session tree and handoff panel to the right.

The left rail is 210 px wide and the right rail is 260 px wide. The center keeps tabs at the top, the toolbar beneath them and the terminal below. The Changes panel can be shown on the terminal's right.

Install [Fielddesk Tools](https://github.com/oleg-koval/herdr-mods/tree/main/fielddesk-tools), [Two-up](https://github.com/oleg-koval/herdr-mods/tree/main/two-up) and [Better Changes](https://github.com/munza/herdr-mods/tree/main/better-changes). Copy [layouts/fielddesk.json](layouts/fielddesk.json) into Herdr's `layouts/` directory and switch to `fielddesk`.

Install the current Fielddesk Tools to get the footer's local 24-hour clock. On macOS it also shows CPU usage, memory pressure, and startup data-volume usage for the Mac running Herdr. Hover a reading for details.

The toolbar's desk icon toggles the right rail. The Jev dot reports the configured local dashboard state. Choose an agent from the queue to focus its pane. Verify that the session tree and handoff match the selected agent and that the worktree toolbar is available in Git projects.
