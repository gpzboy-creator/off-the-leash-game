#!/bin/sh
# Test the game, compile it to WebAssembly and put it inside index.html.
set -e
blood check && blood test && blood lint
blood build leash --target wasm32-unknown-unknown --emit cdylib -o leash.wasm
python3 -c "import base64;p=open('page.html',encoding='utf-8').read().replace('@@LIGHT@@',open('light.html',encoding='utf-8').read());open('index.html','w',encoding='utf-8').write(p.replace('@@WASM@@',base64.b64encode(open('leash.wasm','rb').read()).decode()))"
