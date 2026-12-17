"""Write the night-shift mission-patch picture (1024x1024 JPEG) to /output/entry.png."""
import os
import shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
if not os.path.isfile(src) or os.path.getsize(src) == 0:
    raise SystemExit(f"missing or empty source image: {src}")
for out_dir in ("/output", "output"):
    try:
        os.makedirs(out_dir, exist_ok=True)
        dst = os.path.join(out_dir, "entry.png")
        shutil.copyfile(src, dst)
        break
    except OSError:
        continue
else:
    raise SystemExit("could not write entry.png to /output or ./output")
print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
