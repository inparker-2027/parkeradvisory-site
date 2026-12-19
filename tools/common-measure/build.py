import re, sys, html as H
sys.path.insert(0, "/home/claude/charts")
from content import *

# Number citations by order of appearance; repeat citations get a new number with the Chicago short form.
_seen, NOTES = set(), []
def _num(t):
    def rep(m):
        k = m.group(1)
        full, short = SOURCES[k]
        NOTES.append(short if k in _seen else full); _seen.add(k)
        return f"[{len(NOTES)}]"
    return __import__("re").sub(r"\[([a-z0-9]+)\]", rep, t)
LEDE = [_num(x) for x in LEDE]
for _s in SECTIONS:
    _s["blocks"] = [(b[0], _num(b[1])) + tuple(b[2:]) if b[0] in ("p", "means")
                    else (b[:4] + (_num(b[4]),) if b[0] == "chart" else (b[:3] + (_num(b[3]),) if b[0] == "anim" else b)) for b in _s["blocks"]]
DATES = [(d, w, t, int(_num(f"[{k}]")[1:-1])) for d, w, t, k in DATES]
FIRST = {}
for _i, _n in enumerate(NOTES, 1):
    for _k, (_f, _sh) in SOURCES.items():
        if _n == _f: FIRST[_k] = _i

BRL = {"Climate":"climate","Nature":"biodiversity","Nickel":"nickel","Lenders":"safeguards","Aid":"noted"}
WEB_URL = "https://parkeradvisory.org/common-measure-dec-2026.html"
IMG = sys.argv[1] if len(sys.argv) > 1 else "https://parkeradvisory.org/assets/img/"  # base for cm/ charts
SITE = "/home/claude/parkeradvisory-site/site"
URLRE = re.compile(r"(https://[^\s<]+?)(\.?)(?=\s|$|<)")


def linkify(n):
    return URLRE.sub(lambda m: f'<a href="{m.group(1)}" rel="noopener">{m.group(1)}</a>{m.group(2)}', n)


def notes_plain(n):
    return re.sub(r"<[^>]+>", "", n)



def curly(t):
    t=re.sub(r"(?<=[\w\.,%\)])'", "\u2019", t)
    t=re.sub(r"'(?=\w)", "\u2018", t)
    t=re.sub(r'(^|[\s(\[>])"', lambda m: m.group(1)+"\u201c", t)
    t=t.replace('"', "\u201d")
    return t
def curly_html(h):
    out=[]; skip=False
    for part in re.split(r'(<[^>]+>)', h):
        if part.startswith('<'):
            tag=part[1:].split()[0].lower().rstrip('>') if len(part)>1 else ''
            if tag in ('script','style'): skip=True
            elif tag in ('/script','/style'): skip=False
            out.append(part)
        else:
            out.append(part if skip else curly(part))
    return ''.join(out)

# ---------- WEB ----------
def web_sup(t):
    return re.sub(r"\[(\d+)\]", lambda m: f'<sup class="fn"><a href="#n{m.group(1)}" id="r{m.group(1)}-{{k}}" data-n="{m.group(1)}" aria-label="Note {m.group(1)}">{m.group(1)}</a></span>', t)

refcount = {}
def web_text(t):
    def rep(m):
        n = m.group(1); refcount[n] = refcount.get(n, 0) + 1
        return (f'<sup class="fn"><a href="#n{n}" id="r{n}-{refcount[n]}" data-n="{n}" '
                f'aria-label="Note {n}">{n}</a></sup>')
    return re.sub(r"\[(\d+)\]", rep, t)

INTERACTIVE = {
 "quota": '<div class="cmchart"><canvas id="ch-quota" role="img" aria-label="Indonesia nickel ore quota: 379 million wet tonnes in 2025, 372 approved for 2026, 225 to 250 planned for 2027"></canvas></div>',
 "price": '<div class="cmchart two"><div><canvas id="ch-imports" role="img" aria-label="Ore imports January to October: about 12.5 million tonnes in 2025, 18.85 in 2026"></canvas></div><div><canvas id="ch-price" role="img" aria-label="LME nickel price: about 20,000 dollars in May 2026, 15,336 on 8 December, against a target of 18,000 to 19,000"></canvas></div></div>',
}

