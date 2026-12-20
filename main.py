# v2: polished entry
import os
html="""<!doctype html><meta charset=utf-8><title>Escape the Study</title>
<style>body{font-family:sans-serif;background:#222;color:#eee;text-align:center}button{margin:6px;padding:10px 18px;font-size:16px}</style>
<h2>Escape the Study</h2><p id=t>You wake in a locked study. A desk, a bookshelf, a painting.</p><div id=b></div>
<script>
let state={key:false,code:false};
function show(txt,btns){t.textContent=txt;b.innerHTML='';btns.forEach(([label,fn])=>{let btn=document.createElement('button');btn.textContent=label;btn.onclick=fn;b.appendChild(btn)})}
function room(){show('A desk, a bookshelf, a painting. A locked door.',[['Search desk',desk],['Bookshelf',shelf],['Painting',paint],['Try door',door]])}
function desk(){if(!state.key){state.key=true;show('In the drawer: a brass key!', [['Back',room]])}else show('Empty drawer.',[['Back',room]])}
function shelf(){state.code=true;show('A book falls open: the code is 1847.',[['Back',room]])}
function paint(){show(state.code?'Behind the painting: a safe. You enter 1847. Inside, a silver key!':'Behind the painting: a safe with a 4-digit lock.',[['Back',room]]);if(state.code)state.silver=true}
function door(){if(state.silver)show('The silver key turns. You escape into the dawn. YOU WIN!',[]);else if(state.key)show('The brass key does not fit the door.',[['Back',room]]);else show('Locked tight.',[['Back',room]])}
room();
</script>"""
os.makedirs("/output",exist_ok=True)
open("/output/entry.html","w").write(html)
