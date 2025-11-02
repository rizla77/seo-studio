
import bleach
ALLOWED_TAGS = bleach.sanitizer.ALLOWED_TAGS.union({'h1','h2','h3','table','thead','tbody','tr','th','td','ul','ol','li'})
ALLOWED_ATTRS = {'*':['class','id','style'],'a':['href','title','rel','target']}
def sanitize(html: str) -> str:
    return bleach.clean(html, tags=ALLOWED_TAGS, attributes=ALLOWED_ATTRS, strip=False)