def web_blocks(sec):
    out = []
    for b in sec["blocks"]:
        if b[0] == "p":
            out.append(f"<p>{web_text(b[1])}</p>")
        elif b[0] == "means":
            out.append(f'<div class="means"><p><b>What it means.</b> {web_text(b[1])}</p></div>')
        elif b[0] == "photo":
            out.append(f'<figure class="cmfig"><img src="assets/img/{b[1]}" alt="{b[2]}" loading="lazy"><figcaption>{b[3]} <span class="credit">{b[4]}</span></figcaption></figure>')
        elif b[0] == "anim":
            out.append(f'<figure class="cmfig"><video autoplay muted loop playsinline poster="assets/img/cm/{b[1]}.png" aria-label="{b[2]}"><source src="assets/img/cm/{b[1]}.mp4" type="video/mp4"></video><figcaption>{web_text(b[3])}</figcaption></figure>')
        elif b[0] == "chart":
            key = b[3]
            if key in INTERACTIVE:
                out.append(f'<figure class="cmfig">{INTERACTIVE[key]}<noscript><img src="assets/img/cm/{b[1]}" alt="{b[2]}"></noscript>'
                           f'<figcaption>{web_text(b[4])} Hover or tap the bars for values; <a href="assets/img/cm/{b[1]}">static version</a>.</figcaption></figure>')
            else:
                out.append(f'<figure class="cmfig"><img src="assets/img/cm/{b[1]}" alt="{b[2]}" loading="lazy"><figcaption>{web_text(b[4])}</figcaption></figure>')
                if key == "cali":
                    out.append(CALC_HTML)
        if key_after_nickel(sec, b):
            out.append(MAP_HTML)
    return "\n".join(out)

def key_after_nickel(sec, b):
    return sec["id"] == "nickel" and b[0] == "chart" and b[3] == "price"

CALC_HTML = ('<aside class="calc" aria-label="Cali Fund contribution calculator"><p class="k">Try it</p>'
             '<p class="calc-q">What would a company pay into the Cali Fund at the indicative rates?</p>'
             '<div class="calc-row"><label>Annual revenue, $m <input id="cv" type="number" min="0" step="10" value="500"></label>'
             '<label>Annual profit, $m <input id="cp" type="number" min="0" step="1" value="40"></label></div>'
             '<p class="calc-out" id="co" aria-live="polite"></p>'
             '<p class="fine">Rates of 0.1% of revenue or 1% of profit, as reaffirmed at COP17. Illustration only; '
             'the fund sets no rule on which basis a company uses.</p></aside>')
MAP_HTML = ('<figure class="cmfig"><div id="cmmap" role="img" aria-label="Map of places named in the nickel story"></div>'
            '<figcaption>Where the story runs. Tap a marker for details. Locations are approximate; '
            'the Philippines marker shows the country, not a mine. Base map &copy; OpenStreetMap contributors.</figcaption></figure>')

toc = "".join(f'<li><a href="#{s["id"]}">{s["title"]}</a></li>' for s in SECTIONS)
body = []
for i, s in enumerate(SECTIONS):
    body.append(f'<section class="cmsec" id="{s["id"]}"><p class="k">{s["kicker"]}</p><h2>{s["title"]}</h2>{web_blocks(s)}</section>')
dates = "".join(f'<li data-date="{d}"><span class="when">{w}</span><span class="what">{t}{web_text(f"[{n}]")}</span><span class="left"></span></li>' for d, w, t, n in DATES)
notes = "".join(f'<li id="n{i+1}">{linkify(n)} <a class="back" href="#r{i+1}-1" aria-label="Back to text">&#8617;</a></li>' for i, n in enumerate(NOTES))

