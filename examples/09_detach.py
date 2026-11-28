"""An agent that keeps working while you're away — and panes that pop out.

Run:   stagetui start examples/09_detach.py
Try:   Ctrl+Space, then o   the focused pane opens in its own terminal window
       close that window    the pane snaps back, nothing lost
       Ctrl+Space, then d   you get your terminal back; the agent keeps working
       stagetui sessions    it is listed as "night-shift"
       stagetui attach      come back: everything it did meanwhile is there
       Ctrl+Space, then q   asks: detach, or quit the app for good
                            (plain q types into the shell when it has the focus)

`python examples/09_detach.py` works too, but then the app lives in that
terminal and can't be detached (panes still pop out).
"""

import asyncio
import time

from stagetui import StageApp, StageBar, StagePane, StageProgress, StageSplit

STEPS = [
    "Read the issue",
    "Search the code",
    "Write a failing test",
    "Fix the bug",
    "Run the tests",
    "Update the docs",
    "Open a pull request",
]


class NightShift(StageApp):
    theme = "aurora-dark"
    # No shortcut of our own for popping out: the shell has the focus, and a shell
    # gets every key but the prefix (Ctrl+Shift+D would reach it as Ctrl+D and end it).

    def compose(self):
        self.progress = StageProgress(0, label="Starting…")
        return [
            self.progress,
            StageSplit(
                [StagePane("log", id="steps"), StagePane("terminal", id="shell")],
                ratio=[3, 2],
                grow=1,
            ),
            StageBar("Ctrl+Space, then: o pop a pane out · d detach · q leave"),
        ]

    def write(self, text):
        """Add a line to the Log pane — if it is still open (every pane has a ×)."""
        if any(pane["id"] == "steps" for pane in self.panes()):
            self.query("#steps").content.append(f"{time.strftime('%H:%M:%S')}  {text}")

    def on_mount(self):
        self.background(self.work())

    async def work(self):
        done = 0
        while True:
            for step in STEPS:
                done += 1
                self.progress.update(STEPS.index(step) / len(STEPS), label=step)
                self.write(f"#{done}  {step}")
                await asyncio.sleep(1.5)
            self.write("OK  round finished, starting again")


if __name__ == "__main__":
    NightShift().run()
