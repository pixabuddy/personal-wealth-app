import json,re,sys
src=open('app/index.html').read()
i=src.index('const SEED=')+11;old,end=json.JSONDecoder().raw_decode(src[i:])
FX=92.4
IN=[# ticker,name,sector,sub,qty,avg,price,code
('NIFTYBEES','Nippon India ETF Nifty 50 BeES','ETF','Equity',3800,248.0,295.96,'INDS19182'),
('JUNIORBEES','Nippon India ETF Nifty Next 50 Junior BeES','ETF','Equity',260,690.0,795.1,None),
('MIDCAPETF','Mirae Asset Nifty Midcap 150 ETF','ETF','Equity',9000,19.5,23.34,'INDS20857'),
('GOLDIETF','ICICI Prudential Gold ETF','ETF','Gold',2200,98.0,108.26,'INDS17215'),
('HDFCBANK','HDFC Bank Limited','Financials','Private Banks',120,760.0,867.65,'INDS01992'),
('ICICIBANK','ICICI Bank Limited','Financials','Private Banks',60,1180.0,1674.0,'INDS01995'),
('RELIANCE','Reliance Industries Ltd','Energy','Oil & Gas - Refining & Marketing',50,1310.0,1275.4,'INDS01052'),
('M&M','Mahindra and Mahindra Ltd','Consumer Discretionary','Four Wheelers',20,2900.0,3480.0,'INDS01150'),
('LIQUIDCASE','Zerodha Nifty 1D Rate Liquid ETF','ETF','Liquid',900,108.0,117.44,'INDS28892'),
]
US=[('GOOGL','Alphabet Class A',3.2,248.0,312.0),('CNDX','iShares NASDAQ 100 UCITS ETF USD (Acc)',2.0,1150.0,1290.0),('NVDA','Nvidia',14,150.0,176.0),('AMZN','Amazon',6,205.0,228.0)]
tt={'brokerCount':1,'securities':[{'sid':t[0],'name':t[1],'ticker':t[0],'sector':t[2],'subSector':t[3],'quantity':t[4],'averagePrice':t[5]} for t in IN]}
ttp={'holdings':[{'name':t[1],'ticker':t[0],'type':'STOCK','investedValue':round(t[4]*t[5],2),'currentValue':round(t[4]*t[6],2),'returnPct':round((t[6]/t[5]-1)*100,3)} for t in IN]}
ind={'holdings':[{'investment_code':t[7] or 'X_'+t[0],'investment':t[1],'assetclass_l2':'liquid' if t[3]=='Liquid' else 'gold' if t[3]=='Gold' else 'equity','market_value':round(t[4]*t[6],2),'total_units':t[4],'unit_price':t[6],'one_day_change':round(t[4]*t[6]*0.002,2)} for t in IN]}
mfv,mfc=318400.0,262000.0
mf={'holdings':[{'investment_code':'SAMPLE1','investment':'Parag Parikh Flexi Cap Fund -Direct Plan-Growth','assetclass_l2':'equity','market_value':mfv,'invested_amount':mfc,'one_day_change':1200.0}]}
us={'holdings':[]}
for c,n,q,a,p in US:
  code='LSE~CNDX' if c=='CNDX' else c
  us['holdings'].append({'investment_code':code,'investment':n,'invested_amount':round(q*a*88.5,2),'market_value':round(q*p*FX,2),'one_day_change':round(q*p*FX*0.003,2),'current_value_usd':round(q*p,2),'invested_value_usd':round(q*a,2)})
stock=sum(h['market_value'] for h in ind['holdings']);usv=sum(h['market_value'] for h in us['holdings'])
invs=[('STOCK',stock),('US_STOCK',usv),('MF',mfv),('EPF',210000.0),('FD',120000.0),('SA',85000.0),('NPS',60000.0)]
snap={'total_networth':round(sum(v for _,v in invs),2),'investments':[{'asset_type':a,'current_value':round(v,2)} for a,v in invs],'liabilities':{'loans':[],'credit_cards':[]}}
keep={t[7] for t in IN if t[7]}|{c for c,*_ in US}
w52={k:v for k,v in old['w52'].items() if k in keep}
seed={'at':old['at'],'snap':snap,'ind':ind,'us':us,'mf':mf,'tt':tt,'ttp':ttp,'w52':w52}
s=src[:i]+json.dumps(seed,separators=(',',':'))+src[i+end:]
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    if n!=cnt: sys.exit(f'expected {cnt} of {a[:70]!r}, found {n}')
    s=s.replace(a,b)
