import game_database as db
import shutil
import json, sys, struct, re, hashlib, os, threading, queue
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageOps, ImageTk, ImageDraw, ImageFilter

MARK = b'sd:/roms/gba/GBA_FORWARDER_ROM_PLACEHOLDER.gba'
def crc(data):
    c=65535
    for v in data:
        c ^= v
        for _ in range(8): c=(c>>1) ^ (0xa001 if c&1 else 0)
    return c

def patch(template, rom, lines, code, artwork):
    d=bytearray(template)
    if d.count(MARK)!=1: raise ValueError('Invalid template marker')
    i=d.index(MARK)
    if d[i:i+512]!=MARK.ljust(512,b'\0'): raise ValueError('Invalid reserved space')
    if Path(rom).name!=rom or '/' in rom or '\\' in rom or not rom.lower().endswith('.gba'): raise ValueError('Invalid ROM filename')
    r=('sd:/roms/gba/'+rom).encode('ascii')
    if len(r)>=512: raise ValueError('ROM path too long')
    if not re.fullmatch('[A-Z0-9]{4}',code): raise ValueError('Use four uppercase letters or digits for game code')
    if any('\n' in s or '\r' in s or '\0' in s for s in lines): raise ValueError('Invalid banner text')
    title='\n'.join(lines).encode('utf-16le')
    if len(title)>254: raise ValueError('Banner text too long')
    b=struct.unpack_from('<I',d,0x68)[0]
    if b+0x840>len(d) or d[b:b+2]!=b'\x01\x00': raise ValueError('Unsupported banner')
    d[i:i+512]=r.ljust(512,b'\0')
    d[:12]=re.sub('[^A-Z0-9]','', ''.join(lines[:2]).upper()).encode()[:12].ljust(12,b'\0')
    d[12:16]=code.encode()
    d[0x230:0x234]=code.encode()[::-1]
    # Always write a custom or neutral banner icon.
    if artwork:
        with Image.open(artwork) as im: q=ImageOps.fit(im.convert('RGB'),(32,32),method=Image.Resampling.LANCZOS).quantize(colors=15)
    else: q=neutral_icon().quantize(colors=15)
    pal=(q.getpalette()+[0]*45)[:45]; pixels=q.load(); out=bytearray()
    for ty in range(0,32,8):
        for tx in range(0,32,8):
            for y in range(ty,ty+8):
                for x in range(tx,tx+8,2): out.append((pixels[x,y]+1)|((pixels[x+1,y]+1)<<4))
    d[b+0x20:b+0x220]=out
    colors=[0]+[(pal[j]>>3)|((pal[j+1]>>3)<<5)|((pal[j+2]>>3)<<10) for j in range(0,45,3)]
    d[b+0x220:b+0x240]=struct.pack('<16H',*colors)
    for lang in range(6): d[b+0x240+lang*256:b+0x340+lang*256]=title.ljust(256,b'\0')
    struct.pack_into('<H',d,b+2,crc(d[b+0x20:b+0x840]))
    struct.pack_into('<H',d,0x6c,crc(d[0x4000:0x8000]))
    struct.pack_into('<H',d,0x15e,crc(d[:0x15e]))
    return bytes(d)


# Known official GBA Pokemon releases, keyed by the first three ROM code bytes.
POKEMON = {'BPR':'FireRed', 'BPG':'LeafGreen', 'AXV':'Ruby', 'AXP':'Sapphire', 'BPE':'Emerald'}
MAKERS = {'01':'Nintendo', '08':'Capcom', '41':'Ubisoft', '69':'Electronic Arts', 'A4':'Konami', '8P':'Sega', '52':'Activision', '4F':'Eidos', '78':'THQ', 'B2':'Bandai'}

GAMES = {'AMK':('Mario Kart','Super Circuit','Nintendo'), 'A3A':('Super Mario Advance','','Nintendo'), 'AA2':('Super Mario Advance 2','Super Mario World','Nintendo'), 'A3M':('Super Mario Advance 3',"Yoshi's Island",'Nintendo'), 'AX4':('Super Mario Advance 4','Super Mario Bros. 3','Nintendo'), 'AMT':('Metroid','Fusion','Nintendo'), 'BMX':('Metroid','Zero Mission','Nintendo'), 'BZL':('The Legend of Zelda','The Minish Cap','Nintendo'), 'AZL':('The Legend of Zelda','A Link to the Past','Nintendo'), 'AGF':('Golden Sun','','Nintendo'), 'AG2':('Golden Sun','The Lost Age','Nintendo'), 'AWX':('Advance Wars','','Nintendo'), 'BWR':('Advance Wars 2','Black Hole Rising','Nintendo'), 'AFE':('Fire Emblem','','Nintendo'), 'BE8':('Fire Emblem','The Sacred Stones','Nintendo'), 'B8K':('Kirby','Amazing Mirror','Nintendo'), 'AK8':('Kirby','Nightmare in Dream Land','Nintendo'), 'BKA':('WarioWare','Twisted!','Nintendo'), 'AZW':('WarioWare, Inc.','Mega Microgames!','Nintendo'), 'AW4':('Wario Land 4','','Nintendo')}
MAKERS.update({'18':'Hudson Soft','13':'Electronic Arts','33':'Ocean','54':'Take-Two','5D':'Midway','6S':'TDK Mediactive','7D':'Vivendi','DA':'Tomy','AF':'Namco','B4':'Enix','C3':'Square','C0':'Taito','A7':'Takara'})
# Region-specific publisher overrides; maker codes alone are not always publishers.
RELEASES = {'A4NE': ('Harvest Moon','Friends of Mineral Town','Natsume')}
MAKERS.update({'99':'Victor Interactive Software','7F':'Kemco','9B':'Tecmo','5G':'Majesco','4Q':'Disney Interactive','6E':'Elite Systems','A6':'Kawada'})
def split_title(name):
    name=re.sub(r'\s*\([^)]*\)\s*$', '', name).strip()
    while re.search(r'\s*\([^)]*\)\s*$',name): name=re.sub(r'\s*\([^)]*\)\s*$', '',name).strip()
    parts=re.split(r'\s+-\s+|:\s+',name,maxsplit=1)
    return parts[0],parts[1] if len(parts)>1 else ''
