import asyncio, html
from pathlib import Path
from playwright.async_api import async_playwright
from pypdf import PdfWriter, PdfReader
E=html.escape
BASE_URL="https://jsonplaceholder.typicode.com"
endpoints=[("01","/posts","GET","Retrieve all posts",100,"Not recorded","userId, id, title, body"),
("02","/posts/1","GET","Retrieve a single post",1,"200 OK","userId, id, title, body"),
("03","/users/1","GET","Retrieve one user profile",1,"200 OK","Name, username, email, address, phone, website, company"),
("04","/comments?postId=1","GET","Retrieve comments for post 1",5,"Not recorded","postId, id, name, email, body"),
("05","/users","GET","Retrieve user profiles",10,"Not recorded","Name, username, email, address, phone, website, company")]
risks=[("Authentication","No token supplied","Expected demo behaviour","Public demo access observed","Use secure authentication for protected production APIs."),
("Authorization","Role and object permissions not tested","Not tested","No conclusion possible","Enforce object-level and role-based access checks."),
("Data exposure","Simulated profile fields returned","Observed demo response","Email and address fields were present","Apply data minimization and access restrictions."),
("Rate limiting","No repeated-request testing","Not tested","No conclusion possible","Apply quotas, throttling and traffic monitoring."),
("Input validation","Invalid-input testing not performed","Not tested","No conclusion possible","Validate and sanitize client-supplied inputs."),
("Security headers","Full header review not recorded","Not verified","Insufficient evidence","Review relevant HTTP security headers.")]
recs=[("01","Authentication","Protect private endpoints with secure authentication, token validation and appropriate expiry controls."),
("02","Authorization","Enforce object-level and role-based permissions for every protected resource."),
("03","Data minimization","Return only necessary fields and restrict access to sensitive information."),
("04","Rate limiting","Apply request quotas, throttling and monitoring to reduce automated abuse."),
("05","Input validation","Validate query parameters, request bodies and other client-supplied values."),
("06","Security monitoring","Review HTTP security headers, log security events and investigate unusual activity.")]
impact=[("Authentication","Unauthorized access to protected services"),("Authorization","Access to resources outside user permissions"),
("Data minimization","Privacy exposure and reduced customer trust"),("Rate limiting","Service disruption and increased operating costs"),
("Input validation","Unexpected application behaviour and data integrity risks"),("Security monitoring","Delayed detection and response to suspicious activity")]

