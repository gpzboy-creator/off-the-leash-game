#!/bin/sh
# Test the game, compile it to WebAssembly and put it inside index.html.
set -e
blood check
blood test
blood lint
blood build leash --target wasm32-unknown-unknown --emit cdylib -o leash.wasm
python3 tools/page.py
# The page itself is not checked by Blood: at least its scripts have to parse.
python3 - <<'P'
import re,subprocess
n=0
for tag,s in re.findall(r'<script([^>]*)>(.*?)</script>',open('index.html',encoding='utf-8').read(),re.S):
    if 'x-' in tag or 'src=' in tag or 'json' in tag: continue   # shaders
    f=f'/tmp/leash_page_{n}.mjs'; n+=1; open(f,'w',encoding='utf-8').write(s); subprocess.run(['node','--check',f],check=True)
assert n; print('ok:',n,'page scripts parse')
P
