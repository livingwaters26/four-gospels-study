import json
from content import PAGES

out = ["const T={};",
 "function page(id,title,kicker,one,body,rabbits){T[id]={id,title,kicker,one,body,rabbits:rabbits||[]};}"]
for (id, title, kicker, one, body, rabbits) in PAGES:
    out.append("page(%s);" % ",".join(json.dumps(x, ensure_ascii=True) for x in (id, title, kicker, one, body, rabbits)))

head = open('head.html', encoding='utf-8').read()
js = "<script>\n" + "\n".join(out) + """
const view_el=document.getElementById("view"),trailEl=document.getElementById("trail"),backBtn=document.getElementById("back");
let trail=[];
function idFromHash(){const h=location.hash.replace(/^#\\/?/,"");return T[h]?h:"home";}
function render(){
 const id=idFromHash(),t=T[id];
 document.title=id==="home"?"The Four Gospels Side by Side":t.title+" · The Four Gospels Side by Side";
 let html=`<div class="kicker">${t.kicker}</div><h1>${t.title}</h1>`;
 if(t.one)html+=`<div class="one"><b>In one sentence</b>${t.one}</div>`;
 html+=t.body;
 if(t.rabbits.length){html+=`<div class="rabbit"><h3>Rabbit trails</h3>`+t.rabbits.map(r=>`<a href="#/${r[0]}">→ ${r[1]}</a>`).join("")+`<a href="#/home">⌂ Back to the start</a></div>`;}
 view_el.innerHTML=html;
 if(trail[trail.length-1]!==id){const i=trail.lastIndexOf(id);if(i>=0)trail=trail.slice(0,i+1);else trail.push(id);}
 trail=trail.slice(-6);
 trailEl.innerHTML="<span>Your trail:</span>"+trail.map((x,i)=>i===trail.length-1?`<span class="cur">${T[x].title}</span>`:`<a href="#/${x}">${T[x].title}</a> <span>›</span>`).join(" ");
 backBtn.disabled=trail.length<2;
 window.scrollTo(0,0);view_el.focus({preventScroll:true});
}
backBtn.addEventListener("click",()=>{if(trail.length>1){const prev=trail[trail.length-2];trail=trail.slice(0,-1);location.hash="#/"+prev;}});
window.addEventListener("hashchange",render);
render();
</script>
</body>
</html>
"""
open('index.html', 'w', encoding='utf-8').write(head + js)
print("pages:", len(PAGES), "bytes:", len(head + js))