def identify(path):
    with path.open('rb') as f: h=f.read(192)
    fallback=path.stem
    if len(h)<192 or h[0xb2]!=0x96 or ((-sum(h[0xa0:0xbd])-0x19)&255)!=h[0xbd]:
        return fallback,'','','G'+hashlib.sha256(path.name.encode()).hexdigest()[:3].upper(),'Header not recognized; using filename.'
    raw=h[0xa0:0xac].decode('ascii','replace').strip('\0 ')
    game=h[0xac:0xb0].decode('ascii','replace')
    maker=h[0xb0:0xb2].decode('ascii','replace')
    code=game if re.fullmatch('[A-Z0-9]{4}',game) else 'G'+hashlib.sha256(path.name.encode()).hexdigest()[:3].upper()
    official=db.lookup(path)
    if game in RELEASES:
        title,sub,pub=RELEASES[game]
    elif game[:3] in POKEMON and maker=='01':
        title,sub,pub='Pokemon',POKEMON[game[:3]]+' Version','Nintendo'
    elif game[:3] in GAMES and maker=='01':
        title,sub,pub=GAMES[game[:3]]
    else:
        # Filename is often more readable than the 12-byte internal title.
        title,sub,pub=fallback,'',MAKERS.get(maker,'')
        title,sub=split_title(official or fallback)
    return title,sub,pub,code,('Offline database: CRC + size match' if official else 'No checksum match: header / filename fallback')+f' | Maker: {maker}'

def detect_drives():
    if os.name!='nt': return []
    import ctypes
    k=ctypes.windll.kernel32
    mask=k.GetLogicalDrives(); found=[]
    for i in range(26):
        if not mask & (1<<i): continue
        drive=chr(65+i)+':\\'
        kind=k.GetDriveTypeW(drive)
        if kind not in (2,3): continue
        try:
            root=Path(drive)
            if (root/'roms'/'gba').is_dir():
                score=int((root/'_nds'/'GBARunner2_arm7dldi_dsi.nds').is_file())+int((root/'_nds'/'nds-bootstrap-hb-release.nds').is_file())
                found.append((score,drive))
        except OSError: pass
    return [d for _,d in sorted(found,key=lambda x:(-x[0],x[1]))]

def eject_removable(path):
    if os.name!='nt': raise OSError('SD ejection is available on Windows only.')
    import ctypes
    from ctypes import wintypes as w
    k=ctypes.WinDLL('kernel32',use_last_error=True)
    letter=Path(path).drive
    if not re.fullmatch(r'[A-Za-z]:',letter) or k.GetDriveTypeW(letter+'\\')!=2:
        raise OSError('Select a removable SD drive. For other drive types use Windows Safely Remove Hardware.')
    k.CreateFileW.argtypes=[w.LPCWSTR,w.DWORD,w.DWORD,ctypes.c_void_p,w.DWORD,w.DWORD,w.HANDLE]; k.CreateFileW.restype=w.HANDLE
    k.DeviceIoControl.argtypes=[w.HANDLE,w.DWORD,ctypes.c_void_p,w.DWORD,ctypes.c_void_p,w.DWORD,ctypes.POINTER(w.DWORD),ctypes.c_void_p]; k.DeviceIoControl.restype=w.BOOL
    k.CloseHandle.argtypes=[w.HANDLE]; k.FlushFileBuffers.argtypes=[w.HANDLE]
    handle=k.CreateFileW('\\\\.\\'+letter,0xC0000000,3,None,3,0,None)
    if handle==ctypes.c_void_p(-1).value: raise ctypes.WinError(ctypes.get_last_error())
    def control(code):
        returned=w.DWORD()
        if not k.DeviceIoControl(handle,code,None,0,None,0,ctypes.byref(returned),None): raise ctypes.WinError(ctypes.get_last_error())
    try:
        control(0x00090018) # FSCTL_LOCK_VOLUME: fails if files are open
        if not k.FlushFileBuffers(handle): raise ctypes.WinError(ctypes.get_last_error())
        control(0x00090020) # FSCTL_DISMOUNT_VOLUME
        control(0x002D4808) # IOCTL_STORAGE_EJECT_MEDIA
    finally: k.CloseHandle(handle)


def neutral_icon():
    base=Path(getattr(sys,'_MEIPASS',Path(__file__).parent))
    with Image.open(base/'Forwarder.ico') as im:
        return ImageOps.fit(im.convert('RGB'),(32,32),method=Image.Resampling.LANCZOS)



