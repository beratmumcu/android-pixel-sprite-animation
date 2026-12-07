"""Compile frequently repeated sprite animations, verifying every source pixel."""
from pathlib import Path
from PIL import Image, ImageSequence

DRAFTS = Path(__file__).resolve().parent
SOURCES = DRAFTS.parent / "sprites"
RES = DRAFTS.parent / "src/main/res"



def compile_loop(path):
    items = []
    with Image.open(path) as animation:
        for index, frame in enumerate(ImageSequence.Iterator(animation)):
            source = frame.convert("RGBA")
            small = source.resize((32, 32), Image.Resampling.NEAREST)
            if small.resize(source.size, Image.Resampling.NEAREST).tobytes() != source.tobytes():
                raise ValueError(f"{path.name}, frame {index} needs a finer grid")
            name = f"{path.stem}_frame_{index}"
            small.save(RES / "drawable-nodpi" / f"{name}.png")
            items.append(f'    <item android:duration="{frame.info["duration"]}">\n'
                         f'        <bitmap android:src="@drawable/{name}" android:filter="false" />\n'
                         '    </item>')
    xml = ('<?xml version="1.0" encoding="utf-8"?>\n'
           '<animation-list xmlns:android="http://schemas.android.com/apk/res/android" android:oneshot="false">\n'
           + '\n'.join(items) + '\n</animation-list>\n')
    (RES / "drawable" / f"{path.stem}.xml").write_text(xml, encoding="utf-8")


if __name__ == "__main__":
    for path in sorted(SOURCES.glob("*.gif")):
        compile_loop(path)
