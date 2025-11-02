
import os, zipfile, time
def pack(folder: str, name: str|None=None) -> str:
    name = name or f"out/site_{int(time.time())}.zip"
    os.makedirs(os.path.dirname(name), exist_ok=True)
    with zipfile.ZipFile(name,'w',zipfile.ZIP_DEFLATED) as z:
        for root,_,files in os.walk(folder):
            for f in files:
                fp = os.path.join(root,f)
                z.write(fp, arcname=os.path.relpath(fp, folder))
    return os.path.abspath(name)