def vc_icon(source):
    # 3DS-inspired horizontal GBA cartridge silhouette, optimized for 32px.
    im=Image.new('RGB',(256,256),'#e5e8ee'); d=ImageDraw.Draw(im)
    d.rounded_rectangle((13,45,243,219),radius=15,fill='#20232a')
    d.rounded_rectangle((19,40,237,211),radius=12,fill='#50535a',outline='#272a30',width=5)
    d.rounded_rectangle((25,46,231,204),radius=8,fill='#42454c')
    d.line((38,48,218,48),fill='#777a80',width=4)
    d.rounded_rectangle((48,72,208,182),radius=8,fill='#22252b')
    with Image.open(source) as src:
        label=ImageOps.contain(src.convert('RGB'),(150,100),Image.Resampling.LANCZOS)
    im.paste(label,((256-label.width)//2,77+(100-label.height)//2))
    d.line((54,187,202,187),fill='#666970',width=3)
    d.rounded_rectangle((86,194,170,205),radius=3,fill='#30333a')
    return im

def is_vc_icon(path):
    try:
        with Image.open(path) as src:
            im=src.convert('RGB')
            signatures=[ [((0,0),(229,232,238)),((128,28),(53,57,71)),((128,210),(119,125,138)),((25,128),(53,57,71))], [((0,0),(229,232,238)),((128,48),(119,122,128)),((128,199),(48,51,58)),((35,128),(66,69,76))] ]
            return im.size==(256,256) and any(all(im.getpixel(xy)==rgb for xy,rgb in sig) for sig in signatures)
    except (OSError,ValueError,TypeError): return False


def installed_codes(root):
    folder=root/'title'/'00030004'
    return {p.name.upper() for p in folder.iterdir() if p.is_dir() and re.fullmatch('[0-9a-fA-F]{8}',p.name)} if folder.is_dir() else set()

def title_id(code): return code.encode('ascii')[::-1].hex().upper()

def existing_codes(root):
    result=set()
    for p in root.glob('*.nds'):
        try:
            with p.open('rb') as f: h=f.read(0x238)
            if len(h)>=0x238: result.add(h[0x230:0x234].hex().upper()); result.add(h[12:16][::-1].hex().upper())
        except OSError: pass
    return result

def icon_preview(data):
    b=struct.unpack_from('<I',data,0x68)[0]; pal=struct.unpack_from('<16H',data,b+0x220)
    im=Image.new('RGB',(32,32)); k=b+0x20
    for ty in range(0,32,8):
        for tx in range(0,32,8):
            for y in range(ty,ty+8):
                for x in range(tx,tx+8,2):
                    v=data[k]; k+=1
                    for dx,n in enumerate((v&15,v>>4)):
                        c=pal[n]; im.putpixel((x+dx,y),tuple(((c>>shift)&31)*255//31 for shift in (0,5,10)))
    return im

def main():
    try:
        from tkinterdnd2 import TkinterDnD, DND_FILES
        root=TkinterDnD.Tk(); dnd=True
    except Exception:
        root=tk.Tk(); dnd=False
    root.title('HiyaCFW GBA Forwarder • v1.7.4'); root.geometry('1100x780'); root.minsize(850,650)
    base=Path(getattr(sys,'_MEIPASS',Path(__file__).parent)); template=(base/'GBA-Template.nds').read_bytes()
    try: root.iconbitmap(str(base/'Forwarder.ico'))
    except tk.TclError: pass
    style=ttk.Style(root); style.theme_use('clam'); root.configure(bg='#171b24')
    style.configure('.',background='#171b24',foreground='#e6eaf2',fieldbackground='#262e3c',font=('Segoe UI',10)); style.configure('TButton',background='#344663',padding=7); style.map('TButton',background=[('active','#47618a')]); style.configure('Treeview',background='#222a38',fieldbackground='#222a38',foreground='#e6eaf2',rowheight=29); style.map('Treeview',background=[('selected','#365b91')]); style.configure('Treeview.Heading',background='#344663'); style.configure('TCombobox',fieldbackground='#262e3c'); style.map('TCombobox',fieldbackground=[('readonly','#262e3c')]); style.configure('TEntry',insertcolor='white')
    drive=tk.StringVar(); status=tk.StringVar(value='Insert SD card'); search=tk.StringVar(); fields=[tk.StringVar() for _ in range(4)]; art=tk.StringVar(); records={}; active=None; busy=False; results=queue.Queue(); token=0
    config_dir=Path(os.environ.get('LOCALAPPDATA',str(Path.home())))/'GBAForwarderGenerator-v171'
    config_dir.mkdir(parents=True,exist_ok=True)
    config_file=config_dir/'settings.json'
    try: prefs=json.loads(config_file.read_text(encoding='utf-8'))
    except Exception: prefs={}
    saved=prefs.get('games',{})
    library=prefs.setdefault('library',{})
    history=prefs.setdefault('art_history',{})
    collection=tk.StringVar(value='All collections')
    offline=tk.BooleanVar(value=True)
    theme=tk.StringVar(value=prefs.get('theme','Dark')); view=tk.StringVar(value=prefs.get('view','List')); sort=tk.StringVar(value='Name'); filt=tk.StringVar(value='All'); auto_refresh=tk.BooleanVar(value=prefs.get('refresh',True)); cancel=threading.Event()
    try: root.geometry(prefs.get('geometry','1100x780'))
    except tk.TclError: pass
    def persist():
        save(); prefs.update(offline=offline.get(),games=saved,theme=theme.get(),view=view.get(),refresh=auto_refresh.get(),geometry=root.geometry())
        try:
            tmp=config_file.with_suffix('.tmp'); tmp.write_text(json.dumps(prefs,ensure_ascii=False),encoding='utf-8'); tmp.replace(config_file)
        except OSError as e: status.set(str(e))
    def close():
        if busy: cancel.set(); status.set('Cancelling; close after current operation.'); return
        persist(); root.destroy()
    root.protocol('WM_DELETE_WINDOW',close)
    outer=ttk.Frame(root,padding=16); outer.pack(fill='both',expand=True)
    header=ttk.Frame(outer); header.pack(fill='x')
    heading=ttk.Frame(header); heading.pack(side='left',fill='x',expand=True)
    header_actions=ttk.Frame(header); header_actions.pack(side='right',anchor='n')
    ttk.Label(heading,text='GBA Forwarder Generator',font=('Segoe UI',22,'bold')).pack(anchor='w'); ttk.Label(heading,text='Standalone 1.7.4  •  HiyaCFW / SDNAND').pack(anchor='w')
    top=ttk.Frame(outer); top.pack(fill='x',pady=12); dc=ttk.Combobox(top,textvariable=drive); dc.pack(side='left',fill='x',expand=True)
    # Reserve footer space before allocating the expandable body.
    bottom=ttk.Frame(outer); bottom.pack(side='bottom',fill='x',pady=8)
    ttk.Label(outer,textvariable=status,wraplength=760).pack(side='bottom',anchor='w')
    progress=ttk.Progressbar(bottom,mode="determinate",length=100); progress.pack(side="right",padx=4)
    ttk.Button(bottom,text="Cancel",command=cancel.set).pack(side="right")
    body=ttk.Frame(outer); body.pack(fill='both',expand=True); left=ttk.Frame(body); left.pack(side='left',fill='both',expand=True,padx=(0,16)); right_shell=ttk.Frame(body); right_shell.pack(side='right',fill='y')
    canvas=tk.Canvas(right_shell,width=340,background='#171b24',highlightthickness=0); scrollbar=ttk.Scrollbar(right_shell,orient='vertical',command=canvas.yview); scrollbar.pack(side='right',fill='y'); canvas.pack(side='left',fill='y'); canvas.configure(yscrollcommand=scrollbar.set)
    right=ttk.Frame(canvas); right_window=canvas.create_window((0,0),window=right,anchor='nw'); right.bind('<Configure>',lambda e:canvas.configure(scrollregion=canvas.bbox('all'))); canvas.bind('<Configure>',lambda e:canvas.itemconfigure(right_window,width=e.width))
    ttk.Entry(left,textvariable=search).pack(fill='x'); ttk.Label(left,text='Search library • Ctrl/Shift to select multiple').pack(anchor='w')
    controls=ttk.Frame(left); controls.pack(fill='x')
    for var,values in [(view,('List','Grid')),(sort,('Name','Publisher','Status')),(filt,('All','Installed','Ready','Generated','Invalid header','Favorites'))]:
        ttk.Combobox(controls,textvariable=var,values=values,state='readonly',width=12).pack(side='left',padx=2)
    grid_canvas=tk.Canvas(left,highlightthickness=0); grid_scroll=ttk.Scrollbar(left,command=grid_canvas.yview); grid_canvas.configure(yscrollcommand=grid_scroll.set)
    grid_frame=ttk.Frame(grid_canvas); grid_window=grid_canvas.create_window((0,0),window=grid_frame,anchor='nw'); grid_frame.bind('<Configure>',lambda e:grid_canvas.configure(scrollregion=grid_canvas.bbox('all'))); grid_canvas.bind('<Configure>',lambda e:grid_canvas.itemconfigure(grid_window,width=e.width))
    tree=ttk.Treeview(left,columns=('state',),show='tree headings',selectmode='extended'); tree.heading('#0',text='Game'); tree.heading('state',text='Status'); tree.column('#0',width=320); tree.column('state',width=145); tree.pack(fill='both',expand=True,pady=6)
    for label,var in zip(('Title','Subtitle','Publisher','Game code'),fields):
        ttk.Label(right,text=label).pack(anchor='w'); ttk.Entry(right,textvariable=var).pack(fill='x',pady=(0,5))
    match_label=ttk.Label(right,wraplength=320); match_label.pack(anchor='w')
    ttk.Label(right,text='Local artwork • use authorized images').pack(anchor='w'); preview_slot=ttk.Frame(right,width=210,height=210); preview_slot.pack(pady=4); preview_slot.pack_propagate(False); preview=ttk.Label(preview_slot,anchor='center',justify='center',relief='groove',cursor='hand2'); preview.pack(fill='both',expand=True)
    banner=ttk.Frame(right,height=78); banner.pack(fill='x'); banner.pack_propagate(False); small=ttk.Label(banner); small.pack(side='left',padx=5); bannertext=ttk.Label(banner,wraplength=230); bannertext.pack(side='left'); ttk.Label(right,text='DSi banner preview • 32 × 32').pack(anchor='w')
    ttk.Label(right,text='PNG, JPG, JPEG, BMP • local files only').pack(anchor='w')
    buttons=ttk.Frame(right); buttons.pack(fill='x')
    def save():
        if active in records: records[active]['fields']=[v.get() for v in fields]; records[active]['art']=art.get(); saved[records[active]['key']]={'fields':records[active]['fields'][:],'art':art.get(),'original_art':records[active].get('original_art','')}
    def redraw():
        bannertext.configure(text='\n'.join(v.get() for v in fields[:3])); p=art.get()
        applied=is_vc_icon(p)
        vc_button.configure(text='VC-style icon applied' if applied else 'Create VC-style cartridge icon',state='disabled' if applied or not p else 'normal')
        try:
            with Image.open(p) as im: image=ImageOps.contain(im.convert('RGB'),(198,198),Image.Resampling.LANCZOS)
            preview.image=ImageTk.PhotoImage(image); preview.configure(image=preview.image,text='')
        except Exception:
            preview.image=None; preview.configure(image='',text='⊕\nDrag & drop artwork here\nor click to browse' if active else 'Select a game\nto add artwork')
        try:
            data=patch(template,active,[v.get() for v in fields[:3]],fields[3].get().upper(),p); small.image=ImageTk.PhotoImage(icon_preview(data).resize((64,64),Image.Resampling.NEAREST)); small.configure(image=small.image)
        except Exception:
            small.configure(image=''); small.image=None
    grid_checks={}
    def refresh(*args):
        selected=tree.selection(); tree.delete(*tree.get_children())
        try: ids=installed_codes(Path(drive.get())) if drive.get() else set()
        except OSError: ids=set()
        rows=[]
        for name,r in records.items():
            if search.get().lower() not in name.lower(): continue
            c=r['fields'][3]; state='Installed ID match' if re.fullmatch('[A-Z0-9]{4}',c) and title_id(c) in ids else ('Generated' if (Path(drive.get())/(Path(name).stem+'-Forwarder.nds')).exists() else 'Ready')
            if not r['valid']: state='Invalid header'
            if filt.get()=='Favorites':
                if not library.get(r['key'],{}).get('favorite'): continue
            elif filt.get()!='All' and not state.startswith(filt.get()): continue
            if collection.get()!='All collections' and collection.get() not in library.get(r['key'],{}).get('collections',[]): continue
            rows.append((name,r,state))
        rows.sort(key=lambda x: (x[1]['fields'][2] if sort.get()=='Publisher' else x[2] if sort.get()=='Status' else x[0]).casefold())
        for name,r,state in rows: tree.insert('', 'end',iid=name,text=name,values=(state,))
        tree.selection_set([x for x in selected if tree.exists(x)])
        grid_checks.clear()
        for w in grid_frame.winfo_children(): w.destroy()
        if view.get()=='Grid':
            tree.pack_forget(); grid_scroll.pack(side='right',fill='y'); grid_canvas.pack(fill='both',expand=True)
            for i,(name,r,state) in enumerate(rows):
                tile=ttk.Frame(grid_frame,padding=4); tile.grid(row=i//3,column=i%3,sticky='nsew'); grid_frame.columnconfigure(i%3,weight=1)
                def choose(n=name): tree.selection_set(n); tree.focus(n); select()
                slot=ttk.Frame(tile,width=120,height=120); slot.pack(); slot.pack_propagate(False)
                cover=ttk.Button(slot,text='⊕\nDrop artwork\nor browse',command=lambda n=name: browse_for(n)); cover.pack(fill='both',expand=True)
                if dnd:
                    cover.drop_target_register(DND_FILES); cover.dnd_bind('<<Drop>>',lambda e,n=name:drop_for(e,n))
                try:
                    with Image.open(r['art']) as im: pic=ImageOps.contain(im.convert('RGB'),(100,100),Image.Resampling.LANCZOS)
                    cover.image=ImageTk.PhotoImage(pic); cover.configure(image=cover.image,text='',command=choose)
                except Exception: pass
                ttk.Label(tile,text=name,wraplength=120).pack(); ttk.Label(tile,text=state,wraplength=120).pack()
                def toggle(n=name):
                    if n in tree.selection(): tree.selection_remove(n)
                    else: tree.selection_add(n)
                grid_checks[name]=tk.BooleanVar(value=name in tree.selection())
                ttk.Checkbutton(tile,text='Batch',variable=grid_checks[name],command=toggle).pack()
        else:
            grid_canvas.pack_forget(); grid_scroll.pack_forget(); tree.pack(fill='both',expand=True,pady=6)
    def legacy_download(p):
        return bool(p) and Path(p).parent == config_dir/'artwork'
    def scan():
        nonlocal active,token
        if busy:return
        save(); token+=1; active=None; records.clear(); art.set(''); redraw()
        if not drive.get(): refresh(); return
        for p in sorted((Path(drive.get())/'roms'/'gba').glob('*')):
            if p.is_file() and p.suffix.lower()=='.gba':
                try:
                    info=identify(p); key=hashlib.sha256(p.name.encode()+str(p.stat().st_size).encode()+info[3].encode()).hexdigest(); old=dict(saved.get(key,{})); old_art=old.get('art',''); old_original=old.get('original_art',''); old['art']='' if legacy_download(old_art) else old_art; old['original_art']='' if legacy_download(old_original) else old_original; records[p.name]={'fields':old.get('fields',list(info[:4])),'art':old.get('art','') if Path(old.get('art','')).is_file() else '', 'original_art':old.get('original_art',''), 'key':key,'suggested':list(info[:4]),'match':info[4],'valid':not info[4].startswith('Header not recognized')}
                except OSError: continue
        refresh(); status.set(f'{len(records)} games found. Installed indicators match title IDs, not ROM contents.')
    def detect():
        if busy:return
        matches=detect_drives(); dc['values']=matches
        if len(matches)==1: drive.set(matches[0]); scan()
        else: status.set('Select a matching drive or browse.' if matches else 'No SD card detected; browse manually.')
    def eject_sd():
        if busy:
            messagebox.showwarning('Eject SD','Wait until generation finishes.'); return
        if not drive.get(): return
        selected=drive.get()
        if not messagebox.askyesno('Eject SD',f'Eject {selected}? Close any other programs using the card first.'): return
        persist()
        try: eject_removable(selected)
        except OSError as e:
            messagebox.showwarning('Eject not confirmed',f'{e}\nUse Windows Safely Remove Hardware before unplugging.'); return
        drive.set(''); scan(); dc['values']=detect_drives(); status.set('SD media ejected. Check Windows before removing the reader.')
    def browse_drive():
        if busy:return
        p=filedialog.askdirectory();
        if p: drive.set(p); scan()
    def restore_art():
        nonlocal token
        if not active or busy:return
        original=records[active].get('original_art','')
        if original and Path(original).is_file():
            remember_art(art.get()); token+=1; art.set(original); save(); redraw(); persist(); refresh(); status.set('Original artwork restored.')
        else:
            status.set('No original artwork available. Browse to add an image.')
    def select(event=None):
        nonlocal active,token
        if busy:return
        sel=tree.selection(); name=tree.focus() if tree.focus() in sel else (sel[0] if sel else None)
        for n,var in grid_checks.items(): var.set(n in sel)
        if not name:
            if active is not None:
                save(); token+=1; active=None; art.set('')
                for v in fields: v.set('')
                match_label.configure(text=''); redraw(); persist()
            return
        if name==active:return
        save(); token+=1; active=name; r=records[name]
        for v,x in zip(fields,r['fields']):v.set(x)
        match_label.configure(text=r['match']); art.set(r['art']); redraw()
    def set_art(p):
        nonlocal token
        if not active or busy:return
        try:
            with Image.open(p) as im: im.verify()
            remember_art(art.get()); token+=1; records[active]['original_art']=p; art.set(p); save(); redraw(); persist(); refresh(); status.set('Custom artwork selected.')
        except Exception as e: messagebox.showerror('Artwork',str(e))
    def reset_metadata():
        if not active or busy:return
        for v,x in zip(fields,records[active]['suggested']):v.set(x)
        persist(); redraw(); refresh(); status.set('Suggested metadata restored.')
    def make_vc():
        if not active or busy or not art.get():return
        if is_vc_icon(art.get()): return
        try:
            im=vc_icon(art.get()); folder=config_dir/'custom'; folder.mkdir(exist_ok=True)
            dest=folder/(hashlib.sha256(im.tobytes()).hexdigest()+'.png'); im.save(dest); original=records[active].get('original_art') or art.get(); set_art(str(dest)); records[active]['original_art']=original; persist()
        except Exception as e:messagebox.showerror('VC icon',str(e))
    def browse_art():
        if not active or busy:return
        p=filedialog.askopenfilename(filetypes=[('Images','*.png *.jpg *.jpeg *.bmp')]);
        if p:set_art(p)
    def remove_art():
        if not active or busy:return
        remember_art(art.get()); records[active]['original_art']=''; art.set(''); persist(); redraw(); refresh(); status.set('Artwork removed; neutral banner icon will be used.')
    def browse_for(name):
        if busy:return
        tree.selection_set(name); tree.focus(name); select(); browse_art()
    def drop_for(event,name=None):
        if busy:return
        paths=root.tk.splitlist(event.data)
        if not paths:return
        if name is not None:
            tree.selection_set(name); tree.focus(name); select()
        set_art(paths[0])
    def generate(batch=False):
        nonlocal busy,token
        if busy:return
        save(); names=list(tree.selection()) if batch else ([active] if active else [])
        if not names:return
        if any(not records[n]['valid'] for n in names) and not messagebox.askyesno('ROM validation','Some ROM headers are invalid. Generate anyway?'): return
        folder=Path(drive.get()); jobs=[(n,records[n]['fields'][:],records[n]['art']) for n in names]; busy=True; token+=1; cancel.clear(); progress.configure(maximum=len(jobs),value=0)
        def worker():
            logs=[]; used=installed_codes(folder)|existing_codes(folder)
            for n,values,p in jobs:
                if cancel.is_set(): break
                try:
                    c=values[3].strip().upper(); out=folder/(Path(n).stem+'-Forwarder.nds')
                    if not re.fullmatch('[A-Z0-9]{4}',c):raise ValueError('Invalid game code')
                    if title_id(c) in used:raise ValueError('Duplicate title ID; choose a different code')
                    if out.exists():raise ValueError('Output already exists')
                    if not (folder/'roms'/'gba'/n).is_file():raise ValueError('ROM missing')
                    if cancel.is_set(): break
                    data=patch(template,n,values[:3],c,p)
                    with out.open('xb') as f:f.write(data)
                    used.add(title_id(c)); logs.append('Created: '+n)
                except Exception as e:logs.append('Skipped: '+n+' — '+str(e))
                results.put(('progress',len(logs),len(jobs),None))
            results.put(('done',logs,None,None))
        threading.Thread(target=worker,daemon=True).start(); status.set('Generating…')
    def poll():
        nonlocal busy
        while True:
            try: kind,a,b,c=results.get_nowait()
            except queue.Empty:break
            if kind=='database':
                if c: status.set(c)
                else: db.GAMES=db.load(); db.CACHE.clear(); status.set(f'Database updated: {a:,} entries. Refresh library to identify new games.')
            elif kind=='progress':progress.configure(value=a); status.set(f'Processed {a}/{b} games')
            elif kind=='done':
                busy=False; persist(); refresh(); status.set('Batch finished or cancelled. Test generated files in TWiLight before NTM installation.'); messagebox.showinfo('Generation results','\n'.join(a))
        root.after(100,poll)
    themed_windows=[]
    def themed_window():
        win=tk.Toplevel(root); win.configure(bg=root.cget('bg')); themed_windows.append(win); return win
    def apply_theme():
        dark=theme.get()=='Dark'
        if theme.get()=='System':
            try:
                import winreg
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER,r'Software\Microsoft\Windows\CurrentVersion\Themes\Personalize') as k: dark=not winreg.QueryValueEx(k,'AppsUseLightTheme')[0]
            except Exception: dark=False
        bg,fg,field,button=('#171b24','#e6eaf2','#262e3c','#344663') if dark else ('#f4f5f7','#20252d','#ffffff','#dce3ed')
        root.configure(bg=bg); canvas.configure(bg=bg); grid_canvas.configure(bg=bg)
        themed_windows[:]=[w for w in themed_windows if w.winfo_exists()]
        for w in themed_windows: w.configure(bg=bg)
        style.configure('Stat.TFrame',background=field); style.configure('Stat.TLabel',background=field,foreground=fg); style.configure('StatValue.TLabel',background=field,foreground=fg,font=('Segoe UI',24,'bold'))
        for m in (tools_menu,): m.configure(bg=bg,fg=fg,activebackground=button,activeforeground=fg)
        edge='#7185a5' if dark else '#8796aa'
        for name in ('Toolbar.TButton','Toolbar.TMenubutton'):
            style.configure(name,background=button,foreground=fg,bordercolor=edge,lightcolor=edge,darkcolor=edge,borderwidth=1,relief='solid',padding=(12,9),font=('Segoe UI',10,'bold'))
            style.map(name,background=[('active','#47618a' if dark else '#c7d5e8')],foreground=[('!disabled',fg)])
        style.configure('.',background=bg,foreground=fg,fieldbackground=field); style.configure('TButton',background=button,foreground=fg); style.map('TButton',foreground=[('disabled','#888888'),('!disabled',fg)],background=[('active',button)]); style.configure('Treeview',background=field,fieldbackground=field,foreground=fg); style.map('Treeview',foreground=[('selected','#ffffff')]); style.configure('Treeview.Heading',background=button,foreground=fg); style.configure('TCombobox',fieldbackground=field,foreground=fg); style.map('TCombobox',fieldbackground=[('readonly',field)],foreground=[('readonly',fg)]); style.configure('TEntry',insertcolor=fg)
    def settings():
        win=themed_window(); win.title('Settings'); win.transient(root)
        for label,var,vals in [('Theme',theme,('Light','Dark','System')),('Library view',view,('List','Grid'))]:
            ttk.Label(win,text=label).pack(anchor='w',padx=12); ttk.Combobox(win,textvariable=var,values=vals,state='readonly').pack(fill='x',padx=12,pady=4)
        ttk.Checkbutton(win,text='Automatically refresh SD card',variable=auto_refresh).pack(anchor='w',padx=12)
        ttk.Label(win,text='Offline application: no artwork or catalog downloads').pack(anchor='w',padx=12)
        ttk.Label(win,text=f'Offline database: {len(db.GAMES):,} ROM entries').pack()
        def update_db():
            p=filedialog.askopenfilename(parent=win,filetypes=[('Catalog JSON','*.json')])
            if not p:return
            try:
                count=db.import_catalog(Path(p)); db.GAMES=db.load(); db.CACHE.clear()
                scan(); status.set(f'Imported {count:,} catalog entries.')
                messagebox.showinfo('Database',f'Imported {count:,} entries.',parent=win)
            except Exception as e: messagebox.showerror('Database',str(e),parent=win)
        ttk.Button(win,text='Import authorized local catalog',command=update_db).pack()
        ttk.Button(win,text='Save and close',command=lambda:(apply_theme(),refresh(),persist(),win.destroy())).pack(pady=12)
    def remember_art(path):
        if active not in records or not path or not Path(path).is_file(): return
        try:
            raw=Path(path).read_bytes(); folder=config_dir/'history'; folder.mkdir(exist_ok=True)
            dest=folder/(hashlib.sha256(raw).hexdigest()+Path(path).suffix.lower()); dest.write_bytes(raw)
            entries=history.setdefault(records[active]['key'],[])
            if str(dest) not in entries: entries.append(str(dest))
        except OSError: pass
    def dashboard():
        save(); win=themed_window(); win.title('Library dashboard'); win.geometry('620x440'); win.minsize(490,390); win.transient(root)
        folder=Path(drive.get()) if drive.get() else None
        ids=installed_codes(folder) if folder else set()
        installed=sum(bool(re.fullmatch('[A-Z0-9]{4}',r['fields'][3])) and title_id(r['fields'][3]) in ids for r in records.values())
        generated=sum((folder/(Path(n).stem+'-Forwarder.nds')).exists() for n in records) if folder else 0
        stats=[('ROMs',len(records)),('Installed ID matches',installed),('Generated files',generated),('Favorites',sum(bool(library.get(r['key'],{}).get('favorite')) for r in records.values())),('Offline database entries',len(db.GAMES))]
        if folder:
            try:
                disk=shutil.disk_usage(folder); stats.append(('Free storage',f'{disk.free/2**30:.2f} / {disk.total/2**30:.2f} GiB'))
            except OSError: pass
        panel=ttk.Frame(win,padding=20); panel.pack(fill='both',expand=True)
        ttk.Label(panel,text='Library overview',font=('Segoe UI',20,'bold')).pack(anchor='w')
        ttk.Label(panel,text='Current SD card • library snapshot').pack(anchor='w',pady=(0,14))
        tiles=ttk.Frame(panel); tiles.pack(fill='both',expand=True)
        for col in range(2): tiles.columnconfigure(col,weight=1,uniform='stats')
        for i,(label,value) in enumerate(stats):
            tile=ttk.Frame(tiles,style='Stat.TFrame',padding=12); tile.grid(row=i//2,column=i%2,sticky='nsew',padx=4,pady=4)
            tiles.rowconfigure(i//2,weight=1)
            ttk.Label(tile,text=label,style='Stat.TLabel').pack(anchor='w')
            ttk.Label(tile,text=f'{value:,}' if isinstance(value,int) else value,style='StatValue.TLabel' if isinstance(value,int) else 'Stat.TLabel').pack(anchor='w',pady=(5,0))
    def organize():
        if not active or busy:return
        item=library.setdefault(records[active]['key'],{}); win=themed_window(); win.title('Favorites and collections'); win.transient(root)
        fav=tk.BooleanVar(value=item.get('favorite',False)); groups=tk.StringVar(value=', '.join(item.get('collections',[])))
        ttk.Checkbutton(win,text='Favorite game',variable=fav).pack(padx=15,pady=10)
        ttk.Label(win,text='Collections (comma separated)').pack(); ttk.Entry(win,textvariable=groups,width=45).pack(padx=15)
        def commit():
            item.update(favorite=fav.get(),collections=list(dict.fromkeys(x.strip() for x in groups.get().split(',') if x.strip() and x.strip()!='All collections'))); persist(); update_collections(); refresh(); win.destroy()
        ttk.Button(win,text='Save',command=commit).pack(pady=10)
    def update_collections():
        names=sorted({g for item in library.values() for g in item.get('collections',[])})
        collection_box.configure(values=['All collections']+names)
        if collection.get() not in ['All collections']+names: collection.set('All collections')
    def artwork_history():
        if not active or busy:return
        remember_art(art.get()); persist(); win=themed_window(); win.title('Artwork history'); win.geometry('460x480'); win.transient(root); win.grab_set()
        entries=[p for p in reversed(history.get(records[active]['key'],[])) if Path(p).is_file()]
        if not entries: ttk.Label(win,text='No saved artwork yet.').pack(pady=20); return
        index=tk.IntVar(); label=ttk.Label(win); label.pack(pady=10); count=ttk.Label(win); count.pack()
        def show():
            with Image.open(entries[index.get()]) as im: label.image=ImageTk.PhotoImage(ImageOps.contain(im.convert('RGB'),(300,300)))
            label.configure(image=label.image); count.configure(text=f'{index.get()+1} / {len(entries)}')
        def move(delta): index.set((index.get()+delta)%len(entries)); show()
        ttk.Button(win,text='Previous',command=lambda:move(-1)).pack(); ttk.Button(win,text='Next',command=lambda:move(1)).pack(); ttk.Button(win,text='Restore this artwork',command=lambda:(set_art(entries[index.get()]),win.destroy())).pack(); show()
    def home_preview():
        save(); win=tk.Toplevel(root); win.title('Forwarder Preview'); win.configure(bg='#e4e7eb'); win.resizable(False,False); win.transient(root)
        factor=min(2.0,max(1.0,(win.winfo_screenheight()-230)/396)); W=round(256*factor); H=round(192*factor)
        top_screen=tk.Canvas(win,width=W,height=H,bg='#172638',highlightthickness=0); top_screen.pack(padx=12,pady=(12,5))
        screen=tk.Canvas(win,width=W,height=H,bg='#172638',highlightthickness=0); screen.pack(padx=12,pady=(5,8))
        names=list(records); idx=names.index(active) if active in names else 0; images=[]; cache={}; photo=None
        colors={'Pink':'#d67cba','Blue':'#69bacc','Green':'#79b96d','Red':'#d87676','Gold':'#d9ac56','Gray':'#939ba7'}
        accent=tk.StringVar(value=prefs.get('dsi_accent','Pink')); photo_path=prefs.get('dsi_photo','')
        if accent.get() not in colors: accent.set('Pink')
        def rect(c,x,y,x2,y2,**kw): return c.create_rectangle(x*factor,y*factor,x2*factor,y2*factor,**kw)
        def text(c,x,y,s,size=10,**kw): return c.create_text(x*factor,y*factor,text=s,font=('Segoe UI',max(7,round(size*factor*.75))),**kw)
        def render_top():
            nonlocal photo
            top_screen.delete('all')
            rect(top_screen,12,12,244,36,fill='#24394d',outline='')
            text(top_screen,22,24,'01  /  PHOTO PREVIEW',11,anchor='w',fill='#ffffff')
            rect(top_screen,12,44,244,180,fill='#203448',outline='')
            photo=None
            if photo_path:
                try:
                    with Image.open(photo_path) as im: photo=ImageTk.PhotoImage(ImageOps.contain(im.convert('RGB'),(round(228*factor),round(132*factor))))
                    top_screen.create_image(128*factor,112*factor,image=photo)
                except (OSError,ValueError): pass
            if photo is None:
                text(top_screen,128,100,'Optional preview photo',12,fill='#ffffff')
                text(top_screen,128,120,'Choose a local image below',10,fill='#b8cadb')
        def render():
            screen.delete('all'); images.clear(); col=colors[accent.get()]
            rect(screen,12,12,244,36,fill='#24394d',outline='')
            text(screen,22,24,'02  /  FORWARDER LIBRARY',11,anchor='w',fill='#ffffff')
            rect(screen,12,44,244,104,fill='#203448',outline='')
            rect(screen,12,44,16,104,fill=col,outline='')
            if names:
                r=records[names[idx]]
                for i,line in enumerate(r['fields'][:3]):
                    import tkinter.font as tkfont
                    size=max(7,round((11 if i<2 else 9)*factor*.75)); font=tkfont.Font(root=screen,font=('Segoe UI',size))
                    while line and font.measure(line)>214*factor: line=line[:-1]
                    text(screen,24,57+i*17,line,11 if i<2 else 9,anchor='w',fill='#ffffff' if i<2 else '#b8cadb')
            else: text(screen,128,74,'No games found',11,fill='#ffffff')
            for j in range(-2,3):
                k=idx+j; x=128+j*46
                if not 0<=k<len(names): continue
                tag=f'game{k}'
                rect(screen,x-21,116,x+21,160,fill='#30465b',outline=col if j==0 else '#41566a',width=2 if j==0 else 1,tags=tag)
                if k not in cache:
                    r=records[names[k]]
                    try: im=icon_preview(patch(template,names[k],r['fields'][:3],r['fields'][3].upper(),r['art']))
                    except Exception: im=icon_preview(template)
                    cache[k]=ImageTk.PhotoImage(im.resize((round(32*factor),round(32*factor)),Image.Resampling.NEAREST))
                screen.create_image(x*factor,138*factor,image=cache[k],tags=tag)
                screen.tag_bind(tag,'<Button-1>',lambda e,k=k:choose(k))
            text(screen,128,176,'Selected forwarder' if names else 'Library empty',10,fill='#b8cadb')
            count.configure(text=f'{idx+1 if names else 0} / {len(names)}')
        def choose(k):
            nonlocal idx
            if names: idx=max(0,min(k,len(names)-1)); render()
        def move(d): choose(idx+d)
        def set_photo():
            nonlocal photo_path
            p=filedialog.askopenfilename(parent=win,filetypes=[('Images','*.png *.jpg *.jpeg *.bmp'),('All files','*.*')])
            if p: photo_path=p; prefs['dsi_photo']=p; persist(); render_top()
        def reset_photo():
            nonlocal photo_path
            photo_path=''; prefs['dsi_photo']=''; persist(); render_top()
        def set_color(*args): prefs['dsi_accent']=accent.get(); persist(); render()
        nav=tk.Frame(win,bg='#e4e7eb'); nav.pack(pady=3)
        tk.Button(nav,text='Previous',command=lambda:move(-1)).pack(side='left'); count=tk.Label(nav,bg='#e4e7eb',fg='#525950',width=12); count.pack(side='left'); tk.Button(nav,text='Next',command=lambda:move(1)).pack(side='left')
        controls=tk.Frame(win,bg='#e4e7eb'); controls.pack(pady=(3,8)); tk.OptionMenu(controls,accent,*colors).pack(side='left'); tk.Button(controls,text='Choose photo',command=set_photo).pack(side='left',padx=4); tk.Button(controls,text='Reset photo',command=reset_photo).pack(side='left')
        accent.trace_add('write',set_color); win.bind('<Left>',lambda e:move(-1)); win.bind('<Right>',lambda e:move(1)); win.bind('<MouseWheel>',lambda e:move(-1 if e.delta>0 else 1)); render_top(); render()
    def metadata():
        if not active:return
        r=records[active]; p=Path(drive.get())/'roms'/'gba'/active; official=db.lookup(p)
        win=themed_window(); win.title('Game metadata'); win.transient(root); ttk.Label(win,padding=18,wraplength=480,text=f"Catalog name: {official or 'No checksum match'}\nROM: {active}\nSize: {p.stat().st_size:,} bytes\nPublisher suggestion: {r['suggested'][2] or 'Unknown'}\n{r['match']}\n\nDescriptions, genres and dates are not supplied by the checksum catalog.").pack(fill='both',expand=True); ttk.Button(win,text='Close',command=win.destroy).pack(pady=10)
    def wizard():
        win=themed_window(); win.title('First-time setup'); win.transient(root); win.geometry('490x300')
        ttk.Label(win,text='Welcome to GBA Forwarder Generator',font=('Segoe UI',15,'bold')).pack(pady=15)
        ttk.Label(win,text='Insert your HiyaCFW SD card. ROMs must be in /roms/gba/. GBARunner2 and nds-bootstrap must already be installed. Generate forwarders, test in TWiLight, then install to SDNAND with NTM.',wraplength=440).pack(padx=15)
        ttk.Button(win,text='Detect SD card',command=detect).pack(pady=5); ttk.Button(win,text='Browse SD card',command=browse_drive).pack()
        def finish(): prefs['wizard_done']=True; persist(); win.destroy()
        ttk.Button(win,text='Finish setup',command=finish).pack(pady=5)
    collection_box=ttk.Combobox(left,textvariable=collection,state='readonly'); collection_box.pack(fill='x',before=tree); update_collections(); collection.trace_add('write',refresh)
    ttk.Button(header_actions,text='Forwarder Preview',command=home_preview,style='Toolbar.TButton').pack(side='left',padx=(0,8))
    tools_button=ttk.Menubutton(header_actions,text='Library & Tools',style='Toolbar.TMenubutton'); tools_button.pack(side='left',padx=(0,8))
    tools_menu=tk.Menu(tools_button,tearoff=False); tools_button.configure(menu=tools_menu)
    ttk.Button(header_actions,text='Settings',command=settings,style='Toolbar.TButton').pack(side='left')
    for label,cmd in [('Dashboard',dashboard),('Favorites / collections',organize),('Artwork history',artwork_history),('Game metadata',metadata),('Setup wizard',wizard)]: tools_menu.add_command(label=label,command=cmd)
    if not prefs.get('wizard_done'): root.after(600,wizard)
    last_signature=None
    def watch():
        nonlocal last_signature
        if auto_refresh.get() and not busy:
            try:
                matches=detect_drives(); dc['values']=matches
                if not drive.get() and len(matches)==1: drive.set(matches[0]); scan()
                folder=Path(drive.get())/'roms'/'gba' if drive.get() else None
                signature=(drive.get(),tuple(sorted(p.name for p in folder.glob('*') if p.suffix.lower()=='.gba'))) if folder and folder.is_dir() else None
                if signature!=last_signature:
                    last_signature=signature
                    if signature is None and records: scan()
                    elif signature and set(signature[1])!=set(records): scan()
            except OSError: pass
        root.after(3500,watch)
    for var in (view,sort,filt): var.trace_add('write',refresh)
    apply_theme(); root.after(3500,watch)
    for label,cmd in [('Detect SD',detect),('Browse',browse_drive),('Refresh',scan),('Eject SD',eject_sd)]:ttk.Button(top,text=label,command=cmd).pack(side='left',padx=3)
    ttk.Button(buttons,text='Browse artwork',command=browse_art).pack(side='left',fill='x',expand=True,padx=(0,3))
    ttk.Button(buttons,text='Remove artwork',command=remove_art).pack(side='left',fill='x',expand=True)
    ttk.Button(right,text='Reset title / publisher to suggestions',command=reset_metadata).pack(fill='x')
    vc_button=ttk.Button(right,text='Create VC-style cartridge icon',command=make_vc,state='disabled'); vc_button.pack(fill='x')
    ttk.Button(right,text='Restore original artwork',command=restore_art).pack(fill='x')
    # Bind only the right panel and grid descendants; leave other windows alone.
    def wheel_handler(target):
        def scroll(event):
            delta=getattr(event,'delta',0)
            steps=(-max(1,abs(delta)//120) if delta>0 else max(1,abs(delta)//120)) if delta else (-1 if event.num==4 else 1)
            target.yview_scroll(steps,'units')
            return 'break'
        return scroll
    def bind_panel(widget, target):
        for sequence in ('<MouseWheel>','<Button-4>','<Button-5>'):
            widget.bind(sequence,wheel_handler(target),add='+')
        for child in widget.winfo_children(): bind_panel(child,target)
    bind_panel(right_shell,canvas)
    bind_panel(grid_canvas,grid_canvas)
    for label,cmd in [('Select all',lambda:tree.selection_set(tree.get_children())),('Generate current',lambda:generate(False)),('Generate selected',lambda:generate(True))]:ttk.Button(bottom,text=label,command=cmd).pack(side='left',padx=4)
    preview.bind('<Button-1>',lambda e:browse_art())
    if dnd:
        for widget in (preview,right):widget.drop_target_register(DND_FILES); widget.dnd_bind('<<Drop>>',drop_for)
    else:status.set('Drag and drop unavailable; install tkinterdnd2 for source mode.')
    def clear_selection(event=None):
        if busy:return
        tree.selection_remove(*tree.selection()); tree.focus(''); select()
    def click_away(event):
        w=event.widget
        if w.winfo_toplevel()!=root:return
        if w==tree:
            if tree.identify_region(event.x,event.y)=='nothing' and not tree.identify_row(event.y):
                clear_selection(); return 'break'
            return
        # Only noninteractive background surfaces; never game tiles or controls.
        if w in (root,outer,body,left,grid_canvas,grid_frame,right_shell,right,canvas,bottom,top,heading):
            clear_selection()
    tree.bind('<Button-1>',click_away,add='+')
    root.bind('<Button-1>',lambda e:click_away(e) if e.widget!=tree else None,add='+')
    root.bind('<Escape>',clear_selection,add='+')
    dc.bind('<<ComboboxSelected>>',lambda e:scan()); tree.bind('<<TreeviewSelect>>',select); search.trace_add('write',refresh)
    for v in fields:v.trace_add('write',lambda *a:redraw())
    root.after(100,detect); root.after(100,poll); root.mainloop()
if __name__=='__main__':main()
