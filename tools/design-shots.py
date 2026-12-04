# Thumbnails for the design chooser: a phone-size screenshot of each design, saved as site/designs/<n>/thumb.webp.
# Run after tools/designs.py and node .github/ci/build.mjs, with _site served on port 8765.
import subprocess, tempfile, os
from PIL import Image
js = r"""
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const n of [1,2,3,4,5]){const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:1.5,colorScheme:'light'});
await p.goto('http://localhost:8765/designs/'+n+'/',{waitUntil:'networkidle'});await p.waitForTimeout(800);
await p.screenshot({path:'/tmp/design-'+n+'.png',clip:{x:0,y:0,width:390,height:455}});await p.close();}
await b.close()})()"""
tmp = tempfile.mkdtemp()
subprocess.run(["node", "-e", js.replace('/tmp/', tmp + '/')], check=True)
for n in (1, 2, 3, 4, 5):
    im = Image.open(os.path.join(tmp, f"design-{n}.png")).convert("RGB").resize((600, 700))
    im.save(f"site/designs/{n}/thumb.webp", "WEBP", quality=72)
print("thumbnails written")
