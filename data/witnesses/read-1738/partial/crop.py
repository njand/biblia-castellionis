import sys, subprocess
sys.path.insert(0, r"C:\Users\nathanjamesanderson\Documents\biblia-castellionis")
from pipeline import archive
leaf, x0, y0, x1, y1, scale, out = sys.argv[1:8]
img = archive.page_image("1738", int(leaf))
x0,y0,x1,y1 = map(int,(x0,y0,x1,y1))
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(img),"-vf",f"crop={x1-x0}:{y1-y0}:{x0}:{y0},scale=iw*{scale}:-1",out],check=True)