article = f'''<article class="cm-issue">
<header class="cmhead"><div class="wrap narrow">
<p class="k">{KICKER}</p>
<h1>{TITLE}</h1>
<p class="dek">{DEK}</p>
<p class="by">By Ian Parker, Parker Global Advisory &middot; 22 December 2026 &middot; 8-minute read &middot; <a href="#notes">{len(NOTES)} notes</a></p>
</div></header>
<div class="wrap narrow cmbody">
<p class="sample-flag">Sample issue for review. Not yet published to subscribers.</p>
<aside class="ednote" aria-label="A note from Ian Parker"><p class="k">From the editor</p>{"".join(f"<p>{x}</p>" for x in EDNOTE)}<p class="sig">{EDSIGN}</p></aside>
<section class="brief" aria-label="In brief"><p class="k">In brief</p><ul>{"".join(f'<li><b><a href="#{BRL[a]}">{a}.</a></b> {b}</li>' for a,b in BRIEF)}</ul></section>
{"".join(f"<p class='first'>{web_text(p)}</p>" if i==0 else f"<p>{web_text(p)}</p>" for i,p in enumerate(LEDE))}
{"".join(body)}
<section class="cmsec" id="dates"><p class="k">Dates to hold</p><h2>The calendar ahead</h2><ol class="cmdates">{dates}</ol></section>
<div class="share"><span class="k">Share</span><a href="https://www.linkedin.com/sharing/share-offsite/?url={WEB_URL}" rel="noopener" target="_blank">LinkedIn</a><a href="https://bsky.app/intent/compose?text={TITLE}%20{WEB_URL}" rel="noopener" target="_blank">Bluesky</a><a href="https://x.com/intent/post?url={WEB_URL}" rel="noopener" target="_blank">X</a><a href="mailto:?subject=Common%20Measure%3A%20{TITLE}&amp;body={WEB_URL}">Email</a><button type="button" data-copy="{WEB_URL}">Copy link</button><a href="assets/img/cm/cm-dec2026-stat-cali.png" download>Stat card</a></div>
<aside class="cmhelp"><p class="k">Services</p>
<p>A <b>Country and Stakeholder Brief</b> maps who holds rights and influence before you commit to a site or a partner.</p>
<p><b>Negotiation Readiness</b> prepares a delegation or team for a COP session, a board meeting or a consultation window.</p>
<p>A <b>Safeguards and Community Review</b> tests a project's consultation record against World Bank, IFC and ADB standards before a lender does.</p>
<p class="cta"><a class="btn primary" href="https://bookings.cloud.microsoft/book/ParkerGlobalAdvisory1@parkeradvisory.org/" rel="noopener" target="_blank">Book a free 30-minute call</a> <a class="btn ghost" href="work.html">Services and indicative fees</a> <a class="btn ghost" href="subscribe.html">Subscribe</a></p></aside>
<p class="cred">{CRED}</p>
<section class="cmnotes" id="notes"><h2>Notes</h2><ol>{notes}</ol>
<p class="fine">Charts by Parker Global Advisory from the sources cited. Common Measure is a free brief sent every two weeks. Views are the firm's own. Parker Global Advisory is a private firm, not affiliated with or endorsed by the U.S. government, and does not give legal advice. See our <a href="ethics.html">ethics and standards</a>.</p></section>
</div>
<div class="fnpop" id="fnpop" role="tooltip" hidden></div>
</article>'''

