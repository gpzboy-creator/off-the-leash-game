"""Everything about adding a character. tools/characters.json is the list; this reads it.

  status                      who has which move, and what is missing
  new ID dog|person NAME IMAGE "short English description"   add one (not in the game yet)
  make ID [--go]              the missing drawings; without --go only says what they cost
  views ID e=1 ne=2 ...       which of the 8 turned pictures is which view (look at the sheet first)
  sheet ID                    one picture with all its frames, to look at
  add-move dog|person ID "prompt"    a new move for everybody of that kind who is in the game
  on ID / off ID              in the game or out of it; nothing is ever deleted
  pack                        write moves.blood, cast.blood, the page's list and docs/CHARACTERS.md

The PixelLab key is read from ~/.secrets/pixellab_key or $PIXELLAB_KEY and never written."""
import base64, io, json, os, re, subprocess, sys, time, urllib.error, urllib.request
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/'; P=D+'pixellab/'; F=D+'characters.json'
J=json.load(open(F,encoding='utf-8')); C={c['id']:c for c in J['characters']}
RUN_COST=MOVE_COST=2; TURN_COST=1; FOOT={'dog':60,'person':70}
def save():
    row=lambda x:'  '+json.dumps(x,ensure_ascii=False)
    t='{\n "dog_moves": [\n'+',\n'.join(map(row,J['dog_moves']))+'\n ],\n "dog_run": '+json.dumps(J['dog_run'],ensure_ascii=False)+',\n "person_moves": [\n'+',\n'.join(map(row,J['person_moves']))+'\n ],\n "characters": [\n'+',\n'.join(map(row,J['characters']))+'\n ]\n}\n'
    open(F,'w',encoding='utf-8').write(t)
folder=lambda c:P+('moves/' if c['kind']=='dog' else 'cast/')
def wanted(c):
    """[name, view, prompt, number of the first frame] of every drawing that this character needs."""
    if 'everything' in c.get('by_code',[]): return []
    if c['kind']=='person': return [(m['id'],m['view'],m['prompt'],0 if m['id'].startswith('walk') else 1) for m in J['person_moves']]
    out=[] if 'run' in c['by_code'] else [(f'run_{v}',v,J['dog_run']['prompt'],0) for v in J['dog_run']['views']]
    return out+[(m['id'],'e',m['prompt'],1) for m in J['dog_moves'] if m['id'] not in c['by_code']]
has=lambda c,m:os.path.exists(f"{folder(c)}{c['id']}_{m}_8.png")
missing=lambda c:[w for w in wanted(c) if not has(c,w[0])]
def table():
    out=['# הדמויות במשחק','','נכתב לבד על ידי `python3 tools/character.py pack`. לא עורכים ידנית.','']
    for kind,title in(('dog','כלבים'),('person','עוברים ושבים')):
        cs=[c for c in J['characters'] if c['kind']==kind]; ms=(['run_'+v for v in J['dog_run']['views']]+[m['id'] for m in J['dog_moves']]) if kind=='dog' else [m['id'] for m in J['person_moves']]
        if kind=='dog': ms=['run']+ms[5:]
        out+=[f'## {title}','','| דמות | שם | במשחק | '+' | '.join(ms)+' |','|---|---|---|'+'---|'*len(ms)]
        for c in cs:
            code=c.get('by_code',[]); cell=lambda m:'קוד' if m in code or 'everything' in code else '✅' if (all(has(c,'run_'+v) for v in J['dog_run']['views']) if m=='run' else has(c,m)) else '⬜'
            out.append(f"| {c['id']} | {c['name']} | {'כן' if c['in_game'] else 'לא'} | "+' | '.join(map(cell,ms))+' |')
        out.append('')
    return '\n'.join(out)+'\n✅ מצויר · קוד: המשחק מצייר לבד · ⬜ חסר\n'
def status():
    print(table())
    for c in J['characters']:
        m=missing(c)
        if m: print(('IN THE GAME ' if c['in_game'] else 'out of it   ')+c['id'],'misses',', '.join(x[0] for x in m),f"(about {MOVE_COST*len(m)+(0 if c.get('views') or c['kind']=='dog' and all(x[1]=='e' for x in m) else TURN_COST)} generations)")