rep("const KEY='pw-india-v1';","const KEY='pw-sample-v1';const PUBLIC=true;")
rep("claude.use('mcp'):null","null:null")
rep("<title>Personal Wealth · India</title>","<title>Personal Wealth · India — sample</title>")
rep("Your data from INDmoney and Tickertape, with estimates where marked.","Sample portfolio with made-up numbers, for demonstration and feedback.")
rep("S.mineSrc==='snapshot'?'Snapshot':'Your data'}","S.mineSrc==='snapshot'?'Sample data':'Sample data'}")
rep("'Snapshot (live data unreadable)'","'Sample data'")
rep("if(S.preset==='mine'){const nd=new Date();","if(!S.pubInit){S.journal=[];S.monthPlan={};delete S.sweepFrom;S.efMin=300000;S.efGoal=350000;S.income=150000;S.essentials=50000;S.emi=0;S.surplus=S.surplusBase=100000;S.pubInit=true}\nif(S.preset==='mine'){const nd=new Date();")
s=s.replace("</style>","\n.rfb{display:none!important}\n</style>",1)

# Light theme by default on the public site, with a toggle to dark (remembered per browser)
THEME_BTN='<button type="button" class="thbtn" id="themeBtn" aria-label="Switch to dark theme" title="Switch theme"><svg class="th-moon" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg><svg class="th-sun" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg></button>'
rep('<span class="status" id="liveStatus"></span>\n','<span class="status" id="liveStatus"></span>\n  '+THEME_BTN+'\n')
THEME_CSS='\n.thbtn{display:inline-grid;place-items:center;width:36px;height:36px;flex:none;border-radius:99px;border:1px solid var(--line);background:var(--card);color:var(--ink2);cursor:pointer;transition:background .2s,color .2s}.thbtn:hover{color:var(--ink);background:var(--soft)}.thbtn:focus-visible{outline:2px solid var(--brand);outline-offset:2px}\n.thbtn .th-sun{display:none}:root[data-theme=dark] .thbtn .th-sun{display:block}:root[data-theme=dark] .thbtn .th-moon{display:none}\n'
s=s.replace("</style>",THEME_CSS+"</style>",1)
THEME_JS='<script>(function(){var K="pw-theme",d=document.documentElement,t="light";try{t=localStorage.getItem(K)||"light"}catch(e){}d.setAttribute("data-theme",t);function sync(){var b=document.getElementById("themeBtn");if(b){var dk=d.getAttribute("data-theme")==="dark";b.setAttribute("aria-label",dk?"Switch to light theme":"Switch to dark theme")}}document.addEventListener("DOMContentLoaded",sync);document.addEventListener("click",function(e){if(!e.target.closest||!e.target.closest("#themeBtn"))return;var n=d.getAttribute("data-theme")==="dark"?"light":"dark";d.setAttribute("data-theme",n);try{localStorage.setItem(K,n)}catch(e){}sync();window.dispatchEvent(new Event("pw-theme"))})})();</script>'
rep('<title>Personal Wealth · India — sample</title>','<title>Personal Wealth · India — sample</title>\n'+THEME_JS)

for pat in [r"if\(S\.preset==='mine'&&!S\.migr10\)\{.*?S\.migr10=true\}",r"if\(S\.preset==='mine'&&!S\.migr6\)\{.*?S\.migr6=true\}"]:
    s,n=re.subn(pat,'',s,count=1,flags=re.S)
    if n!=1: sys.exit('block not found '+pat)
s,n=re.subn(r"S\.journal=\[\{id:'jef1'.*?filter\(j=>j\.id!=='jef1'\)\];","",s,count=1,flags=re.S)
if n!=1: sys.exit('jef1 not found')
open('site/index.html','w').write(s)
print('ok',round(snap['total_networth']),round(stock),round(usv))
