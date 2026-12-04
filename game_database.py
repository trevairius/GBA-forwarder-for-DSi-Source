"""Local user-provided catalog and offline CRC lookup."""
import re,json,zlib,sys,os,hashlib
from pathlib import Path
BASE=Path(getattr(sys,'_MEIPASS',Path(__file__).parent))
LOCAL=Path(os.environ.get('LOCALAPPDATA',str(Path.home())))/'GBAForwarderGenerator-v171'/'gba-database.json'
def import_catalog(source):
    if source.stat().st_size>40*1024*1024: raise ValueError('Catalog too large')
    d=json.loads(source.read_text(encoding='utf-8'))
    rows=d['games']
    if not isinstance(rows,dict) or not rows or any(not re.fullmatch(r'[0-9A-F]{8}:\d+',k) or not isinstance(v,str) or len(v)>512 for k,v in rows.items()):
        raise ValueError('Invalid CRC:size catalog JSON')
    LOCAL.parent.mkdir(parents=True,exist_ok=True)
    tmp=LOCAL.with_suffix('.tmp'); tmp.write_text(json.dumps(d,ensure_ascii=False),encoding='utf-8'); tmp.replace(LOCAL)
    return len(rows)
def load():
    for p in (LOCAL,):
        try:
            d=json.loads(p.read_text(encoding='utf-8')); assert isinstance(d['games'],dict); return d['games']
        except (OSError,ValueError,KeyError,AssertionError): pass
    return {}
GAMES=load(); CACHE={}
def lookup(path):
    if not GAMES:return ''
    st=path.stat(); key=(str(path),st.st_size,st.st_mtime_ns)
    if key not in CACHE:
        c=0
        with path.open('rb') as f:
            for chunk in iter(lambda:f.read(1024*1024),b''): c=zlib.crc32(chunk,c)
        CACHE[key]=GAMES.get(f'{c:08X}:{st.st_size}','')
    return CACHE[key]