CSS = '''<style>
.cm-issue .narrow{max-width:720px}
.cmhead{padding:56px 0 28px;border-bottom:1px solid var(--rule)}
.cm-issue .k{font-family:var(--sans);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--brass);margin:0 0 8px}
.cmhead h1{font-family:var(--serif);font-weight:500;font-size:clamp(32px,5vw,46px);line-height:1.12;margin:0 0 14px}
.cmhead .dek{font-family:var(--serif);font-size:21px;line-height:1.45;color:var(--ink);opacity:.82;margin:0 0 16px}
.cmhead .by{font-family:var(--sans);font-size:14px;opacity:.75}
.cmbody{font-family:var(--serif);font-size:19px;line-height:1.65;padding-bottom:40px}
.cmbody p.first::first-letter{float:left;font-size:3.4em;line-height:.85;padding:6px 8px 0 0;color:var(--accent)}
.sample-flag{font-family:var(--sans);font-size:13px;background:var(--brass-soft);color:var(--ink);padding:8px 12px;border-left:3px solid var(--brass);margin:24px 0}
.cmtoc{font-family:var(--sans);font-size:15px;border:1px solid var(--rule);padding:14px 18px;margin:0 0 28px}
.cmtoc ol{margin:0;padding-left:20px}.cmtoc li{margin:3px 0}
.cmsec{margin-top:44px}.cmsec h2{font-family:var(--serif);font-weight:500;font-size:28px;line-height:1.25;margin:0 0 14px}
.cmsec .sf{font-family:var(--serif);font-style:italic;font-size:20px;line-height:1.45;opacity:.8;margin:-4px 0 18px}
.cmfig .credit{font-size:12px;letter-spacing:.03em;opacity:.8}
sup.fn{line-height:0;vertical-align:.45em;font-size:.7em}
.ednote{font-family:var(--serif);font-style:italic;font-size:18px;line-height:1.6;margin:0 0 26px}.ednote p{margin:0 0 10px}.ednote .sig{font-style:normal}
.means{background:var(--accent-soft);border-left:3px solid var(--accent);padding:4px 18px;margin:20px 0}
.means b{font-family:var(--sans);font-size:14px;letter-spacing:.04em;text-transform:uppercase;color:var(--accent)}
.cmfig{margin:26px 0}.cmfig img{width:100%;height:auto;display:block}
.cmfig figcaption{font-family:var(--sans);font-size:13.5px;line-height:1.5;opacity:.8;margin-top:8px}
.cmchart{position:relative;height:340px;background:var(--surface);border:1px solid var(--rule);padding:12px}
.cmchart.two{display:grid;grid-template-columns:1fr 1fr;gap:12px}.cmchart.two>div{position:relative}
@media(max-width:600px){.cmchart.two{grid-template-columns:1fr;height:620px}}
#cmmap{height:380px;border:1px solid var(--rule)}
sup.fn a{font-family:var(--sans);font-size:11px;font-weight:600;text-decoration:none;color:var(--accent);padding:0 1px}
.fnpop{position:absolute;z-index:50;max-width:360px;background:var(--surface);color:var(--ink);border:1px solid var(--rule);box-shadow:0 8px 24px rgba(0,0,0,.15);padding:10px 12px;font-family:var(--sans);font-size:13px;line-height:1.45;word-break:break-word}
.cmdates{list-style:none;padding:0;margin:0;font-family:var(--sans);font-size:15.5px}
.cmdates li{display:grid;grid-template-columns:130px 1fr auto;gap:12px;padding:10px 0;border-bottom:1px solid var(--rule)}
.cmdates .when{font-weight:600;color:var(--accent)}.cmdates .left{font-size:13px;opacity:.7;white-space:nowrap}
.cmhelp{margin:44px 0;padding:20px 22px;background:var(--brass-soft);border-left:3px solid var(--brass);font-size:17px}
.cmhelp .cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.cmnotes{margin-top:44px;font-family:var(--sans);font-size:13.5px;line-height:1.55}
.cmnotes h2{font-family:var(--serif);font-weight:500;font-size:24px}
.cmnotes li{margin:0 0 8px;word-break:break-word}.cmnotes li:target{background:var(--brass-soft)}
.cmnotes .back{text-decoration:none}
.cmnotes .fine{opacity:.75;margin-top:18px}
.cmbody p{max-width:none}
.cm-issue section.cmsec{padding:0;margin-top:40px}.cm-issue .cmsec h2,.cm-issue .cmhead h1,.cm-issue .cmhead .dek{max-width:none}
.cmfig video{width:100%;height:auto;display:block;border:1px solid var(--rule)}
.calc{border:1px solid var(--rule);background:var(--surface);padding:16px 18px;margin:0 0 26px;font-family:var(--sans);font-size:15px}
.calc .k{margin:0 0 6px}.calc-q{margin:0 0 10px;font-weight:600}
.calc-row{display:flex;flex-wrap:wrap;gap:14px}.calc-row label{display:flex;flex-direction:column;gap:4px;font-size:13.5px}
.calc-row input{font:inherit;padding:6px 8px;border:1px solid var(--rule);width:160px;background:var(--ground);color:var(--ink)}
.calc-out{font-family:var(--serif);font-size:19px;margin:12px 0 6px}
.cmhead .cred{font-family:var(--sans);font-size:14px;line-height:1.5;opacity:.75;max-width:620px;margin:6px 0 0}
.brief{border-top:3px solid var(--ink);border-bottom:1px solid var(--rule);padding:14px 0 6px;margin:0 0 26px;font-family:var(--sans);font-size:16px;line-height:1.5}
.brief ul{margin:0;padding-left:18px}.brief li{margin:0 0 8px}
.share{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;font-family:var(--sans);font-size:14px;margin:36px 0 0;padding:12px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)}
.share .k{margin:0}.share button{font:inherit;background:none;border:1px solid var(--rule);padding:3px 10px;cursor:pointer;color:inherit}
@media(max-width:700px){sup.fn a{font-size:13px;padding:2px 4px}}
</style>'''