def call(p,body=None):
    key=os.environ.get('PIXELLAB_KEY') or open(os.path.expanduser('~/.secrets/pixellab_key')).read().strip()
    r=urllib.request.Request('https://api.pixellab.ai/v2'+p,json.dumps(body).encode() if body is not None else None,{'Authorization':'Bearer '+key,'Content-Type':'application/json','User-Agent':'curl/8'})
    try: return json.load(urllib.request.urlopen(r,timeout=120))
    except urllib.error.HTTPError as x: raise RuntimeError(f'{p} {x.code} {x.read()[:400]}')
left=lambda:call('/balance')['subscription']['generations']
def b64(im):
    f=io.BytesIO(); im.save(f,'PNG'); return {'type':'base64','base64':'data:image/png;base64,'+base64.b64encode(f.getvalue()).decode(),'format':'png'}
def job(p,body):
    for _ in range(4):
        try: j=call(p,body); break
        except RuntimeError as x:
            if ' 429 ' not in str(x): raise
            time.sleep(15)
    else: raise RuntimeError('PixelLab is busy, try again later')
    i=j.get('background_job_id') or j.get('job_id')
    for _ in range(120):
        r=call('/background-jobs/'+i)
        if r['status'] in('completed','failed'): break
        time.sleep(4)
    if r['status']!='completed': raise RuntimeError(f"{r['status']} {str(r)[:300]}")
    out=[]
    for m in r['last_response']['images']:
        d=base64.b64decode(m['base64'].split(',')[-1]); out.append(Image.frombytes('RGBA',(m['width'],len(d)//4//m['width']),d) if m.get('type')=='rgba_bytes' else Image.open(io.BytesIO(d)).convert('RGBA'))
    return out
def new(i,kind,name,image,text):
    if i in C or not re.fullmatch(r'[a-z][a-z0-9]*',i): sys.exit('the id must be new, in small English letters')
    a=Image.open(image).convert('RGBA'); a=a.crop(a.getbbox()); foot=FOOT[kind]; hi,wi=(34,54) if kind=='dog' else (60,44)
    if a.height>hi*1.25 or a.width>wi*1.25: sys.exit(f'{a.size} is too big: a {kind} is about {wi}x{hi} pixels, drawn at that size and not shrunk')
    b=Image.new('RGBA',(80,80)); b.paste(a,(40-a.width//2,foot-a.height)); os.makedirs(P+'base',exist_ok=True); b.save(f'{P}base/{i}.png')
    c={'id':i,'kind':kind,'name':name,'text':text,'in_game':False}
    if kind=='dog': c.update(skin=max(x['skin'] for x in J['characters'] if x['kind']=='dog')+1,by_code=[],stretch=6,clean=['e23b34','ffd44f','ffffff','f0718a','1d2f3a'])
    else: c['clean']=['ffffff','080830']
    J['characters'].append(c); save(); print('added',i,'- next: make',i)
def sheet(i,files,name):
    o=Image.new('RGBA',(9*160,160*len(files)),(116,180,90,255))
    for r,L in enumerate(files):
        for k,f in enumerate(L):
            if os.path.exists(f): o.alpha_composite(Image.open(f).convert('RGBA').resize((160,160),0),(k*160,r*160))
    f=f'/tmp/{i}_{name}.png'; o.convert('RGB').save(f); print('look at',f)
def make(i,go):
    c=C[i]; m=missing(c)
    if not m: return print(i,'has everything')
    turned=os.path.exists(f'{P}base/{i}_turn_7.png'); simple=c['kind']=='dog' and all(x[1]=='e' for x in m)
    if not simple and not c.get('views'):
        if turned: print('the turned pictures are here but have no names yet')
        elif not go: return print(f'{i}: first 8 turned pictures ({TURN_COST}), then {len(m)} moves: about {MOVE_COST*len(m)+TURN_COST} generations. Say it to the user, then add --go')
        else:
            a=left(); ims=job('/generate-8-rotations-v3',{'first_frame':b64(Image.open(f'{P}base/{i}.png')),'first_frame_direction':'east' if c['kind']=='dog' else 'south','description':c.get('text',c['id']),'no_background':True,'seed':5})
            for k,x in enumerate(ims): x.save(f'{P}base/{i}_turn_{k}.png')
            print('spent',a-left())
        sheet(i,[[f'{P}base/{i}_turn_{k}.png' for k in range(8)]],'turns'); need=J['dog_run']['views'] if c['kind']=='dog' else ['se','ne']
        return print('look which picture is which view, then: views',i,' '.join(v+'=?' for v in need))
    if not go: return print(f"{i} misses {', '.join(x[0] for x in m)}: about {MOVE_COST*len(m)} generations. Say it to the user, then add --go")
    a=left()
    for n,view,text,first in m:
        src=f'{P}base/{i}.png' if view=='e' or not c.get('views') else f"{P}base/{i}_turn_{c['views'][view]}.png"
        ims=job('/animate-with-text-v3',{'first_frame':b64(Image.open(src).convert('RGBA')),'action':text,'frame_count':8,'seed':5,'no_background':True})
        for k,x in enumerate(ims):
            if k>=first: x.save(f'{folder(c)}{i}_{n}_{k}.png')
        print(n,len(ims),flush=True)
    print('spent',a-left(),'left',left()); frames(i)
def frames(i):
    c=C[i]; sheet(i,[[f"{folder(c)}{i}_{n}_{k}.png" for k in range(9)] for n,*_ in wanted(c)],'frames')
def blocked(c):
    """Drawings without which this character cannot be shown at all."""
    return [x[0] for x in missing(c) if (c['kind']=='person' and x[0]!='fall') or x[0].startswith('run')]
def pack():
    bad=[(c['id'],[x[0] for x in missing(c)]) for c in J['characters'] if c['in_game'] and missing(c)]
    for i,m in bad: print('missing in the game:',i,m)
    if any(blocked(C[i]) for i,_ in bad): sys.exit('draw those first, or turn the character off')
    dogs=[c for c in J['characters'] if c['kind']=='dog' and c['in_game']]; first=next((c for c in dogs if c.get('default')),dogs[0])
    for t in('moves','cast'): subprocess.run([sys.executable,D+t+'.py'],check=True)
    p=D+'../page.html'; s=open(p,encoding='utf-8').read()
    s,n=re.subn(r'const DOGS=\[.*?\];.*',lambda _:'const DOGS='+json.dumps([[c['skin'],c['name']] for c in dogs],ensure_ascii=False,separators=(',',':'))+f";const DEFAULT_DOG={first['skin']};",s,count=1); assert n==1
    open(p,'w',encoding='utf-8').write(s); open(D+'../docs/CHARACTERS.md','w',encoding='utf-8').write(table()); print('packed; now sh build.sh')
a=sys.argv[1:]; go='--go' in a; a=[x for x in a if x!='--go']
if __name__=='__main__':
    if not a: print(__doc__)
    elif a[0]=='status': status()
    elif a[0]=='new': new(*a[1:6])
    elif a[0]=='make': make(a[1],go)
    elif a[0]=='sheet': frames(a[1])
    elif a[0]=='views': C[a[1]]['views']={k:int(v) for k,v in(x.split('=') for x in a[2:])}; save(); print('saved')
    elif a[0]=='on' and blocked(C[a[1]]): sys.exit(f'{a[1]} stays out until these are drawn: '+', '.join(blocked(C[a[1]])))
    elif a[0] in('on','off'): C[a[1]]['in_game']=a[0]=='on'; save(); pack()
    elif a[0]=='add-move':
        L=J[a[1]+'_moves']; assert a[2] not in[m['id'] for m in L]; L.append({'id':a[2],'prompt':a[3]} if a[1]=='dog' else {'id':a[2],'view':'se','prompt':a[3]}); save(); status()
    elif a[0]=='pack': pack()
    else: print(__doc__)
