import fs from "fs";
import {geoNaturalEarth1,geoPath} from "d3-geo";
import {feature,mesh} from "topojson-client";
const topo=JSON.parse(fs.readFileSync("node_modules/world-atlas/countries-110m.json"));
const pts=JSON.parse(fs.readFileSync("donnees/pts.json"));
const W=1000,H=520;
const proj=geoNaturalEarth1().fitExtent([[6,6],[W-6,H-6]],{type:"Sphere"});
const gp=geoPath(proj).digits(1);
const land=gp(feature(topo,topo.objects.land));
const borders=gp(mesh(topo,topo.objects.countries,(a,b)=>a!==b));
const sphere=gp({type:"Sphere"});
const P=pts.map(p=>{const [x,y]=proj([p.lon,p.lat]);return {...p,x:+x.toFixed(1),y:+y.toFixed(1)}});
const [x1,y1]=proj([-28,66]),[x2,y2]=proj([48,27]);
const eu=[x1,y1,x2-x1,y2-y1].map(v=>+v.toFixed(0));
const html=`<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Planisphère des escales Transavia France</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<style>
:root{--bg:#f6f7f9;--sea:#dfe9f3;--land:#fff;--bd:#c5ccd6;--tx:#1d2733;--mut:#5b6775;--card:#fff;--cdm:#1a9850;--adv:#f28e2b;--std:#4575b4;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#12171d;--sea:#18222d;--land:#26303c;--bd:#3b4857;--tx:#e8edf2;--mut:#9aa7b5;--card:#1b232c;--cdm:#3fd07f;--adv:#ffa94d;--std:#6ea0e8}}
html{scroll-padding-top:env(safe-area-inset-top,0px)}
body{margin:0;background:var(--bg);color:var(--tx);font-family:Arial,Helvetica,sans-serif}
header{padding:14px 16px 6px}h1{font-size:19px;margin:0 0 4px}p{margin:0;color:var(--mut);font-size:13px}
.bar{display:flex;flex-wrap:wrap;gap:8px;padding:8px 16px}
button{font:inherit;font-size:13px;border:1px solid var(--bd);background:var(--card);color:var(--tx);border-radius:18px;padding:6px 12px;cursor:pointer;display:flex;align-items:center;gap:7px}
button[aria-pressed="false"]{opacity:.45}.dot{width:12px;height:12px;border-radius:50%;display:inline-block}
#wrap{margin:0 12px 12px;border:1px solid var(--bd);border-radius:10px;overflow:hidden;background:var(--sea);touch-action:none;position:relative}
svg{display:block;width:100%;height:auto;cursor:grab}
#tip{position:fixed;pointer-events:none;background:var(--card);color:var(--tx);border:1px solid var(--bd);border-radius:6px;padding:6px 9px;font-size:12px;display:none;z-index:5;box-shadow:0 2px 8px rgba(0,0,0,.2)}
small{display:block;padding:0 16px 14px;color:var(--mut);font-size:11px}
</style></head><body>
<header><h1>Escales de Transavia France : CDM, Advanced et Standard</h1><p>${P.length} terrains. Molette ou pincement pour zoomer, glisser pour déplacer, survol ou toucher pour le détail.</p></header>
<div class="bar" id="bar"></div>
<div id="wrap"><svg id="m" viewBox="0 0 ${W} ${H}"><path d="${sphere}" fill="var(--sea)"/><path d="${land}" fill="var(--land)"/><path d="${borders}" fill="none" stroke="var(--bd)" stroke-width=".6" vector-effect="non-scaling-stroke"/><g id="g"></g></svg></div>
<small>Source du statut : EUROCONTROL, notice NOM-IN/25-019 (24/07/2025). CDM = A-CDM + ANI ; Advanced = « Advanced ATC TWR » ; Standard = autres terrains, dont ceux hors zone Eurocontrol (non listés). Positions approximatives.</small>
<div id="tip"></div>
<script>
var P=${JSON.stringify(P.map(({i,a,v,p,c,x,y})=>[i,a,v,p,c,x,y]))};
var CAT={cdm:["CDM","var(--cdm)"],adv:["Advanced","var(--adv)"],std:["Standard","var(--std)"]};
var W=${W},H=${H},vb=[0,0,W,H],on={cdm:1,adv:1,std:1},svg=document.getElementById("m"),g=document.getElementById("g"),tip=document.getElementById("tip"),NS="http://www.w3.org/2000/svg";
var order={std:0,adv:1,cdm:2};
P.slice().sort(function(a,b){return order[a[4]]-order[b[4]]}).forEach(function(d){var c=document.createElementNS(NS,"circle");c.setAttribute("cx",d[5]);c.setAttribute("cy",d[6]);c.setAttribute("fill",CAT[d[4]][1]);c.setAttribute("stroke","var(--card)");c.setAttribute("stroke-width",".8");c.setAttribute("vector-effect","non-scaling-stroke");c.dataset.c=d[4];c.d=d;g.appendChild(c)});
function draw(){svg.setAttribute("viewBox",vb.join(" "));var r=3.4*Math.pow(vb[2]/W,.55);[].forEach.call(g.children,function(c){c.setAttribute("r",r);c.style.display=on[c.dataset.c]?"":"none"})}
var bar=document.getElementById("bar");
Object.keys(CAT).forEach(function(k){var n=P.filter(function(d){return d[4]==k}).length,b=document.createElement("button");b.setAttribute("aria-pressed","true");b.innerHTML='<span class="dot" style="background:'+CAT[k][1]+'"></span>'+CAT[k][0]+" ("+n+")";b.onclick=function(){on[k]=!on[k];b.setAttribute("aria-pressed",on[k]);draw()};bar.appendChild(b)});
[["Monde",[0,0,W,H]],["Europe et Méditerranée",${JSON.stringify(eu)}]].forEach(function(v){var b=document.createElement("button");b.textContent=v[0];b.onclick=function(){vb=v[1].slice();draw()};bar.appendChild(b)});
function pt(e){var r=svg.getBoundingClientRect();return [vb[0]+(e.clientX-r.left)/r.width*vb[2],vb[1]+(e.clientY-r.top)/r.height*vb[3]]}
function zoom(f,p){var w=Math.min(W,Math.max(25,vb[2]*f)),k=w/vb[2];vb=[p[0]-(p[0]-vb[0])*k,p[1]-(p[1]-vb[1])*k,w,vb[3]*k];draw()}
svg.addEventListener("wheel",function(e){e.preventDefault();zoom(e.deltaY>0?1.2:1/1.2,pt(e))},{passive:false});
var ptr={},last=0,drag=null;
svg.addEventListener("pointerdown",function(e){ptr[e.pointerId]=e;drag=[e.clientX,e.clientY];svg.setPointerCapture(e.pointerId);last=0});
svg.addEventListener("pointerup",function(e){delete ptr[e.pointerId];drag=null;last=0});
svg.addEventListener("pointermove",function(e){var ids=Object.keys(ptr);
 if(ids.length==2){ptr[e.pointerId]=e;var a=ptr[ids[0]],b=ptr[ids[1]],dd=Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY);if(last)zoom(last/dd,pt({clientX:(a.clientX+b.clientX)/2,clientY:(a.clientY+b.clientY)/2}));last=dd;return}
 if(drag&&ids.length==1){var r=svg.getBoundingClientRect();vb[0]-=(e.clientX-drag[0])/r.width*vb[2];vb[1]-=(e.clientY-drag[1])/r.width*vb[2]*(vb[3]/vb[2])*(r.width/r.height)*0+0;vb[1]-=(e.clientY-drag[1])/r.height*vb[3]-0;drag=[e.clientX,e.clientY];draw()}});
function show(e){var c=e.target;if(!c.d){tip.style.display="none";return}var d=c.d;tip.innerHTML="<b>"+d[2]+"</b> ("+d[3]+")<br>OACI "+d[0]+" · IATA "+d[1]+"<br>"+CAT[d[4]][0];tip.style.display="block";tip.style.left=Math.min(e.clientX+12,innerWidth-190)+"px";tip.style.top=(e.clientY+12)+"px"}
svg.addEventListener("mousemove",show);svg.addEventListener("mouseleave",function(){tip.style.display="none"});svg.addEventListener("click",show);
draw();
</script></body></html>`;
fs.writeFileSync("sortie/planisphere_escales_transavia_france.html",html);
console.log(html.length);