JS = '''<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.css">
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.4/dist/chart.umd.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.js"></script>
<script>
(function(){
var css=getComputedStyle(document.documentElement);
function v(n,d){return (css.getPropertyValue(n)||d).trim()||d}
var INK=v('--ink','#13212A'),ACC=v('--accent','#1D6664'),BR=v('--brass','#9A6B25'),RULE=v('--rule','#D3DCDA'),LIGHT='#C9D1D6';
if(window.Chart){
Chart.defaults.font.family='"IBM Plex Sans",Arial,sans-serif';Chart.defaults.color=INK;
var grid={color:RULE},nolegend={legend:{display:false}};
new Chart(document.getElementById('ch-quota'),{type:'bar',data:{labels:['2025','2026 approved','2027 planned'],
 datasets:[{label:'Quota',data:[379,372,225],backgroundColor:[LIGHT,ACC,BR],stack:'q'},{label:'Upper end of 2027 range',data:[0,0,25],backgroundColor:'rgba(154,107,37,.35)',stack:'q'}]},
 options:{maintainAspectRatio:false,plugins:{legend:{display:false},title:{display:true,text:'Nickel ore mining quota (RKAB), million wet tonnes',align:'start'},
 tooltip:{filter:function(c){return c.parsed.y>0},callbacks:{label:function(c){if(c.datasetIndex===1)return 'Planned range tops out at 250m';return c.dataIndex===2?'Planned range 225-250m tonnes':c.parsed.y+'m wet tonnes'},afterLabel:function(c){return (c.dataIndex===1&&c.datasetIndex===0)?'Initial 2026 target was 260-270m':''}}}},
 scales:{y:{beginAtZero:true,stacked:true,grid:grid},x:{stacked:true,grid:{display:false}}}}});
new Chart(document.getElementById('ch-imports'),{type:'bar',data:{labels:['Jan-Oct 2025','Jan-Oct 2026'],datasets:[{data:[12.47,18.85],backgroundColor:[LIGHT,ACC]}]},
 options:{maintainAspectRatio:false,plugins:{legend:{display:false},title:{display:true,text:'Ore imports, million tonnes',align:'start'},
 tooltip:{callbacks:{label:function(c){return c.parsed.y.toFixed(2)+' million tonnes'},afterLabel:function(c){return c.dataIndex===0?'Derived from the reported 51.22% rise':'About 97% from the Philippines'}}}},
 scales:{y:{beginAtZero:true,grid:grid},x:{grid:{display:false}}}}});
new Chart(document.getElementById('ch-price'),{data:{labels:['May 2026 peak','8 Dec 2026 close'],
 datasets:[{type:'bar',label:'LME three-month nickel',data:[20000,15336],backgroundColor:[LIGHT,ACC],order:2},
 {type:'line',label:'Target, high',data:[19000,19000],borderColor:BR,borderDash:[6,4],pointRadius:0,borderWidth:2,order:1},
 {type:'line',label:'Target band, $18,000-19,000',data:[18000,18000],borderColor:BR,borderDash:[6,4],pointRadius:0,borderWidth:2,fill:'-1',backgroundColor:'rgba(154,107,37,.15)',order:1}]},
 options:{maintainAspectRatio:false,plugins:{legend:{display:true,position:'bottom',labels:{boxWidth:12,filter:function(i){return i.datasetIndex!==1}},onClick:null},title:{display:true,text:'LME nickel, $ per tonne, against Jakarta’s target band',align:'start'},
 tooltip:{callbacks:{label:function(c){return c.dataset.label+': $'+c.parsed.y.toLocaleString('en-US')}}}},
 scales:{y:{beginAtZero:true,max:22000,grid:grid},x:{grid:{display:false}}}}});
}
if(window.L&&document.getElementById('cmmap')){
var m=L.map('cmmap',{scrollWheelZoom:false});
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:9,attribution:'&copy; OpenStreetMap contributors'}).addTo(m);
var pts=[[-6.2,106.85,'Jakarta','Energy and Mineral Resources ministry expects the 2027 ore quota to be 225-250m tonnes. [N_smm]'],
[-0.43,129.88,'Gag Island, Raja Ampat','State-owned PT Gag Nikel resumed work after four other permits were revoked in June 2025. [N_mong8, N_jp]'],
[-0.56,130.52,'Arborek, Raja Ampat','20 Indigenous subtribes adopted a joint resolution against mining, August 2026. [N_mong9]'],
[11.5,123.5,'Philippines','Source of about 97% of Indonesia\\'s nickel ore imports, Jan-Oct 2026. [N_mysteel]'],
[-9.4,160.0,'Solomon Islands','Named as a possible new ore supplier. [N_ibp]'],
[-21.3,165.5,'New Caledonia','Named as a possible new ore supplier. [N_ibp]']];
m.fitBounds(pts.map(function(p){return [p[0],p[1]]}),{padding:[30,30]});
pts.forEach(function(p){L.circleMarker([p[0],p[1]],{radius:7,color:BR,fillColor:BR,fillOpacity:.85,weight:1}).addTo(m).bindPopup('<b>'+p[2]+'</b><br>'+p[3]);});
}
document.querySelectorAll('[data-copy]').forEach(function(b){b.addEventListener('click',function(){navigator.clipboard&&navigator.clipboard.writeText(b.dataset.copy).then(function(){b.textContent='Copied'})})});
(function(){var v=document.getElementById('cv'),p=document.getElementById('cp'),o=document.getElementById('co');if(!v)return;
function f(n){return n>=1e6?'$'+(n/1e6).toFixed(1)+'m':'$'+Math.round(n).toLocaleString('en-US')}
function u(){var r=Math.max(0,+v.value||0)*1e6,q=Math.max(0,+p.value||0)*1e6,a=r*0.001,b=q*0.01,m=Math.max(a,b);
o.textContent='At 0.1% of revenue: '+f(a)+'. At 1% of profit: '+f(b)+'. About '+Math.ceil(150e6/(m||1)).toLocaleString('en-US')+' companies paying '+f(m)+' each would bring the fund to its $150m payout level.';}
v.addEventListener('input',u);p.addEventListener('input',u);u();})();
document.querySelectorAll('.cmdates li').forEach(function(li){var d=new Date(li.dataset.date+'T00:00:00'),n=Math.ceil((d-new Date())/864e5);
 li.querySelector('.left').textContent=n>1?'in '+n+' days':(n>=0?'this week':'');});
var pop=document.getElementById('fnpop');
function show(a){var li=document.getElementById('n'+a.dataset.n);if(!li)return;var c=li.cloneNode(true);var b=c.querySelector('.back');if(b)b.remove();
 pop.innerHTML='<b>'+a.dataset.n+'.</b> '+c.innerHTML;pop.hidden=false;var r=a.getBoundingClientRect();
 pop.style.top=(window.scrollY+r.bottom+6)+'px';pop.style.left=Math.max(8,Math.min(window.scrollX+r.left-20,window.scrollX+document.documentElement.clientWidth-376))+'px';}
document.querySelectorAll('sup.fn a').forEach(function(a){a.addEventListener('mouseenter',function(){show(a)});a.addEventListener('focus',function(){show(a)});
 a.addEventListener('mouseleave',function(){setTimeout(function(){if(!pop.matches(':hover'))pop.hidden=true},250)});});
pop.addEventListener('mouseleave',function(){pop.hidden=true});
document.addEventListener('keydown',function(e){if(e.key==='Escape')pop.hidden=true});
})();
</script>'''

