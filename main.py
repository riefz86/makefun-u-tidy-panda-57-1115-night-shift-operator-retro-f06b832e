import os
import shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
try:
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
except OSError:
    os.makedirs("output", exist_ok=True)
    dst = "output/entry.png"
shutil.copyfile(src, dst)
print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
