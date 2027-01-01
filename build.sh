#!/bin/sh
# Test the game, compile it to WebAssembly and put it inside index.html.
set -e
blood check && blood test && blood lint
blood build leash --target wasm32-unknown-unknown --emit cdylib -o leash.wasm
python3 -c "import base64;p=open('page.html',encoding='utf-8').read().replace('@@LIGHT@@',open('light.html',encoding='utf-8').read());open('index.html','w',encoding='utf-8').write(p.replace('@@WASM@@',base64.b64encode(open('leash.wasm','rb').read()).decode()))"
# The page itself is not checked by Blood: at least its scripts have to parse.
python3 - <<'P'
import re,subprocess
for i,s in enumerate(re.findall(r'<script(?![^>]*src=)[^>]*>(.*?)</script>',open('index.html',encoding='utf-8').read(),re.S)):
    if s.lstrip().startswith('#version') or 'void main' in s[:4000] and 'gl_' in s[:4000] and 'const light' not in s: continue
    f=f'/tmp/leash_page_{i}.mjs'; open(f,'w',encoding='utf-8').write(s); subprocess.run(['node','--check',f],check=True)
print('ok: page scripts parse')
P