src = open(f"{SITE}/insights.html").read()
head = src[:src.index('<main id="main">') + len('<main id="main">')]
tail = src[src.index('</main>'):]
desc = H.escape(DEK, quote=True)
head = re.sub(r"<title>.*?</title>", f"<title>{TITLE} | Common Measure | Parker Global Advisory</title>", head)
head = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{desc}" name="description"/><meta content="noindex" name="robots"/>', head)
head = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{TITLE}" property="og:title"/>', head)
head = re.sub(r'<meta content="[^"]*" property="og:description"/>', f'<meta content="{desc}" property="og:description"/>', head)
head = head.replace("https://parkeradvisory.org/insights.html", WEB_URL)
head = re.sub(r'<link href="https://parkeradvisory.org/(es|de|pt|id)/insights.html" hreflang="\w+" rel="alternate"/>', "", head)
head = head.replace('<meta content="website" property="og:type"/>', '<meta content="article" property="og:type"/>')
head = head.replace("https://parkeradvisory.org/assets/brand/share-en-v2.png", "https://parkeradvisory.org/assets/img/cm/cm-dec2026-share.png")
head = head.replace("</head>", CSS + "</head>")
tail = tail.replace('<script defer src="assets/js/insights-hub.js"></script>', "")
JS2 = re.sub(r"N_([a-z0-9]+)", lambda m: "note " + str(FIRST[m.group(1)]), JS)
tail = tail.replace("</body>", JS2 + "</body>")
page = head + "<div class=\"pagetop\" id=\"top\"></div>" + curly_html(article) + tail
open(f"{SITE}/common-measure-dec-2026.html", "w").write(page)

# ---------- EMAIL ----------
def em_text(t):
    return re.sub(r"\[(\d+)\]", lambda m: f'<a href="{WEB_URL}#n{m.group(1)}" style="color:#9A6B25;text-decoration:none;">{m.group(1).translate(SUPS)}</a>', t)

