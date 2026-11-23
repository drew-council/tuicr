#!/usr/bin/env python3
# Covers #983: the help screen shows a key bound under config.toml `[keys.<context>]` on the row of its action, and
# the rows of actions that keep their default keys read as before.
from e2e import Scenario, because, repos, scenario

CONFIG = """\
[keys.normal]
"<leader>x" = "toggle-file-list"
"<leader>e" = "none"
"""

HELP = "Esc to close"


@scenario
def main(s: Scenario) -> None:
    repo = repos.git_repo(s.dir / "repo")
    repos.write(s.dir / "config" / "tuicr" / "config.toml", CONFIG)
    tui = s.start("-r", "HEAD~2..HEAD", cwd=repo, keep=True)
    tui.wait_for("Files · 0/8")
    with because("precondition: the configured key does not run its action"):
        tui.keys(";x").wait_gone("Files · 0/8")
    tui.keys(";x").wait_for("Files · 0/8")
    tui.keys("?").wait_for(HELP)
    tui.keys("/").type("file list visibility").keys("Enter")  # centers the row
    with because("help does not show the configured key on the row of its action"):
        tui.wait_for(r";x\s+Toggle file list visibility")
    tui.check(r";s\s+Toggle commit selector visibility", "a row with default keys changed")
    tui.check(r"S-Enter\s+Expand/collapse all hidden context", "a row with default keys changed")
    tui.keys("Escape").wait_gone(HELP)
    tui.quit()
