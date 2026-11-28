"""A real 3D model with pictures on it: the "Damaged Helmet" — turn it with the mouse.

Run:   python examples/14_helmet.py [DamagedHelmet.glb]
Needs: the 3D add-on: pip install stagetui-3d — and the internet, the first time
Try:   drag to turn it · right-drag to move it · the mouse wheel zooms
       Space stops (or starts) the spin · w shows the wires · r starts over

The helmet is a free sample model from the people behind glTF (Khronos). It is
not part of stagetui: the first run downloads it (3.8 MB) and keeps it for next
time. Already have it? Give its path and nothing is downloaded.
"""

import sys
import tempfile
import urllib.request
from pathlib import Path

from stagetui import StageApp, StageBar, StagePane, StageSplit

URL = (
    "https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/"
    "Models/DamagedHelmet/glTF-Binary/DamagedHelmet.glb"
)
KEPT = Path(tempfile.gettempdir()) / "stagetui-DamagedHelmet.glb"


def helmet() -> str:
    """The helmet's file: downloaded once, then kept in the temp folder."""
    if KEPT.exists():
        return str(KEPT)
    part = KEPT.with_suffix(".part")
    print("Downloading the Damaged Helmet (3.8 MB, once)…")
    try:
        with urllib.request.urlopen(URL, timeout=30) as answer, open(part, "wb") as out:
            total = int(answer.headers.get("Content-Length") or 0)
            done = 0
            while chunk := answer.read(256 * 1024):
                out.write(chunk)
                done += len(chunk)
                if total:
                    print(f"\r  {done * 100 // total}%", end="", flush=True)
        print()
        if part.read_bytes()[:4] != b"glTF":
            raise OSError("what came back is not a .glb model")
        part.replace(KEPT)
    except OSError as error:
        part.unlink(missing_ok=True)
        sys.exit(
            "Could not download the helmet.\n"
            f"  Why: {error}\n"
            "  Fix: check your internet connection and run this again, or download it\n"
            f"       yourself from {URL}\n"
            "       and run: python examples/14_helmet.py DamagedHelmet.glb"
        )
    return str(KEPT)


NOTES = """# Damaged Helmet

Its scratches, dents and burns are
**pictures on the surface**
(textures), not extra triangles.

| Do | To |
|---|---|
| drag | turn it |
| right-drag | move it |
| wheel | zoom |
| Space | spin or stop |
| w | wires |
| r | start over |

Click the model first for the keys.

---

*Damaged Helmet* by theblueturtle_,
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)
— rebuilt by ctxwing,
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
— a Khronos glTF sample.
"""


class Helmet(StageApp):
    theme = "aurora-dark"

    def __init__(self, model: str) -> None:
        super().__init__()
        self.model = model

    def compose(self):
        return [
            StageSplit(
                [
                    StagePane("3d", id="model", path=self.model, on_loaded=self.loaded),
                    StagePane("markdown", text=NOTES),
                ],
                ratio=[3, 1],
                grow=1,
            ),
            StageBar(
                "Drag to turn · wheel zoom · Space spin · w wires · r reset · Ctrl+Space q quit"
            ),
        ]

    def loaded(self, info):
        # The name without ".glb": the whole message fits in a toast.
        self.notify(f"{Path(info['path']).stem}: {info['triangles']:,} triangles", icon="cube")


if __name__ == "__main__":
    Helmet(sys.argv[1] if len(sys.argv) > 1 else helmet()).run()
