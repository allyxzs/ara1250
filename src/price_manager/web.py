"""Trilingual page for ARA 1250 (EN default, PT, ES).

A wall of rotated neon price tags on dark; clicking a tag enlarges it as the
featured tag with its indicators and pricing-process stages. All UI strings
live in DICIONARIOS (same keys in the three languages) and page_html()
embeds them as JSON for the page script.
"""
import json

DICIONARIOS = {
    "en": {
        "title": "Price Manager",
        "subtitle": "A neon wall of price tags that organizes your pricing process and indicators — margin, markup, suggested price, competitor gap — private and offline.",
        "wall": "Price-tag wall",
        "wallHint": "Click a tag to enlarge it and see its indicators and process stages.",
        "featured": "Featured tag",
        "indicators": "Indicators",
        "avgMargin": "Average margin",
        "belowTarget": "Below target",
        "avgTicket": "Average ticket",
        "totalRevenue": "Total revenue",
        "potential": "Repricing potential (below-target)",
        "products": "Products",
        "current": "Current price",
        "suggested": "Suggested price",
        "competitor": "Competitor",
        "noCompetitor": "no competitor price",
        "cost": "Cost",
        "margin": "Margin",
        "markup": "Markup",
        "gap": "Gap vs competitor",
        "units": "Units sold",
        "revenue": "Revenue",
        "grossProfit": "Gross profit",
        "target": "Target margin",
        "tax": "Tax",
        "fee": "Fee",
        "statusBelow": "below target",
        "statusHealthy": "healthy",
        "statusPremium": "premium",
        "process": "Pricing process",
        "stepCost": "cost",
        "stepMargin": "margin",
        "stepCompetitor": "competitor",
        "stepApproval": "approval",
        "stepPublication": "publication",
        "stateDone": "done",
        "stateAttention": "attention",
        "statePending": "pending",
        "try": "Organize your prices",
        "tryHint": "Paste JSON like the example ({products:[...], targetMarginPct, taxPct, feePct}) and analyze locally.",
        "analyze": "Analyze",
        "ok": "Price wall updated.",
        "err": "Invalid JSON or pricing data.",
        "limits": "Honest limits: this tool only organizes numbers you supply. It is NOT pricing or financial advice nor a commercial recommendation; it knows nothing about your market, demand, real taxes or the law.",
    },
    "pt": {
        "title": "Gestor de Preços",
        "subtitle": "Uma parede de etiquetas de preço neon que organiza seu processo e indicadores de preços — margem, markup, preço sugerido, diferença vs concorrente — privado e offline.",
        "wall": "Parede de etiquetas",
        "wallHint": "Clique numa etiqueta para ampliá-la e ver indicadores e etapas do processo.",
        "featured": "Etiqueta em destaque",
        "indicators": "Indicadores",
        "avgMargin": "Margem média",
        "belowTarget": "Abaixo da meta",
        "avgTicket": "Ticket médio",
        "totalRevenue": "Receita total",
        "potential": "Potencial de reprecificação (abaixo da meta)",
        "products": "Produtos",
        "current": "Preço atual",
        "suggested": "Preço sugerido",
        "competitor": "Concorrente",
        "noCompetitor": "sem preço de concorrente",
        "cost": "Custo",
        "margin": "Margem",
        "markup": "Markup",
        "gap": "Diferença vs concorrente",
        "units": "Unidades vendidas",
        "revenue": "Receita",
        "grossProfit": "Lucro bruto",
        "target": "Margem-alvo",
        "tax": "Imposto",
        "fee": "Taxa",
        "statusBelow": "abaixo da meta",
        "statusHealthy": "saudável",
        "statusPremium": "prêmio",
        "process": "Processo de precificação",
        "stepCost": "custo",
        "stepMargin": "margem",
        "stepCompetitor": "concorrente",
        "stepApproval": "aprovação",
        "stepPublication": "publicação",
        "stateDone": "feito",
        "stateAttention": "atenção",
        "statePending": "pendente",
        "try": "Organize seus preços",
        "tryHint": "Cole JSON como o exemplo ({products:[...], targetMarginPct, taxPct, feePct}) e analise localmente.",
        "analyze": "Analisar",
        "ok": "Parede de preços atualizada.",
        "err": "JSON ou dados de preços inválidos.",
        "limits": "Limites honestos: esta ferramenta só organiza números fornecidos por você. NÃO é aconselhamento de preços/financeiro nem recomendação comercial; não conhece seu mercado, demanda, impostos reais nem a lei.",
    },
    "es": {
        "title": "Gestor de Precios",
        "subtitle": "Una pared de etiquetas de precio neón que organiza tu proceso e indicadores de precios — margen, markup, precio sugerido, diferencia vs competidor — privado y sin conexión.",
        "wall": "Pared de etiquetas",
        "wallHint": "Haz clic en una etiqueta para ampliarla y ver sus indicadores y etapas del proceso.",
        "featured": "Etiqueta destacada",
        "indicators": "Indicadores",
        "avgMargin": "Margen medio",
        "belowTarget": "Por debajo de la meta",
        "avgTicket": "Ticket medio",
        "totalRevenue": "Ingresos totales",
        "potential": "Potencial de reprecio (bajo la meta)",
        "products": "Productos",
        "current": "Precio actual",
        "suggested": "Precio sugerido",
        "competitor": "Competidor",
        "noCompetitor": "sin precio de competidor",
        "cost": "Costo",
        "margin": "Margen",
        "markup": "Markup",
        "gap": "Diferencia vs competidor",
        "units": "Unidades vendidas",
        "revenue": "Ingresos",
        "grossProfit": "Beneficio bruto",
        "target": "Margen objetivo",
        "tax": "Impuesto",
        "fee": "Comisión",
        "statusBelow": "por debajo de la meta",
        "statusHealthy": "saludable",
        "statusPremium": "premium",
        "process": "Proceso de fijación de precios",
        "stepCost": "costo",
        "stepMargin": "margen",
        "stepCompetitor": "competidor",
        "stepApproval": "aprobación",
        "stepPublication": "publicación",
        "stateDone": "hecho",
        "stateAttention": "atención",
        "statePending": "pendiente",
        "try": "Organiza tus precios",
        "tryHint": "Pega JSON como el ejemplo ({products:[...], targetMarginPct, taxPct, feePct}) y analiza localmente.",
        "analyze": "Analizar",
        "ok": "Pared de precios actualizada.",
        "err": "JSON o datos de precios no válidos.",
        "limits": "Límites honestos: esta herramienta solo organiza números que tú aportas. NO es asesoramiento de precios/financiero ni recomendación comercial; no conoce tu mercado, la demanda, los impuestos reales ni la ley.",
    },
}

_TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1250 — Price Manager</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,sans-serif;color:#f5f3ff;background:
 radial-gradient(700px 420px at 0% -10%,rgba(255,59,107,.28),transparent),
 radial-gradient(700px 420px at 55% -20%,rgba(255,210,61,.20),transparent),
 radial-gradient(800px 500px at 110% 0%,rgba(61,200,255,.26),transparent),
 radial-gradient(800px 600px at 50% 115%,rgba(176,61,255,.30),transparent),#0b0b18}
.wrap{max-width:1180px;margin:auto;padding:22px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#e9e7ff;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#ff3b6b,#ffd23d,#3dff8a,#3dc8ff,#b03dff);color:#14102b}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px;background:linear-gradient(90deg,#ff3b6b,#ff8a3d,#ffd23d,#3dff8a,#3dc8ff,#b03dff);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{color:#c7c2ee;max-width:760px;line-height:1.55}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin:20px 0}
.kpi{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:20px;padding:16px;backdrop-filter:blur(12px)}
.kpi b{font-size:28px;display:block}.kpi span{color:#b9b3e6;font-size:12px;text-transform:uppercase;letter-spacing:.07em}
.grid{display:grid;grid-template-columns:1.2fr 1fr;gap:20px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
.wall{display:flex;flex-wrap:wrap;gap:20px 16px;padding:18px 4px 8px}
.tag{position:relative;width:158px;padding:26px 14px 14px;border-radius:6px 22px 22px 6px;cursor:pointer;
 background:linear-gradient(160deg,rgba(255,255,255,.14),rgba(255,255,255,.04));
 border:2px solid var(--c);box-shadow:0 0 18px -4px var(--c);transition:transform .18s}
.tag::before{content:"";position:absolute;top:9px;left:12px;width:14px;height:14px;border-radius:50%;
 background:#0b0b18;border:2px solid var(--c)}
.tag::after{content:"";position:absolute;top:-26px;left:17px;width:2px;height:30px;background:repeating-linear-gradient(var(--c) 0 4px,transparent 4px 8px);transform:rotate(24deg);transform-origin:bottom}
.tag:hover{transform:rotate(0deg) scale(1.05)!important}
.tag.sel{outline:3px solid #fff;outline-offset:2px}
.tag .nm{font-weight:800;font-size:15px}.tag .pr{font-size:27px;font-weight:900;color:var(--c)}
.tag .meta{color:#c7c2ee;font-size:12px;line-height:1.5}
.badge{display:inline-block;border-radius:999px;padding:2px 10px;font-size:11px;font-weight:800;background:var(--c);color:#14102b;margin-top:7px}
.big{position:relative;transform:rotate(-2deg);border:3px solid var(--c);border-radius:10px 38px 38px 10px;
 padding:38px 26px 24px;background:linear-gradient(160deg,rgba(255,255,255,.16),rgba(255,255,255,.04));
 box-shadow:0 0 42px -6px var(--c);margin-top:26px}
.big::before{content:"";position:absolute;top:14px;left:18px;width:22px;height:22px;border-radius:50%;background:#0b0b18;border:3px solid var(--c)}
.big::after{content:"";position:absolute;top:-44px;left:27px;width:3px;height:52px;background:repeating-linear-gradient(var(--c) 0 5px,transparent 5px 10px);transform:rotate(24deg);transform-origin:bottom}
.big .pr{font-size:clamp(42px,7vw,64px);font-weight:900;color:var(--c);line-height:1}
.rows{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;margin-top:16px}
.row{background:rgba(0,0,0,.28);border-radius:14px;padding:10px 12px}.row span{display:block;color:#b9b3e6;font-size:11px;text-transform:uppercase;letter-spacing:.06em}.row b{font-size:18px}
.steps{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.step{border-radius:999px;padding:7px 13px;font-size:13px;font-weight:700;border:1px solid rgba(255,255,255,.25)}
.step.done{background:rgba(61,255,138,.20);border-color:#3dff8a}
.step.attention{background:rgba(255,138,61,.22);border-color:#ff8a3d}
.step.pending{opacity:.65}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(255,255,255,.22);background:#070714;color:#f5f3ff;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#ff3b6b,#ffd23d,#3dff8a,#3dc8ff);color:#14102b;cursor:pointer;margin-top:12px}
.note{color:#b9b3e6;font-size:14px;line-height:1.55}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1250</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="kpis">
<div class="kpi"><span data-i18n="avgMargin"></span><b id="k-margin">–</b></div>
<div class="kpi"><span data-i18n="belowTarget"></span><b id="k-below">–</b></div>
<div class="kpi"><span data-i18n="avgTicket"></span><b id="k-ticket">–</b></div>
<div class="kpi"><span data-i18n="totalRevenue"></span><b id="k-revenue">–</b></div>
<div class="kpi"><span data-i18n="potential"></span><b id="k-potential">–</b></div>
</div>
<div class="grid">
<section class="card"><h2 data-i18n="wall"></h2><p class="note" data-i18n="wallHint"></p>
<div class="wall" id="wall"></div></section>
<section class="card"><h2 data-i18n="featured"></h2><div id="featured"></div></section>
</div>
<section class="card" style="margin-top:20px"><h2 data-i18n="try"></h2>
<p class="note" data-i18n="tryHint"></p>
<textarea id="input"></textarea><br>
<button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N = __DICIONARIOS__;
const COLORS=["#ff3b6b","#ff8a3d","#ffd23d","#3dff8a","#3dc8ff","#b03dff"];
const ROT=[-5,3,-2,4,-4,2];
let lang=localStorage.getItem("ara1250-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const money=v=>Number(v).toFixed(2);
const statusKey=s=>s==="below-target"?"statusBelow":s==="premium"?"statusPremium":"statusHealthy";
const stepKey=k=>"step"+k[0].toUpperCase()+k.slice(1);
const stateKey=s=>"state"+s[0].toUpperCase()+s.slice(1);
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang],ind=d.indicators;
 document.getElementById("k-margin").textContent=ind.averageMarginPct+"%";
 document.getElementById("k-below").textContent=ind.belowTargetCount+" / "+ind.productCount;
 document.getElementById("k-ticket").textContent=money(ind.averageTicket);
 document.getElementById("k-revenue").textContent=money(ind.totalRevenue);
 document.getElementById("k-potential").textContent="+"+money(ind.potentialDeltaProfit);
 document.getElementById("wall").innerHTML=d.products.map((p,i)=>
  '<div class="tag'+(i===sel?" sel":"")+'" data-i="'+i+'" style="--c:'+COLORS[i%6]+';transform:rotate('+ROT[i%6]+'deg)">'
  +'<div class="nm">'+esc(p.name)+'</div><div class="pr">'+money(p.currentPrice)+'</div>'
  +'<div class="meta">'+esc(p.sku)+' · '+esc(p.category)+'<br>'+t.margin+' '+p.marginPct+'% · '+t.suggested+' '+money(p.suggestedPrice)+'</div>'
  +'<span class="badge">'+t[statusKey(p.status)]+'</span></div>').join("");
 const p=d.products[sel],c=COLORS[sel%6];
 const row=(label,value)=>'<div class="row"><span>'+label+'</span><b>'+value+'</b></div>';
 document.getElementById("featured").innerHTML=
  '<div class="big" style="--c:'+c+'"><div style="font-weight:800;font-size:20px">'+esc(p.name)
  +' <span class="badge">'+t[statusKey(p.status)]+'</span></div>'
  +'<div class="meta" style="color:#c7c2ee">'+esc(p.sku)+' · '+esc(p.category)+'</div>'
  +'<div class="pr">'+money(p.currentPrice)+'</div>'
  +'<div class="rows">'
  +row(t.cost,money(p.cost))+row(t.suggested,money(p.suggestedPrice))
  +row(t.competitor,p.competitorPrice===null?t.noCompetitor:money(p.competitorPrice))
  +row(t.margin,p.marginPct+"%")+row(t.markup,p.markupPct===null?"–":p.markupPct+"%")
  +row(t.gap,p.competitorGapPct===null?"–":(p.competitorGapPct>0?"+":"")+p.competitorGapPct+"%")
  +row(t.units,p.unitsSold)+row(t.revenue,money(p.revenue))+row(t.grossProfit,money(p.grossProfit))
  +row(t.target,d.targetMarginPct+"%")+row(t.tax,d.taxPct+"%")+row(t.fee,d.feePct+"%")
  +'</div><h3>'+t.process+'</h3><div class="steps">'
  +p.steps.map(s=>'<span class="step '+s.state+'">'+t[stepKey(s.key)]+' · '+t[stateKey(s.state)]+'</span>').join("")
  +'</div></div>';
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1250-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{
 const r=await fetch("/api/prices",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render();
 document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({targetMarginPct:30,taxPct:12,feePct:3,products:[{name:"Aurora Lamp",sku:"LMP-01",cost:42,currentPrice:89.90,competitorPrice:94.90,unitsSold:120,category:"lighting"}]},null,2);
apply();
</script></body></html>
"""


def page_html():
    return _TEMPLATE.replace(
        "__DICIONARIOS__",
        json.dumps(DICIONARIOS, ensure_ascii=False, sort_keys=True))