SUPS = str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')
P = "margin:0 0 16px 0;font-family:Georgia,'Times New Roman',serif;font-size:17px;line-height:27px;color:#13212A;"
SER = "font-family:Georgia,'Times New Roman',serif;"
SANS = "font-family:Helvetica,Arial,sans-serif;"
def em_blocks(sec):
    o = []
    for b in sec["blocks"]:
        if b[0] == "p":
            o.append(f'<p style="{P}">{em_text(b[1])}</p>')
        elif b[0] == "means":
            o.append(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0 18px 0;"><tr><td style="background-color:#E2EEEC;border-left:3px solid #1D6664;padding:14px 16px;{SER}font-size:16px;line-height:1.6;color:#13212A;"><span style="{SANS}font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#1D6664;font-weight:bold;">What it means</span><br>{em_text(b[1])}</td></tr></table>')
        elif b[0] == "photo":
            o.append(f'<img src="https://parkeradvisory.org/assets/img/{b[1]}" width="528" alt="{b[2]}" style="display:block;width:100%;max-width:528px;height:auto;border:0;margin:6px 0 6px 0;"><p style="margin:0 0 18px 0;{SANS}font-size:12.5px;line-height:19px;color:#55606A;">{b[3]} <span style="font-size:11px;letter-spacing:.5px;color:#6B747C;">{b[4]}</span></p>')
        elif b[0] == "anim":
            o.append(f'<a href="{WEB_URL}#{sec["id"]}"><img src="{IMG}cm/{b[1]}.gif" width="528" alt="{b[2]}" style="display:block;width:100%;max-width:528px;height:auto;border:1px solid #E4E8EA;margin:6px 0 6px 0;"></a><p style="margin:0 0 18px 0;{SANS}font-size:12.5px;line-height:19px;color:#55606A;">{em_text(b[3])}</p>')
        elif b[0] == "chart":
            o.append(f'<a href="{WEB_URL}#{sec["id"]}"><img src="{IMG}cm/{b[1]}" width="528" alt="{b[2]}" style="display:block;width:100%;max-width:528px;height:auto;border:1px solid #E4E8EA;margin:6px 0 6px 0;"></a><p style="margin:0 0 18px 0;{SANS}font-size:12.5px;line-height:19px;color:#55606A;">{em_text(b[4])}</p>')
    return "\n".join(o)

sec_html = ""
for s in SECTIONS:
    sec_html += f'''<tr><td style="padding:12px 36px 4px 36px;{SER}color:#13212A;font-size:17px;line-height:1.6;">
<p style="margin:0 0 4px 0;{SANS}font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#9A6B25;">{s["kicker"]}</p>
<h2 style="margin:0 0 6px 0;{SER}font-size:24px;line-height:1.25;color:#13212A;font-weight:normal;">{s["title"]}</h2>
{em_blocks(s)}</td></tr>'''

date_rows = "".join(f'<tr><td style="padding:6px 12px 6px 0;width:120px;vertical-align:top;color:#1D6664;"><strong>{w}</strong></td><td style="padding:6px 0;">{em_text(t + f"[{n}]")}</td></tr>' for d, w, t, n in DATES)
def em_note(n):
    urls = re.findall(r"https://[^\s<]+?(?=\.?(?:\s|$|<))", n)
    t = re.sub(r",? ?https://[^\s<]+?(\.?)(?=\s|$|<)", r"\1", n)
    if urls:
        t = re.sub(r'"([^"]+)"', lambda m: f'"<a href="{urls[0]}" style="color:#1D6664;">{m.group(1)}</a>"', t, count=1)
    return t
em_notes = "".join('<li style="margin:0 0 5px 0;">' + em_note(n) + '</li>' for n in NOTES)

email = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="x-apple-disable-message-reformatting"><style>body,table,td,p,a{{-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;}}</style><title>Common Measure: {TITLE}</title></head>
<body style="margin:0;padding:0;background-color:#F3F6F5;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;">
<div style="display:none;max-height:0;overflow:hidden;">{DEK}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#F3F6F5;"><tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;width:100%;background-color:#FFFFFF;">
<tr><td style="padding:28px 36px 14px 36px;border-bottom:3px solid #13212A;">
<a href="https://parkeradvisory.org"><img src="https://parkeradvisory.org/assets/brand/pga-signature-logo.png" alt="Parker Global Advisory" width="180" style="display:block;border:0;width:180px;height:auto;"></a>
<p style="margin:18px 0 0 0;{SANS}font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#9A6B25;">{KICKER}</p></td></tr>
<tr><td style="padding:24px 36px 4px 36px;{SER}color:#13212A;font-size:17px;line-height:1.6;">
<h1 style="margin:0 0 10px 0;{SER}font-size:30px;line-height:1.2;color:#13212A;font-weight:normal;">{TITLE}</h1>
<p style="margin:0 0 14px 0;{SER}font-size:18px;line-height:1.45;color:#55606A;font-style:italic;">{DEK}</p>
<p style="margin:0 0 22px 0;{SANS}font-size:13px;color:#55606A;">By Ian Parker &middot; 22 December 2026 &middot; 8-minute read &middot; <a href="{WEB_URL}" style="color:#1D6664;">Read the interactive edition</a>, with live charts, a map and pop-up notes</p>
<p style="margin:0 0 6px 0;{SANS}font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#9A6B25;">From the editor</p>
{"".join(f'<p style="margin:0 0 10px 0;{SER}font-size:16px;line-height:26px;font-style:italic;color:#13212A;">{x}</p>' for x in EDNOTE)}<p style="margin:0 0 20px 0;{SER}font-size:16px;color:#13212A;">{EDSIGN}</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 18px 0;border-top:3px solid #13212A;border-bottom:1px solid #DADAD4;"><tr><td style="padding:12px 0 4px 0;{SANS}font-size:14.5px;line-height:1.5;color:#13212A;"><p style="margin:0 0 8px 0;font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#9A6B25;">In brief</p>{"".join(f'<p style="margin:0 0 8px 0;"><strong><a href="{WEB_URL}#{BRL[a]}" style="color:#13212A;text-decoration:none;">{a}.</a></strong> {b}</p>' for a,b in BRIEF)}</td></tr></table>
{"".join(f'<p style="{P}">{em_text(p)}</p>' for p in LEDE)}
</td></tr>
{sec_html}
<tr><td style="padding:12px 36px 4px 36px;">
<p style="margin:0 0 4px 0;{SANS}font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#9A6B25;">Dates to hold</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="{SANS}font-size:15px;line-height:1.5;color:#13212A;">{date_rows}</table></td></tr>
<tr><td align="center" style="padding:22px 36px 6px 36px;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td style="background-color:#1D6664;border-radius:3px;"><a href="{WEB_URL}" style="display:inline-block;padding:12px 22px;{SANS}font-size:15px;color:#FFFFFF;text-decoration:none;font-weight:bold;">Read the interactive edition</a></td></tr></table></td></tr>
<tr><td style="padding:18px 36px 8px 36px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#F3F6F5;border-left:3px solid #9A6B25;"><tr><td style="padding:18px 20px;{SER}font-size:16px;line-height:1.6;color:#13212A;">
<p style="margin:0 0 10px 0;{SANS}font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#1D6664;font-weight:bold;">Services</p>
<p style="margin:0 0 8px 0;">A <strong>Country and Stakeholder Brief</strong> maps who holds rights and influence before you commit to a site or a partner.</p>
<p style="margin:0 0 8px 0;"><strong>Negotiation Readiness</strong> prepares a delegation or team for a COP session, a board meeting or a consultation window.</p>
<p style="margin:0 0 12px 0;">A <strong>Safeguards and Community Review</strong> tests a project's consultation record against World Bank, IFC and ADB standards before a lender does.</p>
<p style="margin:0;{SANS}font-size:15px;"><a href="https://bookings.cloud.microsoft/book/ParkerGlobalAdvisory1@parkeradvisory.org/" style="color:#1D6664;">Book a free 30-minute call</a> &middot; <a href="https://parkeradvisory.org/work.html" style="color:#1D6664;">Services and indicative fees</a> &middot; <a href="mailto:ian@parkeradvisory.org" style="color:#1D6664;">Write to us</a></p>
</td></tr></table></td></tr>
<tr><td style="padding:18px 36px 6px 36px;{SER}color:#13212A;font-size:17px;line-height:1.6;">
<p style="margin:0 0 2px 0;">Ian Parker</p><p style="margin:0;{SANS}font-size:14px;line-height:21px;color:#55606A;">{CRED}</p></td></tr>
<tr><td style="padding:18px 36px 6px 36px;{SANS}color:#55606A;font-size:12px;line-height:1.5;">
<p style="margin:0 0 6px 0;text-transform:uppercase;letter-spacing:1px;font-size:11px;color:#9A6B25;">Notes</p>
<ol style="margin:0;padding-left:20px;word-break:break-word;">{em_notes}</ol>
<p style="margin:10px 0 0 0;">Full citations with web addresses are in the <a href="{WEB_URL}#notes" style="color:#1D6664;">interactive edition</a>. Charts by Parker Global Advisory from the sources cited. Photograph credits appear under each image.</p></td></tr>
<tr><td style="padding:16px 36px 4px 36px;{SANS}font-size:13.5px;line-height:1.6;color:#13212A;">
<p style="margin:0;">Useful? <a href="https://www.linkedin.com/sharing/share-offsite/?url={WEB_URL}" style="color:#1D6664;">Share it on LinkedIn</a> or forward it to a colleague. Forwarded to you? <a href="https://parkeradvisory.org/subscribe.html" style="color:#1D6664;">Subscribe free</a>.</p></td></tr>
<tr><td style="padding:20px 36px 28px 36px;border-top:1px solid #DADAD4;{SANS}color:#6B747C;font-size:12px;line-height:1.55;">
<p style="margin:0 0 8px 0;">Common Measure is a free brief sent every two weeks by Parker Global Advisory. Views are the firm's own. Parker Global Advisory is a private firm, not affiliated with or endorsed by the U.S. government, and does not give legal advice.</p>
<p style="margin:0;"><a href="{{{{ unsubscribe }}}}" style="color:#6B747C;">Unsubscribe</a> &middot; <a href="https://parkeradvisory.org/privacy.html" style="color:#6B747C;">Privacy</a> &middot; <a href="https://parkeradvisory.org" style="color:#6B747C;">parkeradvisory.org</a></p></td></tr>
</table></td></tr></table></body></html>'''
open("/home/claude/Parker_CommonMeasure_SampleIssue_v2_19Dec2026.html", "w").write(curly_html(email))
print("ok", len(page), len(email))
