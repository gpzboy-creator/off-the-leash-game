"""Builds index.html from page.html, light.html and leash.wasm.
Numbers that the rules own are written in the page as @@town.POND_X@@ or
@@town.PAIRS+7@@ and filled in here, so that nobody has to copy them by hand.
An unknown name stops the build."""
import re,glob,base64,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
def numbers():
    raw={}
    for f in glob.glob('*.blood')+glob.glob('town/*.blood'):
        s=open(f,encoding='utf-8').read(); ns=re.search(r'^namespace (\w+)',s,re.M)
        if not ns: continue
        for n,v in re.findall(r'^(?:pub )?const (\w+): [iu]\d+ = ([^\n/]+)',s,re.M): raw[ns[1]+'.'+n]=(ns[1],v.strip())
    done={}
    def get(k,seen=()):
        if k in done: return done[k]
        if k not in raw or k in seen: raise KeyError(k)
        ns,v=raw[k]
        e=re.sub(r'\b(?:(\w+)\.)?([A-Z][A-Z0-9_]*)\b',lambda m:str(get((m[1] or ns)+'.'+m[2],seen+(k,))),v)
        if not re.fullmatch(r'[\d\s+*/()x-]+|0x[0-9a-f]+',e): raise KeyError(k)
        done[k]=int(eval(e.replace('/','//'))); return done[k]
    for k in raw:
        try: get(k)
        except KeyError: pass
    return done
def fill(t,num):
    def one(m):
        k,more=re.fullmatch(r'(\w+\.\w+)((?:[+-][\w.]+)*)',m[1]).groups()
        if k not in num: sys.exit('no such number: '+k)
        v=num[k]
        for sign,x in re.findall(r'([+-])([\w.]+)',more):
            if not x.isdigit() and x not in num: sys.exit('no such number: '+x)
            v+=(int(x) if x.isdigit() else num[x])*(1 if sign=='+' else -1)
        return str(v)
    return re.sub(r'@@(\w+\.\w+(?:[+-][\w.]+)*)@@',one,t)
def clashes(num):   # two names for one slot of the state: one of them overwrites the other
    at={}
    for f in glob.glob('town/state.blood')+['danger.blood']:
        t=open(f,encoding='utf-8').read(); ns=re.search(r'^namespace (\w+)',t,re.M)[1]
        for n in re.findall(r'^(?:pub )?const (\w+): u64 = ',t,re.M):
            if not re.search(r'(_N|_W)$',n) and n not in('KNOCK_N',): at.setdefault(num[ns+'.'+n],[]).append(ns+'.'+n)
    return [v for v in at.values() if len(v)>1]
if __name__=='__main__':
    num=numbers()
    if clashes(num): sys.exit('one slot, two names: '+str(clashes(num)))
    p=open('page.html',encoding='utf-8').read().replace('@@LIGHT@@',open('light.html',encoding='utf-8').read())
    p=fill(p,num); wasm=base64.b64encode(open('leash.wasm','rb').read()).decode()
    left=set(re.findall(r'@@[^@\n]{1,40}@@',p))-{'@@WASM@@'}
    if left: sys.exit('not filled in: '+str(left))
    open('index.html','w',encoding='utf-8').write(p.replace('@@WASM@@',wasm)); print('ok: index.html, numbers from',len(num),'constants')