CSS="""
*{box-sizing:border-box}html,body{margin:0;padding:0}
body{font-family:'DM Sans',Arial,sans-serif;background:#F5F8FC;color:#203047;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:1408px;height:896px;padding:30px 46px 0;position:relative;overflow:hidden;background:#F5F8FC}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}
.brand{font-weight:800;font-size:17px;color:#173B5B}
.brand span{color:#087F8C;font-size:11px;letter-spacing:2px;margin-left:10px}
.chips{display:flex;gap:8px}
.chip{border:1px solid #DCE5EF;background:#fff;border-radius:20px;padding:7px 16px;font-size:13px;color:#263B53}
.chip.on{background:#E7F0F8;color:#173B5B;border-color:#B9CADB}
.hero{background:linear-gradient(115deg,#E8F1FA 0%,#EAF5F6 55%,#E3F4F1 100%);border:1px solid #D2E3EB;border-radius:18px;padding:24px 30px;margin-bottom:16px;box-shadow:0 8px 25px rgba(35,75,105,.07)}
.hl{color:#087F8C;font-size:12px;font-weight:800;letter-spacing:2px;text-transform:uppercase}
.hero h1{color:#173B5B;font-size:30px;font-weight:800;margin:8px 0 6px}
.hero p{color:#526781;font-size:14px;margin:0 0 14px}
.pill{display:inline-block;border-radius:20px;padding:5px 12px;font-size:11px;font-weight:700;margin-right:8px}
.sp{background:#E3F7F2;border:1px solid #A8E4D5;color:#087B68}
.ip{background:#E8F2FC;border:1px solid #B9D5F1;color:#28649B}
.st{color:#172B45;font-size:22px;font-weight:800;margin:0 0 4px}
.ss{color:#718096;font-size:13px;margin-bottom:16px}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:16px}
.metric{background:#fff;border:1px solid #DCE5EF;border-radius:15px;padding:16px 18px;box-shadow:0 3px 12px rgba(25,55,85,.04)}
.ml{color:#718096;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:1px}
.mv{color:#173B5B;font-size:28px;font-weight:800;margin-top:6px}
.mn{color:#087F8C;font-size:11px;margin-top:2px}
.panel{background:#fff;border:1px solid #DCE5EF;border-radius:15px;padding:18px 20px;box-shadow:0 3px 12px rgba(25,55,85,.04)}
.panel h3{color:#203B57;font-size:17px;margin:0 0 10px}
.muted{color:#718096;font-size:13px;line-height:1.55;margin:0}
.warn{background:#FFF8E8;border:1px solid #F1D28C;border-radius:12px;padding:15px 18px;color:#79551B;font-size:13px;margin:0 0 16px}
.two{display:grid;grid-template-columns:1.15fr .85fr;gap:16px}
.eq{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.g5{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}
table{width:100%;border-collapse:collapse;font-size:13px;background:#fff;border:1px solid #DCE5EF;border-radius:12px;overflow:hidden}
th{background:#EEF3F9;color:#526781;text-align:left;padding:10px 12px;font-weight:700;border-bottom:1px solid #DCE5EF}
td{padding:11px 12px;border-bottom:1px solid #EAF0F6;color:#263B53;vertical-align:top}
tr:last-child td{border-bottom:0}
h4{color:#172B45;font-size:18px;margin:20px 0 12px}
.bar-row{display:flex;align-items:center;gap:10px;margin:12px 0;font-size:12px;color:#526781}
.bl{width:140px;text-align:right}.bt{flex:1}.bar{height:20px;background:#20A394;border-radius:3px}
.kv b{color:#203B57;font-size:14px}.kv div{color:#263B53;font-size:14px;margin:3px 0 11px}
.kv hr{border:0;border-top:1px solid #DCE5EF;margin:0 0 11px}
.mini{display:flex;gap:26px;margin:4px 0 10px}.mini .a{color:#718096;font-size:12px}.mini .b{font-size:20px;color:#173B5B;font-weight:600}
.exp{background:#fff;border:1px solid #DCE5EF;border-radius:12px;overflow:hidden}
.exp .t{padding:12px 16px;font-size:14px;font-weight:600;background:#F1F6FA;border-bottom:1px solid #DCE5EF}
.exp .c{padding:12px 16px;font-size:13px;line-height:1.75;color:#263B53}
.foot{position:absolute;left:0;right:0;bottom:0;height:42px;display:flex;justify-content:space-between;align-items:center;padding:0 46px;border-top:1px solid #DCE5EF;color:#718096;font-size:12px}
"""
WS=["Overview","Endpoint Explorer","Risk Register","Security Recommendations","Methodology"]
def top(active):
    chips="".join(f'<div class="chip {"on" if w==active else ""}">{w}</div>' for w in WS)
    return f'<div class="top"><div class="brand">🛡️ SENTINEL<span>API SECURITY CENTER</span></div><div class="chips">{chips}</div></div>'
HERO="""<div class="hero"><div class="hl">CYBERSECURITY · API ASSESSMENT · TASK 03</div><h1>API Security Command Center</h1>
<p>Monitoring endpoint coverage, reviewing response behaviour, documenting potential risks and presenting security recommendations.</p>
<span class="pill sp">● READ-ONLY ASSESSMENT</span><span class="pill ip">JSONPLACEHOLDER API</span><span class="pill sp">● ASSESSMENT COMPLETED</span></div>"""
def T(t,s): return f'<div class="st">{t}</div><div class="ss">{s}</div>'

