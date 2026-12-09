# Plate Compare page

This is the page the set-up skill publishes. The HTML below is the whole page. Before publishing, replace `"__SWIGGY_SERVER__"` and `"__ZOMATO_SERVER__"` with the user's connector names, as SKILL.md explains.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Plate Compare</title>
<meta name="claude:search" content="A tool that compares Swiggy and Zomato for the same food order. You search a restaurant, add dishes to one cart, and see the final bill on both apps side by side: item total, fees, taxes, delivery and the best coupon. Warm off-white page with an orange accent and two bill cards. Also known as a food delivery price comparison.">
<style>
/* Two restaurant bills side by side. Warm counter white, ink, saffron accent; each app tagged in its own hue.
   One column on phones with a sticky cart bar; menu left, cart + bills right above 900px. */
:root{color-scheme:light dark;--bg:light-dark(#fbf7f1,#14110f);--panel:light-dark(#fff,#1e1a17);--ink:light-dark(#1f1a16,#f2ece5);--mute:light-dark(#6c645c,#a99f94);--line:light-dark(#e8e0d6,#342d27);--acc:light-dark(#c2410c,#ff8a4c);--accink:light-dark(#fff,#1a0f08);--sw:#f07a1a;--zo:#e23744;--ok:light-dark(#18794e,#5fd08a)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif;overflow-x:clip}
button,input,select{font:inherit;color:inherit}button{cursor:pointer}
:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.wrap{max-width:1180px;margin:0 auto;padding:14px max(4vw,14px) 110px}
.mono,.price{font-family:ui-monospace,monospace}.price{white-space:nowrap}
.tag{display:inline-flex;align-items:center;gap:6px;font-size:14px;font-weight:600;white-space:nowrap}.tag::before{content:"";width:9px;height:9px;border-radius:50%;background:currentColor;flex:none}
.sw{color:var(--sw)}.zo{color:var(--zo)}.muted{color:var(--mute)}.small{font-size:14px}.err{color:var(--zo);font-size:14px;margin:6px 0}.ok{color:var(--ok)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 16px;border-radius:12px;border:1px solid var(--line);background:var(--panel);font-weight:600;text-decoration:none;color:var(--ink);white-space:nowrap}
.btn.pri{background:var(--acc);border-color:var(--acc);color:var(--accink)}.btn:disabled{opacity:.5;cursor:default}
header{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:6px 20px;margin-bottom:12px}
h1{font-size:clamp(24px,6vw,40px);line-height:1.1;margin:0;font-weight:800;letter-spacing:-.02em}
.conn{display:flex;gap:16px;flex-wrap:wrap}.conn:empty{display:none}
.lnk{border:0;background:none;color:var(--acc);font-weight:600;min-height:32px;padding:0 4px;text-decoration:underline}
.search,.dsearch{display:flex;gap:8px}
.search input,.dsearch input{flex:1;min-height:50px;border-radius:14px;border:1px solid var(--line);background:var(--panel);padding:0 14px;font-size:17px}
.dsearch{margin:10px 0}.dsearch input{min-height:46px;font-size:16px}
.chips{display:flex;gap:8px;overflow-x:auto;padding:12px 0 2px;scrollbar-width:none}.chips::-webkit-scrollbar{display:none}.chips:empty{display:none}
.chip{flex:none;min-height:40px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:var(--panel);font-size:15px}
.chip.on{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.lab{flex:none;align-self:center;font-size:13px;color:var(--mute);padding-right:2px}
.grid{display:grid;gap:20px;margin-top:14px}
@media(min-width:900px){.grid{grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);align-items:start}.side{position:sticky;top:12px;max-height:calc(100vh - 24px);overflow:auto}}
.card{background:var(--panel);border:1px solid var(--line);border-radius:16px}
.list{list-style:none;margin:0;padding:0}
.row{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 12px;align-items:center;padding:14px 16px;border-top:1px solid var(--line)}.row:first-child{border-top:0}
.row h3{margin:0 0 2px;font-size:17px;line-height:1.25}
.meta{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:14px;color:var(--mute)}
.head{display:flex;justify-content:space-between;align-items:center;gap:10px;margin:2px 0 10px;flex-wrap:wrap}
h2{margin:0;font-size:22px;line-height:1.15}
.empty{padding:24px 18px;color:var(--mute)}
.ctl{display:flex;gap:8px;align-items:center;justify-content:flex-end;flex-wrap:wrap}
select{min-height:44px;border-radius:10px;border:1px solid var(--line);background:var(--panel);padding:0 8px;max-width:100%}
.bdgs{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}
.bdg{font-size:13px;font-weight:600;padding:2px 8px;border-radius:999px;background:light-dark(#f6ece0,#2b241e);color:light-dark(#7a3d10,#f2c39a);white-space:nowrap}
.cart{padding:16px}
.citem{padding:12px 0;border-top:1px solid var(--line)}.citem:first-of-type{border-top:0}
.cname{display:flex;justify-content:space-between;gap:10px;font-weight:600}
.step{display:inline-flex;align-items:center;border:1px solid var(--line);border-radius:10px}
.step button{width:40px;min-height:40px;border:0;background:none;font-size:18px}.step span{min-width:24px;text-align:center}
.match{display:grid;gap:4px;margin-top:8px;font-size:14px}.match .m{display:flex;gap:8px;align-items:center;flex-wrap:wrap}.match select{min-height:40px;font-size:14px;flex:1}
.bills{display:grid;gap:12px;grid-template-columns:minmax(0,1fr) minmax(0,1fr);margin-top:12px}
@media(max-width:430px){.bills{grid-template-columns:minmax(0,1fr)}}
.bill{padding:14px;border-radius:14px;border:1px solid var(--line);background:var(--panel);display:flex;flex-direction:column;gap:8px}.bill.win{border:2px solid var(--ok)}
.bill .tot{font-size:28px;font-weight:600;line-height:1.1}
.badge{align-self:flex-start;font-size:13px;font-weight:700;color:var(--ok)}
.bill dl,.osum{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 10px;margin:0;font-size:14px}
.bill dt,.osum dt{color:var(--mute)}.bill dd,.osum dd{margin:0;text-align:right;white-space:nowrap}
.acts{display:flex;gap:8px;flex-wrap:wrap;margin-top:4px}
.verdict{font-size:22px;font-weight:800;line-height:1.2;margin:16px 0 0}
.note{font-size:14px;color:var(--mute);margin:10px 0 0}
.bar{position:fixed;left:0;right:0;bottom:0;padding:10px max(4vw,14px) calc(10px + env(safe-area-inset-bottom));background:var(--panel);border-top:1px solid var(--line);display:flex;justify-content:space-between;align-items:center;gap:10px}
.bar[hidden]{display:none}@media(min-width:900px){.bar{display:none}}
.ord{margin-top:16px;border:2px solid var(--acc)}
.fld{display:grid;gap:6px;margin-top:12px}.fld select{width:100%}
.oitems{margin:10px 0;padding-left:20px;font-size:15px}
.pay{display:flex;flex-wrap:wrap;gap:8px 18px;margin:8px 0}.pay label{display:flex;align-items:center;gap:8px;min-height:44px}.pay input{width:20px;height:20px}
.qr{width:220px;max-width:100%;background:#fff;padding:8px;border-radius:12px;margin-top:8px}
.trk{margin-top:12px}.trk pre{max-height:160px;margin:6px 0}
details{margin-top:18px;font-size:13px}summary{cursor:pointer;color:var(--mute);min-height:40px;display:flex;align-items:center}
pre{white-space:pre-wrap;overflow-wrap:anywhere;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:12px;max-height:420px;overflow:auto;font-size:12.5px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
</head>
<body>
<div class="wrap">
<header>
  <div><h1>Swiggy or Zomato?</h1><div class="muted small" id="addrline">Same cart, both apps, best coupon.</div></div>
  <div class="conn" id="conn"></div>
</header>
<form class="search" id="sf"><input id="q" type="search" placeholder="Restaurant or dish, e.g. Reddy's Kitchen" autocomplete="off" enterkeyhint="search" aria-label="Search restaurants or dishes"><button class="btn pri" type="submit">Search</button></form>
<div class="chips" id="recent"></div>
<div class="grid">
  <section id="main" aria-live="polite"></section>
  <aside class="side" id="side"></aside>
</div>
<div class="bar" id="bar" hidden></div>
<p class="note">Prices come from your own Swiggy and Zomato accounts. Comparing replaces the cart in each app’s Claude connection; nothing is ordered until you tap Place order. Order here pays by UPI or cash; for card and bank offers, use Open in.</p>
<details id="dbg"><summary>Raw data (for fixing problems)</summary>
<button class="btn" id="cpdbg" type="button">Copy raw data</button>
<pre id="dbgp">Nothing yet.</pre></details>
</div>

<script>
{
const S="__SWIGGY_SERVER__",Z="__ZOMATO_SERVER__";
const A={s:'',z:'',sl:'',zl:''};
try{const sv=JSON.parse(localStorage.getItem('plate.addr')||'null');if(sv&&sv.s&&sv.z)Object.assign(A,sv)}catch(e){}
const st={q:'',res:[],busy:false,serr:{},r:null,vis:[],cart:[],cr:null,cmp:null,log:[],avail:{},recent:[],noMcp:false};
let mcp=null;
const byId=id=>document.getElementById(id);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const num=v=>{if(v==null||v==='')return null;if(typeof v==='number')return v;const m=String(v).replace(/,/g,'').match(/-?\d+(\.\d+)?/);return m?+m[0]:null};
const rs=v=>v==null?'—':'₹'+(Math.round(v*100)/100).toLocaleString('en-IN',{maximumFractionDigits:2});
const norm=s=>String(s||'').toLowerCase().replace(/['’`]/g,'').replace(/&/g,' and ').replace(/[^a-z0-9 ]/g,' ').replace(/\b(the|restaurant|restaurants|hotel|and|s)\b/g,' ').replace(/\s+/g,' ').trim();
function sim(a,b){a=norm(a);b=norm(b);if(!a||!b)return 0;if(a===b)return 1;const X=new Set(a.split(' ')),Y=new Set(b.split(' '));let i=0;X.forEach(x=>{if(Y.has(x))i++});let j=i/(X.size+Y.size-i);if(a.includes(b)||b.includes(a))j=Math.max(j,.75);return j}
const T=p=>typeof p==='string'?p:'';
const pick=(o,...ks)=>{for(const k of ks){if(o&&o[k]!=null&&o[k]!=='')return o[k]}};
function arrays(o,d=0,out=[]){if(!o||d>7)return out;if(Array.isArray(o)){if(o.length&&o[0]&&typeof o[0]==='object')out.push(o);for(const x of o)arrays(x,d+1,out)}else if(typeof o==='object'){for(const k in o)arrays(o[k],d+1,out)}return out}
function J(p){if(p&&typeof p==='object')return p;const s=T(p);if(!s)return p;try{return JSON.parse(s)}catch(e){}const i=s.indexOf('{'),k=s.lastIndexOf('}');if(i>=0&&k>i){try{return JSON.parse(s.slice(i,k+1))}catch(e){}}return p}
function deep(o,key,d=0){if(!o||typeof o!=='object'||d>8)return null;if(!Array.isArray(o)&&key in o)return o;for(const k in o){const r=deep(o[k],key,d+1);if(r)return r}return null}
const clean=n=>String(n||'').replace(/\s*\(Ad\)\s*$/i,'').trim();
function flat(o,p='',out=[],d=0){if(o==null||d>7)return out;if(typeof o!=='object'){out.push([p,o]);return out}for(const k in o)flat(o[k],p+'.'+k,out,d+1);return out}

function why(e,srv){const c=e&&e.code,n=srv===S?'Swiggy':'Zomato';
  if(c==='server_not_connected'||c==='server_not_found')return n+" isn't connected. In Claude, open Customize → Plugins → Plate Compare → Connectors and connect it. Then say \"set up food compare\" in a chat and reload this page.";
  if(c==='needs_reauth')return n+' needs you to sign in again: in Claude, open Customize → Connectors and reconnect '+n+'.';
  if(c==='not_in_manifest'||c==='consent_required')return n+" isn't allowed for this page. Allow it when Claude asks, then try again.";
  if(c==='approval_required')return n+' needs your approval. Tap again and choose Allow.';
  if(c==='selection_required')return 'Choose which '+n+' connection to use in the prompt Claude shows.';
  if(c==='skipped')return n+' is off for now. Tap Change at the top to add it back.';
  if(c==='timeout')return n+" didn't answer in time. Try again in a moment.";
  if(c==='rate_limited')return n+' is limiting requests from your account right now. Wait 15 to 30 minutes, then try again.';
  if(c==='upstream_error'&&e&&e.retryable)return n+" didn't answer, or is waiting for your OK. Tap Try again, and tap Allow if Claude asks.";
  if(c==='server_unavailable'||c==='rate_limited'||c==='upstream_error')return n+" didn't answer ("+c+"). Try again in a moment.";
  if(c==='tool_error')return n+': '+String((e&&e.message)||'the request failed').slice(0,180);
  if(c==='not_granted'||c==='capability_disabled'||c==='capability_removed')return "This view can't reach your connectors. Open the page on claude.ai or in the Claude app.";
  return n+': something went wrong ('+(c||'unknown')+').'}

/* raw-data log: keep the answers as they came, and turn them into text only while the panel is open */
function log(srv,tool,input,out){st.log.unshift({t:new Date().toLocaleTimeString(),srv,tool,input,out});if(st.log.length>10)st.log.length=10;if(byId('dbg').open)showLog()}
function showLog(){byId('dbgp').textContent=st.log.length?st.log.map(x=>{if(x.txt==null){let o;try{o=typeof x.out==='string'?x.out:JSON.stringify(x.out,null,1)||''}catch(e){o=String(x.out)}x.txt='['+x.t+'] '+x.srv+' · '+x.tool+'\nIN  '+JSON.stringify(x.input)+'\nOUT '+o.slice(0,5000)}return x.txt}).join('\n\n'):'Nothing yet.'}

/* reuse recent answers: Claude keeps them for this page, so repeat searches and menus open instantly */
const MIN=60000,HR=60*MIN,DAY=24*HR,keep=(stale,life)=>({cache:{staleTime:stale,gcTime:Math.max(stale,life)}});
const C_ADDR=keep(DAY,DAY),C_HIST=keep(6*HR,DAY),C_FIND=keep(10*MIN,HR),C_MENU=keep(30*MIN,2*HR),FRESH={cache:false};
const OFF=srv=>(srv===S?A.s:A.z)==='none',NOWAIT=['place_food_order','checkout_cart'],ADDR=['get_addresses','get_saved_addresses_for_user'];
const READ=['get_addresses','get_saved_addresses_for_user','search_restaurants','get_restaurants_for_keyword','search_menu','get_restaurant_menu','get_menu_items_listing','get_restaurant_menu_by_categories','get_food_orders','get_order_history','fetch_food_coupons','get_food_cart','track_food_order','get_order_tracking_info'];
/* how long to wait: lookups 15 s, cart changes and the first (Allow-prompt) address calls 25 s, orders as long as they take */
const waitFor=tool=>NOWAIT.includes(tool)?0:ADDR.includes(tool)||!READ.includes(tool)?25000:15000;
async function call1(srv,tool,input,opts){if(!mcp)throw{code:'not_granted'};
  if(OFF(srv)&&!ADDR.includes(tool))throw{code:'skipped'};
  try{const p=mcp.callTool(srv,tool,input,opts),ms=waitFor(tool);const r=ms?await new Promise((ok,no)=>{const t=setTimeout(()=>no({code:'timeout'}),ms);p.then(v=>{clearTimeout(t);ok(v)},e=>{clearTimeout(t);no(e)})}):await p;
    const raw=r.payload!==undefined?r.payload:r.content;log(srv,tool,input,raw);return J(raw)}
  catch(e){log(srv,tool,input,{error:e&&e.code,message:e&&e.message});throw e}}
async function call(srv,tool,input,opts){try{return await call1(srv,tool,input,opts)}catch(e){if(!(e&&e.retryable&&READ.includes(tool)))throw e;await new Promise(r=>setTimeout(r,Math.min(Math.max(+e.retryAfterMs||1500,500),8000)));return call1(srv,tool,input,opts)}}

/* ---------- parsers: structured payload first, text fallback ---------- */
function swRests(p){
  if(p&&typeof p==='object'){for(const a of arrays(p)){const f=a[0];if(pick(f,'name')&&pick(f,'id','restaurantId'))return a.map(r=>({id:String(pick(r,'restaurantId','id')),name:clean(pick(r,'name')),rating:pick(r,'avgRatingString','avgRating','rating'),votes:pick(r,'totalRatings','totalRatingsString'),km:num(pick(r,'distanceKm','distance')),eta:pick(r,'deliveryTimeRange','etaString','slaString','eta'),open:String(pick(r,'availabilityStatus','status')||'')}))}return[]}
  return T(p).split('\n').filter(l=>/^\s*\d+[.)]\s/.test(l)).map(l=>{const id=(l.match(/(?:restaurantId|ID)\s*[:=]\s*(\d+)/i)||[])[1];if(!id)return null;
    const name=l.replace(/^\s*\d+[.)]\s*/,'').replace(/\*\*/g,'').split(/\s+[-|•–]\s+|\s\(/)[0].trim();
    return{id,name,rating:(l.match(/(\d\.\d)\s*★/)||[])[1],km:num((l.match(/([\d.]+)\s*km/i)||[])[1]),eta:(l.match(/(\d+\s*[-–]\s*\d+\s*min\w*|\d+\s*mins?)/i)||[])[1],open:(l.match(/\b(OPEN|CLOSED|UNAVAILABLE)\b/)||[])[1]||''}}).filter(Boolean)}
function swItems(p){
  if(p&&typeof p==='object'){for(const a of arrays(p)){const f=a[0];if(pick(f,'name')&&pick(f,'id','menu_item_id','itemId')&&pick(f,'price','defaultPrice','finalPrice')!=null)
    return a.map(i=>{let pr=num(pick(i,'finalPrice','price','defaultPrice'));if(pr>=10000)pr/=100;const kind=i.variantsV2?'v2':'v1';const vg=(i.variantsV2&&i.variantsV2.variantGroups)||(i.variants&&i.variants.variantGroups)||[];const variants=[];
      for(const g of vg)for(const v of (g.variations||[])){let vp=num(v.price);if(vp>=10000)vp/=100;variants.push({name:String(v.name),price:vp,group_id:String(g.groupId??g.group_id),variation_id:String(v.id??v.variationId),kind})}
      const bd=[];const rt=pick(i,'avgRating','rating');if(rt)bd.push(rt+'★'+(pick(i,'ratingCount','totalRatings')?' ('+pick(i,'ratingCount','totalRatings')+')':''));if(i.isBestseller||i.bestseller)bd.push('Bestseller');
      return{id:String(pick(i,'menu_item_id','id','itemId')),name:String(i.name),price:pr,rid:String(pick(i,'restaurantId')||''),variants,badges:bd}})}return[]}
  const out=[],seen=new Set();let cur=null,cat='';
  for(const l of T(p).split('\n')){const h=l.match(/^\s*#+\s*(.+?)\s*$/);if(h){cat=h[1];continue}
    const m=l.match(/^\s*(?:\d+\.|-)\s+(.+?)\s+-\s+₹\s?([\d,.]+)(.*)$/);
    if(m){const id=(m[3].match(/\(ID:\s*(\d+)\)/)||[])[1],rt=m[3].match(/([\d.]+)★\s*\((\d+)\)/),bd=rt?[rt[1]+'★ ('+rt[2]+')']:[];if(/Bestseller/i.test(m[3]))bd.push('Bestseller');
      cur={id,name:m[1].replace(/\*\*/g,'').replace(/\s+/g,' ').trim(),price:num(m[2]),rid:(m[3].match(/restaurantId:\s*(\d+)/)||[])[1]||'',variants:[],badges:bd,more:/has variants/i.test(m[3]),cats:cat&&!/recommended|eatright/i.test(cat)?[cat]:[]};
      if(id&&!seen.has(id)){seen.add(id);out.push(cur)}else if(id){const o=out.find(x=>x.id===id);if(o&&!o.cats.length&&cur.cats.length)o.cats=cur.cats;cur=null}else cur=null;continue}
    if(cur&&/variant/i.test(l)){const kind=/variantsV2/i.test(l)?'v2':'?';for(const v of l.matchAll(/([^,\[\]:]+?)\s+₹\s?([\d,.]+)\s*\(group:\s*(\d+),\s*var:\s*(\d+)\)/g))cur.variants.push({name:v[1].trim(),price:num(v[2]),group_id:v[3],variation_id:v[4],kind})}}
  return out}
function swCart(p){
  if(p&&typeof p==='object'){const f=flat(p),get=re=>{for(const[k,v]of f)if(re.test(k)&&num(v)!=null)return num(v);return null};
    const c={item:get(/item_?total|itemtotal|subtotal/i),taxes:get(/tax/i),deliv:get(/delivery_?(fee|charge)/i),toPay:get(/to_?pay|grand_?total|total_?payable|net_?total|final_?amount/i),coupon:null,code:null};
    for(const[k,v]of f){if(/coupon.*(discount|amount|saving)/i.test(k)&&num(v))c.coupon=Math.abs(num(v));if(/coupon.*(code|name)/i.test(k)&&typeof v==='string'&&v)c.code=v}
    if(!c.coupon)c.code=null; /* a suggested coupon with no discount isn't applied */
    if(c.toPay!=null&&c.toPay>=100000)c.toPay/=100;return c}
  const t=T(p),g=re=>t.match(re);const cp=g(/Coupon\s*\(([^)]+)\)\s*:\s*-?\s*₹\s?([\d,.]+)/i),dl=g(/Delivery[^:\n]*:\s*(FREE|₹\s?[\d,.]+)/i);
  return{item:num((g(/Item total:\s*₹\s?([\d,.]+)/i)||[])[1]),taxes:num((g(/Taxes\s*(?:&|and)\s*charges:\s*₹\s?([\d,.]+)/i)||[])[1]),deliv:dl?(/FREE/i.test(dl[1])?0:num(dl[1])):null,toPay:num((g(/TO PAY:\s*₹\s?([\d,.]+)/i)||[])[1]),coupon:cp?num(cp[2]):null,code:cp?cp[1]:null}}
function swCoupons(p){
  if(p&&typeof p==='object'){for(const a of arrays(p)){const f=a[0];if(pick(f,'couponCode','code'))return a.map(c=>({code:String(pick(c,'couponCode','displayCode','name','code')),alt:String(pick(c,'code')||''),save:num(pick(c,'discountAmount','discount','savings','saving')),ok:c.applicable===true||c.isApplicable===true||/^applicable/i.test(String(pick(c,'status')||''))}))}return[]}
  return T(p).split('\n').map(l=>{const m=l.match(/^\s*-\s+([A-Z0-9_]+)\s*\[([^\]]*)\]\s*-?\s*(.*)$/);if(!m)return null;
    return{code:m[1],alt:(m[3].match(/\(code:\s*([^)]+)\)/)||[])[1]||'',ok:/APPLICABLE/i.test(m[2])&&!/NOT/i.test(m[2]),save:num((m[3].match(/₹\s?([\d,.]+)/)||[])[1])}}).filter(Boolean)}
function swHist(p){if(p&&typeof p==='object'){for(const a of arrays(p)){const n=pick(a[0],'restaurantName','restaurant_name');if(n)return a.map(o=>String(pick(o,'restaurantName','restaurant_name')||''))}return[]}
  return T(p).split('\n').map(l=>(l.match(/^\s*\d+\.\s+Order\s+\d+\s+-\s+(.+?)\s+\|/)||[])[1]).filter(Boolean)}
const txt=v=>v&&typeof v==='object'?Object.values(v).filter(x=>typeof x==='string'&&x.length<120).join(', '):String(v||'');
function swAddrs(p){if(p&&typeof p==='object'){for(const a of arrays(p)){const f=a[0];if(pick(f,'id','addressId')&&pick(f,'address','annotation','label','displayAddress','addressLine'))return a.map(x=>({id:String(pick(x,'addressId','id')),label:txt(pick(x,'annotation','label','tag')),text:txt(pick(x,'displayAddress','address','addressLine','area'))}))}return[]}
  return T(p).split('\n').map(l=>{const m=l.match(/^\s*\d+\.\s*\[([^\]]+)\]\s*(.*?)\s*\(ID:\s*([^)\s]+)\)\s*$/);return m?{id:m[3],label:m[1],text:m[2].replace(/^[^:]{0,40}:\s*/,'')}:null}).filter(Boolean)}
function zoAddrs(p){const o=deep(p,'addresses');return((o&&o.addresses)||[]).map(x=>({id:String(x.address_id),label:String(x.label||''),text:String(x.location_name||'')}))}
function zoRests(p){const o=deep(p,'results');return((o&&o.results)||[]).map(r=>({id:String(r.res_id),name:String(r.name||''),rating:r.rating,votes:r.votes,km:num(r.distance),eta:r.eta,offer:r.res_offer||'',ok:!/unserv/i.test(r.serviceability_status||'')}))}
function zoBadges(i){const b=[],t=i.item_tags||[];if(t.includes('high-repeat'))b.push('Often reordered');else if(i.is_popular)b.push('Popular');if(i.por_text)b.push(String(i.por_text));return b}
function zoVars(i){return(i.variants||[]).map(v=>({vid:v.variant_id,name:Object.values(v.property_values||{}).join(' / '),price:num(v.price)}))}
function zoListing(p){const d=deep(p,'item_mappings')||{},pm={};for(const i of (d.partial_menu||[]))pm[i.variant_id]=i;
  return(d.item_mappings||[]).map(m=>{const i=pm[m.variant_id];return{name:String(m.item_name||''),cats:m.categories||[],vid:m.variant_id,more:!!m.has_more_variants,price:i?num(i.price):null,variants:i&&i.variants?zoVars(i):null,badges:i?zoBadges(i):[]}})}
function zoCatItems(p){const out=[],seen=new Set();for(const a of arrays(p)){const f=a[0];if(f&&pick(f,'name')&&(f.variant_id||f.item_id)&&('price' in f)){for(const i of a){if(!i||seen.has(i.item_id||i.variant_id))continue;seen.add(i.item_id||i.variant_id);
    out.push({name:String(i.name),price:num(i.price),vid:i.variant_id,variants:zoVars(i),badges:zoBadges(i),stock:i.in_stock!==false})}}}return out}
function zoCart(p){const c=deep(p,'final_amount')||{},bc=(c.charge_breakdown&&c.charge_breakdown.base_charges)||[],d=bc.find(x=>/DELIVERY/i.test(x.charge_type||''));
  const dAmt=d?num(d.amount)||0:0,dOff=d?num(d.discount)||0:0,item=num(c.item_total),fin=num(c.final_amount),promo=num(c.promo_discount_amount)||0;
  return{item,toPay:fin,coupon:promo||null,code:c.promo_code||null,deliv:dAmt-dOff,waived:dOff,fees:fin!=null&&item!=null?fin-item+promo-(dAmt-dOff):null,link:String(c.shareable_link||''),cart_id:c.cart_id||null}}
function ordInfo(p){const o=J(p),f=flat(o),s=typeof o==='string'?o:JSON.stringify(o||'');const urls=[...new Set((s.match(/https:\/\/[^\s"'<>)\]\\]+/g)||[]))].filter(u=>!/\.(png|jpe?g|webp|gif)(\?|$)/i.test(u));
  let qr=(f.find(([k,v])=>typeof v==='string'&&/^data:image\/(png|jpe?g|gif|webp);/.test(v))||[])[1]||'';
  let id=null;for(const[k,v]of f)if(/order_?id$/i.test(k)&&v){id=String(v);break}if(!id){const m=s.match(/order(?:\s*id)?[^\d\n]{0,12}(\d{8,})/i);if(m)id=m[1]}
  return{link:urls.find(u=>/pay|upi|checkout|payment/i.test(u))||'',track:urls.find(u=>/track/i.test(u))||'',qr,id,text:typeof o==='string'?o.slice(0,500):''}}
function trackText(p){const o=J(p);if(typeof o==='string')return o.split('\n').map(x=>x.trim()).filter(x=>x&&!/widget|do not repeat|call /i.test(x)).slice(0,5).join('\n');
  const it=deep(o,'order_status');if(it)return[it.restaurant_name,it.order_status,it.edt?'ETA '+it.edt+' min':'',it.rider&&it.rider.name?'Rider: '+it.rider.name:'',it.is_order_paid===false?'Payment pending':''].filter(Boolean).join(' · ');
  const f=flat(o).filter(([k,v])=>/status|eta|message|restaurant|deliver/i.test(k)&&(typeof v==='string'||typeof v==='number')).slice(0,6);return f.map(([k,v])=>String(v)).join(' · ')||'No active order found.'}
function zoHist(p){const o=deep(p,'order_history_items');return((o&&o.order_history_items)||[]).map(o=>String(o.res_name||''))}

/* ---------- actions ---------- */
function pair(sr,zr){const used=new Set(),out=[];
  for(const s of sr){let bi=-1,bv=0;zr.forEach((z,i)=>{if(used.has(i))return;const v=sim(s.name,z.name);if(v>bv){bv=v;bi=i}});if(bi>=0&&bv>=.75){used.add(bi);out.push({name:s.name,s,z:zr[bi]})}else out.push({name:s.name,s,z:null})}
  zr.forEach((z,i)=>{if(!used.has(i))out.push({name:z.name,s:null,z})});return out.sort((a,b)=>(!!b.s+!!b.z)-(!!a.s+!!a.z))}
async function search(q){q=(q||'').trim();if(!q)return;if(!A.s||!A.z){loadAddrs();return}byId('q').value=q;st.q=q;st.r=null;st.res=[];st.serr={};st.busy=true;renderMain();renderChips();
  const[a,b]=await Promise.allSettled([call(S,'search_restaurants',{query:q,addressId:A.s},C_FIND),call(Z,'get_restaurants_for_keyword',{address_id:A.z,keyword:q,page_size:10},C_FIND)]);
  if(st.q!==q)return;
  if(a.status==='rejected')st.serr.s=why(a.reason,S);if(b.status==='rejected')st.serr.z=why(b.reason,Z);
  st.res=pair(a.status==='fulfilled'?swRests(a.value):[],b.status==='fulfilled'?zoRests(b.value):[]);st.busy=false;renderMain()}
async function openRest(i){const x=st.res[i];if(!x)return;st.r={name:x.name,s:x.s,z:x.z,zmap:null,cat:null,catItems:null,dq:'',sItems:null,err:{},loading:true};renderMain();window.scrollTo(0,0);
  const r=st.r;
  if(r.z){try{r.zmap=zoListing(await call(Z,'get_menu_items_listing',{res_id:+r.z.id,address_id:A.z},C_MENU));if(!r.zmap.length){r.zmap=null;r.err.z="Couldn't read Zomato's menu for this restaurant. Open “Raw data” at the bottom, copy it and send it to Claude."}}catch(e){r.err.z=why(e,Z)}}
  if(!r.zmap&&r.s){try{r.sItems=swItems(await call(S,'get_restaurant_menu',{restaurantId:r.s.id,addressId:A.s,page:1,pageSize:8},C_MENU))}catch(e){r.err.s=why(e,S)}}
  r.loading=false;if(st.r===r)renderMain()}
async function dishSearch(q){const r=st.r;if(!r)return;r.dq=(q||'').trim();r.cat=null;
  if(!r.zmap&&r.s&&r.dq){r.loading=true;renderMain();try{r.sItems=swItems(await call(S,'search_menu',{query:r.dq,addressId:A.s,restaurantIdOfAddedItem:r.s.id},C_MENU)).filter(x=>!x.rid||x.rid===r.s.id)}catch(e){r.err.s=why(e,S)}r.loading=false}if(st.r===r)renderMain()}
async function loadCat(c){const r=st.r;if(!r||!r.z)return;r.cat=c;r.catItems=null;renderMain();
  try{r.catItems=zoCatItems(await call(Z,'get_restaurant_menu_by_categories',{res_id:+r.z.id,categories:[c],address_id:A.z},C_MENU))}catch(e){r.err.z=why(e,Z);r.catItems=[]}if(st.r===r)renderMain()}
function startCart(r){if(!st.cr||st.cr.key!==(r.s?.id||'')+'|'+(r.z?.id||'')){st.cart=[];st.cmp=null;st.cr={key:(r.s?.id||'')+'|'+(r.z?.id||''),name:r.name,s:r.s,z:r.z,zmap:r.zmap}}}
function addZ(it,vid,vname,price){const r=st.r;startCart(r);st.cmp=null;const key='z'+vid,ex=st.cart.find(c=>c.key===key);if(ex){ex.qty++;renderCart();return}
  const c={key,base:it.name,name:it.name+(vname?' ('+vname+')':''),vname,qty:1,z:{vid,price,name:it.name+(vname?' ('+vname+')':'')},s:null,sAlt:[],sState:r.s?'matching':'none'};st.cart.push(c);renderCart();if(r.s)matchS(c)}
function addS(x,v){const r=st.r;startCart(r);st.cmp=null;const key='s'+x.id+(v?'-'+v.variation_id:''),ex=st.cart.find(c=>c.key===key);if(ex){ex.qty++;renderCart();return}
  const nm=x.name+(v?' ('+v.name+')':'');const c={key,base:x.name,name:nm,vname:v?v.name:'',qty:1,s:{id:x.id,name:nm,price:v?v.price:x.price,v},sAlt:[x],sState:'ok',z:null,zState:'none'};
  if(r.zmap){const m=r.zmap.map(z=>({z,v:sim(x.name,z.name)})).sort((a,b)=>b.v-a.v)[0];if(m&&m.v>=.6&&!m.z.more)c.z={vid:m.z.vid,price:m.z.price,name:m.z.name};c.zState=c.z?'ok':'nomatch'}
  st.cart.push(c);renderCart()}
function pickVar(x,vname){let v=null;const k=s=>String(s||'').toLowerCase().replace(/[^a-z]/g,'').slice(0,3);if(x.variants&&x.variants.length)v=x.variants.find(y=>vname&&(sim(y.name,vname)>=.5||k(y.name)===k(vname)))||x.variants[0];return{id:x.id,name:x.name+(v?' ('+v.name+')':''),price:v?v.price:x.price,v}}
async function matchS(c){const cr=st.cr;try{const items=swItems(await call(S,'search_menu',{query:c.base,addressId:A.s,restaurantIdOfAddedItem:cr.s.id},C_MENU)).filter(x=>!x.rid||x.rid===cr.s.id);
    const sc=items.map(x=>({x,v:sim(c.base,x.name)})).sort((a,b)=>b.v-a.v);c.sAlt=sc.slice(0,8).map(s=>s.x);if(sc[0]&&sc[0].v>=.6)c.s=pickVar(sc[0].x,c.vname);c.sState=c.s?'ok':'nomatch'}
  catch(e){c.sState='err';c.sErr=why(e,S)}renderCart()}
async function swPrice(cr){const items=st.cart.filter(c=>c.s);
  const mk=k=>items.map(c=>{const o={menu_item_id:c.s.id,quantity:c.qty};if(c.s.v){const vv=[{group_id:c.s.v.group_id,variation_id:c.s.v.variation_id}];if(k==='v1')o.variants=vv;else o.variantsV2=vv}return o});
  const pref=items.some(c=>c.s.v&&c.s.v.kind==='v1')?'v1':'v2',base={restaurantId:cr.s.id,restaurantName:cr.name,addressId:A.s};
  let cart;try{cart=await call(S,'update_food_cart',{...base,cartItems:mk(pref)})}catch(e){if(e&&e.code==='tool_error'&&items.some(c=>c.s.v))cart=await call(S,'update_food_cart',{...base,cartItems:mk(pref==='v1'?'v2':'v1')});else throw e}
  let coupons=[];try{coupons=swCoupons(await call(S,'fetch_food_coupons',{restaurantId:cr.s.id,addressId:A.s},FRESH))}catch(e){}
  const best=coupons.filter(c=>c.ok).sort((a,b)=>(b.save||0)-(a.save||0))[0];let applied=null;
  if(best)for(const code of [best.code,best.alt].filter(Boolean)){try{cart=await call(S,'apply_food_coupon',{couponCode:code,addressId:A.s});applied=best;break}catch(e){}}
  /* updating the cart and applying a coupon both answer with the new bill; read the cart again only if that bill can't be read */
  let bill=swCart(cart);
  if(bill.toPay==null||(applied&&!bill.coupon))bill=swCart(await call(S,'get_food_cart',{addressId:A.s,restaurantName:cr.name},FRESH));
  return{...bill,code:bill.code||(applied&&applied.code)||null,coupon:bill.coupon??(applied?applied.save:null),fees:bill.taxes,missing:st.cart.filter(c=>!c.s).map(c=>c.name),link:'https://www.swiggy.com/menu/'+encodeURIComponent(cr.s.id)}}
async function zoPrice(cr){const items=st.cart.filter(c=>c.z);
  const p=await call(Z,'create_cart',{res_id:+cr.z.id,items:items.map(c=>({variant_id:c.z.vid,quantity:c.qty})),address_id:A.z,payment_type:'upi'});
  return{...zoCart(p),missing:st.cart.filter(c=>!c.z).map(c=>c.name)}}
async function compare(){const cr=st.cr;if(!cr||!st.cart.length)return;const cmp=st.cmp={busy:true};renderCart();
  const jobs=[];
  if(cr.s&&st.cart.some(c=>c.s))jobs.push(swPrice(cr).then(v=>{cmp.s=v},e=>{cmp.es=why(e,S)}));
  if(cr.z&&st.cart.some(c=>c.z))jobs.push(zoPrice(cr).then(v=>{cmp.z=v},e=>{cmp.ez=why(e,Z)}));
  await Promise.all(jobs);cmp.busy=false;if(st.cmp!==cmp)return;renderCart();if(innerWidth<900)byId('side').scrollIntoView({behavior:'smooth'})}
function orderStart(app){const b=app==='s'?st.cmp&&st.cmp.s:st.cmp&&st.cmp.z;if(!b)return;stopTrack();st.ord={app,step:'confirm',pay:'upi',res:null,err:'',track:''};renderCart();setTimeout(()=>{const e=byId('ord');e&&e.scrollIntoView({behavior:'smooth',block:'center'})},50)}
async function place(){const o=st.ord;if(!o||o.step!=='confirm')return;const srv=o.app==='s'?S:Z;o.step='placing';o.err='';renderCart();
  try{const p=o.app==='s'?await call(S,'place_food_order',o.pay==='upi'?{addressId:A.s,paymentMethod:'UPI',generateUPIQR:true}:{addressId:A.s,paymentMethod:'Cash'})
      :await call(Z,'checkout_cart',{cart_id:st.cmp.z.cart_id,payment_method_type:o.pay==='upi'?'upi':'cash_on_delivery'});
    o.res=ordInfo(p);o.step='placed';startTrack(o)}
  catch(e){const c=e&&e.code;
    if(['server_unavailable','upstream_error','cancelled','response_too_large'].includes(c)){o.step='unknown';o.err='We couldn’t confirm whether the order went through. Checking your active orders now. Don’t place it again until this shows.';checkActive(o)}
    else{o.step='confirm';o.err=why(e,srv)+' The order was not placed.'}}
  renderCart()}
let unwatch=null;
function stopTrack(){if(unwatch){try{unwatch()}catch(e){}unwatch=null}}
function startTrack(o){stopTrack();if(!mcp||!mcp.watchTool)return;const srv=o.app==='s'?S:Z,id=o.res&&o.res.id;
  const [tool,input]=o.app==='s'?['track_food_order',id?{orderId:id}:{}]:['get_order_tracking_info',id?{order_id:id}:{}];
  try{unwatch=mcp.watchTool(srv,tool,input,ev=>{if(ev.type==='data'){const p=ev.result&&(ev.result.payload!==undefined?ev.result.payload:ev.result.content);log(srv,tool,input,p);o.track=trackText(p);o.trackAt=new Date().toLocaleTimeString()}else{o.track=why(ev.error,srv)}renderCart()},{refetchInterval:60000})}catch(e){}}
async function checkActive(o){const srv=o.app==='s'?S:Z;try{o.track=trackText(o.app==='s'?await call(S,'track_food_order',{},FRESH):await call(Z,'get_order_tracking_info',{},FRESH));o.trackAt=new Date().toLocaleTimeString()}catch(e){o.track=why(e,srv)}renderCart()}
async function loadAddrs(fresh){st.ad={busy:true};renderMain();
  const o=fresh?{cache:{...C_ADDR.cache,refresh:true}}:C_ADDR;
  /* one app at a time, so Claude's Allow prompts don't collide */
  const one=p=>p.then(value=>({status:'fulfilled',value}),reason=>({status:'rejected',reason}));
  const b=await one(call(Z,'get_saved_addresses_for_user',{},o));const a=await one(call(S,'get_addresses',{page:1,pageSize:10},o));
  let sa=a.status==='fulfilled'?swAddrs(a.value):[];
  if(a.status==='fulfilled'&&/page 1 of [2-9]|"hasMore":\s*true/i.test(typeof a.value==='string'?a.value:JSON.stringify(a.value))){try{sa=sa.concat(swAddrs(await call(S,'get_addresses',{page:2,pageSize:10},o)))}catch(e){}}
  const za=b.status==='fulfilled'?zoAddrs(b.value):[];
  /* keep the current choice; otherwise pick the Swiggy and Zomato addresses that read most alike */
  let si=sa.findIndex(x=>x.id===A.s),zi=za.findIndex(x=>x.id===A.z);
  if(si<0||zi<0){let best=-1;sa.forEach((s,i)=>za.forEach((z,j)=>{const v=sim(s.text,z.text);if(v>best){best=v;si=i;zi=j}}));if(si<0)si=0;if(zi<0)zi=0}
  st.ad={s:sa,z:za,si,zi,es:a.status==='rejected'?why(a.reason,S):(!sa.length?"Couldn't read your Swiggy addresses. Add one in the Swiggy app, or copy Raw data below and send it to Claude.":''),ez:b.status==='rejected'?why(b.reason,Z):(!za.length?"Couldn't read your Zomato addresses. Add one in the Zomato app first.":'')};renderMain()}
function saveAddr(){const ad=st.ad;if(!ad)return;const s=ad.s[ad.si],z=ad.z[ad.zi];if(!s&&!z)return;
  Object.assign(A,{s:s?s.id:'none',z:z?z.id:'none',sl:s?(s.label?s.label+' · ':'')+s.text:'',zl:z?(z.label?z.label+' · ':'')+z.text:''});try{localStorage.setItem('plate.addr',JSON.stringify(A))}catch(e){}
  st.ad=null;st.res=[];st.r=null;st.cart=[];st.cr=null;st.cmp=null;st.ord=null;renderAll();loadRecent()}
function addrHtml(){const ad=st.ad;if(!ad||ad.busy)return'<div class="card empty">Loading your saved addresses from Swiggy and Zomato…</div>';
  const opt=(l,sel)=>l.map((x,i)=>'<option value="'+i+'"'+(i===sel?' selected':'')+'>'+esc((x.text||'').slice(0,80)+(x.label?' ('+x.label+')':''))+'</option>').join('');
  return'<div class="card cart"><h2>Where should we deliver?</h2><p class="muted small">Check both are the same place. Saved in this browser only.</p>'+
    '<label class="fld"><span class="tag sw">Swiggy address</span><select id="adS">'+opt(ad.s,ad.si)+'</select></label>'+(ad.es?'<p class="err">'+esc(ad.es)+'</p>':'')+
    '<label class="fld"><span class="tag zo">Zomato address</span><select id="adZ">'+opt(ad.z,ad.zi)+'</select></label>'+(ad.ez?'<p class="err">'+esc(ad.ez)+'</p>':'')+
    '<div class="acts" style="margin-top:12px">'+(ad.s.length||ad.z.length?'<button class="btn pri" type="button" data-act="saveaddr">'+(ad.s.length&&ad.z.length?'Use these addresses':ad.s.length?'Continue with Swiggy only':'Continue with Zomato only')+'</button>':'')+'<button class="btn" type="button" data-act="reloadaddr">Reload</button>'+(A.s?'<button class="btn" type="button" data-act="canceladdr">Cancel</button>':'')+'</div></div>'}
async function loadRecent(){const[a,b]=await Promise.allSettled([call(Z,'get_order_history',{address_id:A.z},C_HIST),call(S,'get_food_orders',{addressId:A.s,orderCount:10},C_HIST)]);
  const cnt={};for(const n of [...(b.status==='fulfilled'?swHist(b.value):[]),...(a.status==='fulfilled'?zoHist(a.value):[])]){const k=norm(n);if(!k)continue;cnt[k]=cnt[k]||{n,c:0};cnt[k].c++}
  st.recent=Object.values(cnt).sort((x,y)=>y.c-x.c).slice(0,10).map(x=>x.n);renderChips()}

/* ---------- rendering: each part redraws on its own ---------- */
function renderChips(){byId('recent').innerHTML=st.recent.length?'<span class="lab">Order again</span>'+st.recent.map(n=>'<button class="chip'+(st.q===n?' on':'')+'" type="button" data-act="q" data-v="'+esc(n)+'">'+esc(n)+'</button>').join(''):''}
function connHtml(){if(st.noMcp)return'';const one=(k,cls,n)=>{const a=st.avail[k];if(a==null||a==='connected'||a==='unknown')return'';return'<span class="tag '+cls+'">'+n+' · '+(a==='needs_reauth'?'reconnect':'not connected')+'</span>'};return one(S,'sw','Swiggy')+one(Z,'zo','Zomato')}
function resultsHtml(){
  if(st.noMcp)return'<div class="card empty">This page needs your Swiggy and Zomato connections. Open it on claude.ai or in the Claude app, with both connected (Customize → Plugins → Plate Compare → Connectors).</div>';
  const errs=(st.serr.s?'<p class="err">'+esc(st.serr.s)+'</p>':'')+(st.serr.z?'<p class="err">'+esc(st.serr.z)+'</p>':'');
  if(st.busy)return'<div class="card empty">Searching Swiggy and Zomato for “'+esc(st.q)+'”…</div>';
  if(!st.q)return'<div class="card empty">Search a restaurant or dish, or tap one you ordered from before.</div>';
  if(!st.res.length)return errs+'<div class="card empty">Nothing found for “'+esc(st.q)+'”. Try the restaurant’s exact name.</div>';
  return errs+'<div class="head"><h2>Results for “'+esc(st.q)+'”</h2><span class="muted small">'+st.res.filter(x=>x.s&&x.z).length+' on both apps</span></div><ul class="list card">'+st.res.map((x,i)=>{const s=x.s,z=x.z;
    return'<li class="row"><div><h3>'+esc(x.name)+'</h3><div class="meta">'+
      (s?'<span class="tag sw">Swiggy'+(s.rating?' '+esc(s.rating)+'★':'')+(s.km!=null?' · '+esc(s.km)+' km':'')+(s.eta?' · '+esc(s.eta):'')+(s.open&&!/open/i.test(s.open)?' · '+esc(s.open.toLowerCase()):'')+'</span>':'<span>Not on Swiggy</span>')+
      (z?'<span class="tag zo">Zomato'+(z.rating?' '+esc(z.rating)+'★':'')+(z.km!=null?' · '+esc(z.km)+' km':'')+(z.eta?' · '+esc(z.eta):'')+(z.ok?'':' · not delivering')+'</span>':'<span>Not on Zomato</span>')+
      '</div>'+(z&&z.offer?'<div class="meta">Zomato: '+esc(z.offer)+'</div>':'')+'</div><button class="btn'+(s&&z?' pri':'')+'" type="button" data-act="open" data-i="'+i+'">'+(s&&z?'Compare':'Open')+'</button></li>'}).join('')+'</ul>'}
function itemRow(it,i){const pr=it.price!=null?rs(it.price):'';
  const sel=it.variants&&it.variants.length>1?'<select data-vsel="'+i+'" aria-label="Size">'+it.variants.map((v,j)=>'<option value="'+j+'">'+esc(v.name)+(v.price!=null?' · '+esc(rs(v.price)):'')+'</option>').join('')+'</select>':'';
  const btn=it.more&&!(it.variants&&it.variants.length)?'<button class="btn" type="button" data-act="sizes" data-i="'+i+'">Sizes</button>':'<button class="btn pri" type="button" data-act="add" data-i="'+i+'">Add</button>';
  const bd=(it.badges||[]).map(b=>'<span class="bdg">'+esc(b)+'</span>').join('');
  const cat=it.cats&&it.cats.find(c=>!/recommended|your orders/i.test(c));
  return'<li class="row"><div><h3>'+esc(it.name)+'</h3><div class="meta"><span class="price">'+(pr||'price shown at compare')+'</span>'+(cat?'<span>'+esc(cat)+'</span>':'')+(it.stock===false?'<span>out of stock</span>':'')+'</div>'+(bd?'<div class="bdgs">'+bd+'</div>':'')+'</div><div class="ctl">'+sel+btn+'</div></li>'}
function restHtml(){const r=st.r;
  let items=[],title='';
  if(r.cat&&r.catItems){items=r.catItems.map(x=>({...x,src:'z'}));title=r.cat}
  else if(r.zmap){const q=norm(r.dq);let l=q?r.zmap.filter(m=>norm(m.name).includes(q)):r.zmap.filter(m=>m.cats.some(c=>/your orders|recommended|best/i.test(c)));if(!q&&!l.length)l=r.zmap;items=l.slice(0,40).map(x=>({...x,src:'zl'}));title=q?'Matches for “'+r.dq+'”':'Popular and your past orders'}
  else if(r.sItems){items=r.sItems.map(x=>({...x,src:'s'}));title=r.dq?'Matches for “'+r.dq+'”':'Menu'}
  st.vis=items;
  const cats=r.zmap?[...new Set(r.zmap.flatMap(m=>m.cats))].filter(c=>!/recommended|your orders/i.test(c)).slice(0,18):[];
  return'<div class="head"><button class="btn" type="button" data-act="back">← Results</button><span class="muted small">'+(r.s&&r.z?'On both apps':r.s?'Only on Swiggy':'Only on Zomato')+'</span></div>'+
    '<h2>'+esc(r.name)+'</h2><div class="meta" style="margin-top:6px">'+(r.s?'<span class="tag sw">Swiggy'+(r.s.km!=null?' · '+esc(r.s.km)+' km':'')+'</span>':'')+(r.z?'<span class="tag zo">Zomato'+(r.z.offer?' · '+esc(r.z.offer):'')+'</span>':'')+'</div>'+
    (r.err.z?'<p class="err">'+esc(r.err.z)+'</p>':'')+(r.err.s?'<p class="err">'+esc(r.err.s)+'</p>':'')+
    '<form class="dsearch" id="df"><input id="dq" type="search" value="'+esc(r.dq)+'" placeholder="Search dishes in '+esc(r.name)+'" aria-label="Search dishes"><button class="btn" type="submit">Find</button></form>'+
    (cats.length?'<div class="chips" style="padding-top:0">'+cats.map(c=>'<button class="chip'+(r.cat===c?' on':'')+'" type="button" data-act="cat" data-v="'+esc(c)+'">'+esc(c)+'</button>').join('')+'</div>':'')+
    (r.loading||(r.cat&&!r.catItems)?'<div class="card empty">Loading menu…</div>':items.length?'<div class="head" style="margin-top:12px"><h2 style="font-size:19px">'+esc(title)+'</h2></div><ul class="list card">'+items.map(itemRow).join('')+'</ul>':'<div class="card empty">'+(r.zmap||r.sItems?'No dishes here. Search above or pick a category.':'Search for a dish above.')+'</div>')}
function cartHtml(){
  if(!st.cart.length)return'<div class="card cart"><h2>Your cart</h2><p class="muted small">Add dishes from one restaurant to price the same cart on both apps.</p></div>';
  const cr=st.cr;
  const rows=st.cart.map(c=>{const zl=cr.z?(c.z?'<div class="m"><span class="tag zo">Zomato</span><span>'+esc(c.z.name)+(c.z.price!=null?' · '+esc(rs(c.z.price)):'')+'</span></div>':'<div class="m"><span class="tag zo">Zomato</span><span class="muted">no match, left out of Zomato’s bill</span></div>'):'';
    let sl='';if(cr.s){const opts=c.sAlt||[];
      sl=c.sState==='matching'?'<div class="m"><span class="tag sw">Swiggy</span><span class="muted">finding this dish…</span></div>':
        c.sState==='err'?'<div class="m"><span class="tag sw">Swiggy</span><span class="err">'+esc(c.sErr)+'</span></div>':
        '<div class="m"><span class="tag sw">Swiggy</span><select data-smatch="'+esc(c.key)+'" aria-label="Swiggy dish for '+esc(c.name)+'"><option value="-1">Not on Swiggy</option>'+opts.map((x,j)=>{const sel=c.s&&c.s.id===x.id;return'<option value="'+j+'"'+(sel?' selected':'')+'>'+esc(x.name)+(x.price!=null?' · '+esc(rs(x.price)):'')+'</option>'}).join('')+'</select></div>'}
    return'<div class="citem"><div class="cname"><span>'+esc(c.name)+'</span><span class="step"><button type="button" data-act="dec" data-k="'+esc(c.key)+'" aria-label="Less">−</button><span>'+c.qty+'</span><button type="button" data-act="inc" data-k="'+esc(c.key)+'" aria-label="More">+</button></span></div><div class="match">'+zl+sl+'</div></div>'}).join('');
  const waiting=st.cart.some(c=>c.sState==='matching'),busy=st.cmp&&st.cmp.busy;
  return'<div class="card cart"><div class="head"><h2>Your cart</h2><button class="btn" type="button" data-act="clear">Clear</button></div><p class="muted small" style="margin:-4px 0 6px">'+esc(cr.name)+'</p>'+rows+
    '<button class="btn pri" type="button" data-act="compare" style="width:100%;margin-top:12px"'+(waiting||busy?' disabled':'')+'>'+(busy?'Pricing on both apps…':waiting?'Matching dishes on Swiggy…':'Compare final prices')+'</button></div>'+cmpHtml()}
function bill(app,b,err,win){const cls=app==='Swiggy'?'sw':'zo';
  if(err)return'<div class="bill"><span class="tag '+cls+'">'+app+'</span><p class="err">'+esc(err)+'</p></div>';
  if(!b)return'<div class="bill"><span class="tag '+cls+'">'+app+'</span><p class="muted small">Not available for this restaurant.</p></div>';
  const deliv=b.deliv==null?'—':b.deliv===0?(b.waived?'Free ('+rs(b.waived)+' off)':'Free'):rs(b.deliv);
  const link=/^https:\/\//.test(b.link||'')?b.link:'';
  return'<div class="bill'+(win?' win':'')+'"><span class="tag '+cls+'">'+app+'</span>'+(win?'<span class="badge">Cheaper</span>':'')+
    '<div class="tot mono">'+esc(rs(b.toPay))+'</div><dl class="mono"><dt>Item total</dt><dd>'+esc(rs(b.item))+'</dd><dt>Fees, taxes'+(app==='Zomato'?', packaging':'')+'</dt><dd>'+esc(rs(b.fees))+'</dd><dt>Delivery</dt><dd>'+esc(deliv)+'</dd><dt>'+(b.code?'Coupon '+esc(b.code):'Coupon')+'</dt><dd>'+(b.coupon?'−'+esc(rs(b.coupon)):'none')+'</dd></dl>'+
    (b.missing&&b.missing.length?'<p class="err">Left out: '+esc(b.missing.join(', '))+'</p>':'')+
    '<div class="acts">'+(b.toPay!=null&&!(b.missing&&b.missing.length)&&(app==='Swiggy'||b.cart_id)?'<button class="btn pri" type="button" data-act="order" data-app="'+(app==='Swiggy'?'s':'z')+'">Order here</button>':'')+(link?'<a class="btn" href="'+esc(link)+'" target="_blank" rel="noopener">Open in '+app+'</a>':'')+
    (b.code?'<button class="btn" type="button" data-act="copy" data-t="'+esc(b.code)+'">Copy '+esc(b.code)+'</button>':'')+'</div></div>'}
function cmpHtml(){const c=st.cmp;if(!c||c.busy)return'';
  const s=c.s,z=c.z,full=x=>x&&x.toPay!=null&&!(x.missing&&x.missing.length);let v='',ws=false,wz=false;
  if(full(s)&&full(z)){const d=Math.round(Math.abs(s.toPay-z.toPay)*100)/100;if(d<1)v='Same price on both apps.';else if(s.toPay<z.toPay){ws=true;v='Swiggy is cheaper by '+rs(d)}else{wz=true;v='Zomato is cheaper by '+rs(d)}}
  else if(s||z)v='Only one app could price the full cart.';
  return(v?'<p class="verdict">'+esc(v)+'</p>':'')+'<div class="bills">'+bill('Swiggy',s,c.es,ws)+bill('Zomato',z,c.ez,wz)+'</div>'+ordHtml()}
function ordHtml(){const o=st.ord;if(!o||!st.cmp)return'';const b=o.app==='s'?st.cmp.s:st.cmp.z;if(!b)return'';const app=o.app==='s'?'Swiggy':'Zomato',cls=o.app==='s'?'sw':'zo',cr=st.cr;
  const items=st.cart.filter(c=>o.app==='s'?c.s:c.z).map(c=>'<li>'+c.qty+' × '+esc(o.app==='s'?c.s.name:c.z.name)+'</li>').join('');
  let body='';
  if(o.step==='confirm'||o.step==='placing'){
    body='<dl class="mono osum"><dt>Restaurant</dt><dd>'+esc(cr.name)+'</dd><dt>Deliver to</dt><dd>'+esc(((o.app==='s'?A.sl:A.zl)||'').slice(0,40))+'</dd><dt>Coupon</dt><dd>'+(b.code?esc(b.code)+' −'+esc(rs(b.coupon)):'none')+'</dd><dt>Total</dt><dd><b>'+esc(rs(b.toPay))+'</b></dd></dl><ul class="oitems">'+items+'</ul>'+
      '<div class="pay" role="radiogroup" aria-label="Payment"><label><input type="radio" name="pay" value="upi"'+(o.pay==='upi'?' checked':'')+'> UPI (payment link)</label><label><input type="radio" name="pay" value="cash"'+(o.pay==='cash'?' checked':'')+'> Cash on delivery</label></div>'+
      (o.err?'<p class="err">'+esc(o.err)+'</p>':'')+
      '<div class="acts"><button class="btn pri" type="button" data-act="place"'+(o.step==='placing'?' disabled':'')+'>'+(o.step==='placing'?'Placing order…':'Place order · '+esc(rs(b.toPay)))+'</button><button class="btn" type="button" data-act="cancelord"'+(o.step==='placing'?' disabled':'')+'>Cancel</button></div>'+
      '<p class="note">This places a real order on '+app+'. Cancelling later is done in the '+app+' app.</p>'}
  else if(o.step==='placed'){const r=o.res||{};
    body='<p class="ok"><b>'+(o.pay==='upi'?'Order created. Pay now to confirm it.':'Order placed. Pay cash on delivery.')+'</b>'+(r.id?' Order '+esc(r.id)+'.':'')+'</p>'+
      (o.pay==='upi'&&r.link&&/^(https|upi):\/\//i.test(r.link)?'<div class="acts"><a class="btn pri" href="'+esc(r.link)+'" target="_blank" rel="noopener">Pay '+esc(rs(b.toPay))+' by UPI</a></div>':'')+
      (o.pay==='upi'&&r.qr?'<img class="qr" src="'+esc(r.qr)+'" alt="UPI QR code to pay '+esc(rs(b.toPay))+'">':'')+
      (o.pay==='upi'&&!r.link&&!r.qr?'<p class="err">'+app+' didn’t send a payment link the page could read. Open “Raw data” below and send it to Claude.</p>'+(r.text?'<pre>'+esc(r.text)+'</pre>':''):'')+
      (r.track&&/^https:\/\//.test(r.track)?'<p><a href="'+esc(r.track)+'" target="_blank" rel="noopener">Track on '+app+'’s website</a></p>':'')}
  else if(o.step==='unknown')body='<p class="err">'+esc(o.err)+'</p>';
  const trk=o.step==='placed'||o.step==='unknown'?'<div class="trk"><b>Live status</b>'+(o.trackAt?' <span class="muted small">updated '+esc(o.trackAt)+'</span>':'')+'<pre>'+esc(o.track||'Waiting for '+app+'…')+'</pre><button class="btn" type="button" data-act="refreshtrk">Refresh</button></div>':'';
  return'<div class="card cart ord" id="ord"><div class="head"><h2>Order on <span class="'+cls+'">'+app+'</span></h2></div>'+body+trk+'</div>'}
function renderTop(){byId('conn').innerHTML=connHtml();
  byId('addrline').innerHTML=A.s?'Delivering to <b>'+esc((A.zl||A.sl).slice(0,70))+'</b> <button class="lnk" type="button" data-act="chaddr">Change</button>':'Same cart, both apps, best coupon.'}
function renderMain(){byId('main').innerHTML=st.ad||(!A.s&&!st.noMcp&&mcp)?addrHtml():st.r?restHtml():resultsHtml()}
function renderCart(){byId('side').innerHTML=cartHtml();
  const bar=byId('bar'),n=st.cart.reduce((a,c)=>a+c.qty,0);bar.hidden=!n;
  if(n)bar.innerHTML='<span><b>'+n+' item'+(n>1?'s':'')+'</b> · '+esc(st.cr?st.cr.name:'')+'</span><button class="btn pri" type="button" data-act="gocart">'+(st.cmp&&!st.cmp.busy?'See prices':'Cart & compare')+'</button>'}
function renderAll(){renderTop();renderMain();renderCart();renderChips()}

/* ---------- events ---------- */
document.addEventListener('submit',e=>{e.preventDefault();if(e.target.id==='sf')search(byId('q').value);if(e.target.id==='df')dishSearch(byId('dq').value)});
document.addEventListener('change',e=>{const t=e.target;
  if(t.name==='pay'&&st.ord&&st.ord.step==='confirm'){st.ord.pay=t.value;return}
  if(t.dataset.smatch){const c=st.cart.find(x=>x.key===t.dataset.smatch);if(!c)return;const j=+t.value;c.s=j<0?null:pickVar(c.sAlt[j],c.vname);c.sState=c.s?'ok':'nomatch';st.cmp=null;renderCart()}});
document.addEventListener('click',e=>{const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act;
  if(a==='q')search(b.dataset.v);
  else if(a==='open')openRest(+b.dataset.i);
  else if(a==='back'){st.r=null;renderMain()}
  else if(a==='cat')loadCat(b.dataset.v);
  else if(a==='sizes'){const it=st.vis[+b.dataset.i];if(!it)return;if(it.src==='s'){byId('dq')&&(byId('dq').value=it.name);dishSearch(it.name)}else if(it.cats&&it.cats[0])loadCat(it.cats.find(c=>!/recommended|your orders/i.test(c))||it.cats[0])}
  else if(a==='add'){const i=+b.dataset.i,it=st.vis[i];if(!it)return;const sel=document.querySelector('[data-vsel="'+i+'"]');const v=it.variants&&it.variants.length?it.variants[sel?+sel.value:0]:null;
    if(it.src==='s')addS(it,v);else addZ(it,v?v.vid:it.vid,v&&it.variants.length>1?v.name:'',v?v.price:it.price);
    b.textContent='Added';setTimeout(()=>{b.textContent='Add'},900)}
  else if(a==='inc'||a==='dec'){const c=st.cart.find(x=>x.key===b.dataset.k);if(!c)return;c.qty+=a==='inc'?1:-1;if(c.qty<1)st.cart=st.cart.filter(x=>x!==c);st.cmp=null;renderCart()}
  else if(a==='clear'){st.cart=[];st.cmp=null;st.cr=null;renderCart()}
  else if(a==='compare'){stopTrack();st.ord=null;compare()}
  else if(a==='order')orderStart(b.dataset.app);
  else if(a==='place')place();
  else if(a==='cancelord'){st.ord=null;renderCart()}
  else if(a==='refreshtrk'){if(st.ord)checkActive(st.ord)}
  else if(a==='chaddr')loadAddrs(false);
  else if(a==='reloadaddr')loadAddrs(true);
  else if(a==='canceladdr'){st.ad=null;renderMain()}
  else if(a==='saveaddr'){const ad=st.ad;if(ad){const s=byId('adS'),z=byId('adZ');if(s)ad.si=+s.value;if(z)ad.zi=+z.value;saveAddr()}}
  else if(a==='gocart')byId('side').scrollIntoView({behavior:'smooth'});
  else if(a==='copy'){const t=b.dataset.t;try{navigator.clipboard.writeText(t).then(()=>{b.textContent='Copied'},()=>{b.textContent=t})}catch(err){b.textContent=t}}});
byId('dbg').addEventListener('toggle',()=>{if(byId('dbg').open)showLog()});
byId('cpdbg').addEventListener('click',()=>{showLog();try{navigator.clipboard.writeText(byId('dbgp').textContent).then(()=>{byId('cpdbg').textContent='Copied'},()=>{})}catch(e){}});

renderAll();
(async()=>{try{mcp=window.claude&&window.claude.use?await window.claude.use('mcp'):null}catch(e){mcp=null}
  if(!mcp){st.noMcp=true;renderAll();return}
  if(A.s&&A.z)loadRecent();else loadAddrs();
  try{const l=await mcp.listTools();for(const s of (l.servers||[]))if(s.server===S||s.server===Z)st.avail[s.server]=s.tools&&s.tools.length===0?'missing':(s.authStatus||'unknown')}catch(e){}
  for(const k of [S,Z])if(st.avail[k]==null)st.avail[k]='missing';renderTop()})();
}
</script>
</body>
</html>
```