def p_over1():
    m=[("ENDPOINTS TESTED","05","Five GET endpoint tests"),("HTTP METHOD","GET","Read-only requests"),("CONFIRMED ISSUES","00","None established"),("RISK AREAS REVIEWED","06","Includes untested controls")]
    cards="".join(f'<div class="metric"><div class="ml">{a}</div><div class="mv">{b}</div><div class="mn">{c}</div></div>' for a,b,c in m)
    bars="".join(f'<div class="bar-row"><div class="bl">{E(e[1])}</div><div class="bt"><div class="bar" style="width:{max(e[4],1.5)}%"></div></div><div style="width:30px;color:#173B5B;font-weight:600">{e[4]}</div></div>' for e in endpoints)
    return top("Overview")+HERO+T("Assessment Overview","A snapshot of the recorded API security assessment.")+f"""<div class="grid4">{cards}</div>
<div class="two"><div class="panel"><h3>Endpoint response coverage</h3><p class="muted" style="margin-bottom:8px">Number of records returned by each recorded test.</p>{bars}</div>
<div class="panel kv"><h3>Assessment profile</h3><b>Target API</b><div>{BASE_URL}</div><hr><b>Testing platform</b><div>Hoppscotch</div><hr><b>Response format</b><div>JSON</div><hr><b>Evidence available</b><div>Two recorded HTTP 200 OK responses</div></div></div>"""
def p_over2():
    return top("Overview")+T("Key assessment observations","What the recorded evidence does and does not show.")+"""
<div class="eq" style="margin-bottom:16px">
<div class="panel"><h3>✓ What was observed</h3><p class="muted" style="font-size:15px">Five GET requests returned post, user and comment data. Two supplied test records show HTTP 200 OK. The user profile response included simulated email and address fields.</p></div>
<div class="panel"><h3>◎ What remains unverified</h3><p class="muted" style="font-size:15px">Authorization, rate limiting and input validation were not tested. A full security-header review was not recorded. These areas must not be treated as confirmed vulnerabilities.</p></div></div>
<div class="warn"><b>Assessment limitation:</b> JSONPlaceholder is a public demonstration API. Unauthenticated access is expected in this environment and does not, by itself, demonstrate an authentication vulnerability.</div>
<div class="grid4" style="margin-top:20px">"""+"".join(f'<div class="metric"><div class="ml">{a}</div><div class="mv">{b}</div><div class="mn">{c}</div></div>' for a,b,c in [("TARGET","JSONPlaceholder","Public demo API"),("TOOL","Hoppscotch","Request client"),("METHOD","GET","Read-only"),("STATUS","Completed","Educational project")]).replace('font-size:28px','')+"</div>"
def p_expl():
    rows="".join(f"<tr><td>{a}</td><td>{E(b)}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td><td>{E(g)}</td></tr>" for a,b,c,d,e,f,g in endpoints)
    det="".join(f'<div class="panel" style="padding:14px 16px"><h3 style="font-size:15px;margin-bottom:6px">{E(b)}</h3><div class="mini"><div><div class="a">Test ID</div><div class="b">{a}</div></div><div><div class="a">Records</div><div class="b">{e}</div></div></div><p class="muted" style="font-size:12px">{d}</p><p style="font-size:12px;margin:8px 0 4px"><b>Status:</b> {f}</p><p class="muted" style="font-size:12px"><b style="color:#263B53">Fields:</b> {E(g)}</p></div>' for a,b,c,d,e,f,g in endpoints)
    return top("Endpoint Explorer")+T("Endpoint Explorer","Inspect the five recorded GET endpoint tests.")+f"""<table><tr><th>Test</th><th>Endpoint</th><th>Method</th><th>Purpose</th><th>Records</th><th>Status</th><th>Fields</th></tr>{rows}</table><h4>Endpoint details</h4><div class="g5">{det}</div>"""
def p_risk1():
    rows="".join(f"<tr>{''.join(f'<td>{E(x)}</td>' for x in r)}</tr>" for r in risks)
    return top("Risk Register")+T("Security Risk Register","Evidence-based observations and security control gaps.")+f"""<div class="warn">Risk status reflects the available test evidence, not a verified severity rating. No vulnerability severity has been assigned because exploitability was not established.</div>
<table style="font-size:14px"><tr><th>Risk area</th><th>Observation</th><th>Status</th><th>Testing result</th><th>Recommendation</th></tr>{rows}</table>"""
def p_risk2():
    exps="".join(f'<div class="exp"><div class="t">{E(r[0])} · {E(r[2])}</div><div class="c"><b>Observation:</b> {E(r[1])}<br><b>Evidence:</b> {E(r[3])}<br><b>Recommendation:</b> {E(r[4])}</div></div>' for r in risks)
    return top("Risk Register")+T("Understanding the results","Observation, evidence and recommendation for each risk area.")+f'<div class="g3">{exps}</div>'
def p_rec():
    cards="".join(f'<div class="panel" style="padding:16px 18px"><span class="pill sp">CONTROL {n}</span><h3 style="margin-top:10px">{h}</h3><p class="muted">{d}</p></div>' for n,h,d in recs)
    rows="".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a,b in impact)
    return top("Security Recommendations")+T("Security Recommendations","Practical controls for secure API development and deployment.")+f'<div class="g3">{cards}</div><h4>Potential business impact</h4><table><tr><th>Control</th><th>Potential business impact</th></tr>{rows}</table>'
def p_meth():
    steps=[("01 · Target selection","Selected JSONPlaceholder as a public demonstration API."),("02 · Request execution","Used Hoppscotch to send five read-only GET requests."),("03 · Response inspection","Reviewed returned JSON structures, fields and available status evidence."),("04 · Risk review","Considered authentication, authorization, data exposure, rate limiting, input validation and security headers."),("05 · Recommendations","Documented practical security controls for production API environments.")]
    st="".join(f'<div class="panel" style="padding:14px 16px"><b style="font-size:13px;color:#203B57">{a}</b><p class="muted" style="margin-top:6px;font-size:12px">{b}</p></div>' for a,b in steps)
    return top("Methodology")+T("Methodology &amp; Testing Scope","Transparent documentation of the assessment process and limitations.")+f"""<h4 style="margin-top:0">Assessment workflow</h4><div class="g5">{st}</div>
<div class="eq" style="margin-top:16px"><div class="panel"><h3>✓ Included</h3><p class="muted">• Public demo API<br>• Five read-only GET requests<br>• JSON response inspection<br>• Documentation and recommendations</p></div>
<div class="panel"><h3>× Excluded</h3><p class="muted">• Authentication bypass<br>• Authorization exploitation<br>• Destructive HTTP methods<br>• Flooding or denial-of-service tests<br>• Private or production API testing</p></div></div>
<h4>Limitations</h4><div class="panel"><p class="muted" style="font-size:14px">This is a limited educational assessment based on five recorded GET requests. It is not a full penetration test, source-code review or production security audit. Controls that were not tested remain unverified. Additional authorized testing is required before drawing conclusions about production security.</p></div>"""
pages=[p_over1,p_over2,p_expl,p_risk1,p_risk2,p_rec,p_meth]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); out=[]
        for i,fn in enumerate(pages):
            body=fn()+f'<div class="foot"><span>🛡️ <b>API SECURITY COMMAND CENTER</b> · Future Interns · Cyber Security Task 3 · Educational Assessment Dashboard</span><span>{i+1} / {len(pages)}</span></div>'
            doc=f"<html><head><meta charset='utf-8'><style>{CSS}@page{{size:1408px 896px;margin:0}}</style></head><body><div class='page'>{body}</div></body></html>"
            pg=await b.new_page(viewport={"width":1408,"height":896})
            await pg.set_content(doc); await pg.wait_for_timeout(300)
            used=await pg.evaluate("(()=>{const p=document.querySelector('.page');let m=0;for(const c of p.children){if(c.classList.contains('foot'))continue;m=Math.max(m,c.getBoundingClientRect().bottom)}return m})()")
            print(i+1,"content bottom",round(used),"(limit 854)")
            f=f"/home/claude/build/q{i}.pdf"
            await pg.pdf(path=f,width="1408px",height="896px",print_background=True,margin={"top":"0","bottom":"0","left":"0","right":"0"})
            out.append(f)
        await b.close()
    w=PdfWriter()
    for f in out:
        for pg in PdfReader(f).pages: w.add_page(pg)
    w.add_metadata({"/Title":"API Security Command Center","/Author":"Suruthi D"})
    output_path = Path(__file__).resolve().with_name("API_Security_Command_Center.pdf")
    w.write(str(output_path))
    print(f"Created: {output_path}")
    print(f"Pages: {len(w.pages)}")
asyncio.run(main())
