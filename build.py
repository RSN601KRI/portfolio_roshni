# Static site generator: edit CONTENT below, run `python3 build.py`, commit the generated .html files.
import os, html
NAME_FIRST, NAME_LAST = "Roshni", "Kumari"
EMAIL = "roshni06k2004@gmail.com"
GITHUB = "https://github.com/RSN601KRI"
LINKEDIN = "https://www.linkedin.com/in/roshnikumari1"
TWITTER = "https://x.com/rsnkyx"
YOUTUBE = "https://www.youtube.com/@roshnikum_11"
OLD = "https://roshphere.vercel.app"
IEEE = "https://ieeexplore.ieee.org/document/11590239"
SCHOLAR = "https://scholar.google.com/citations?hl=en&user=_2drRoYAAAAJ"
MEDIUM = "https://medium.com/@roshni_k06"
SUBSTACK = "https://rsnkrzx.substack.com/"
MLH = "https://top.mlh.io/2025/profiles/roshni-kumari"

IC = {
 "mail":'<path d="M2 5h20v14H2z M2 6l10 7 10-7" fill="none" stroke="currentColor" stroke-width="2"/>',
 "github":'<path d="M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.04-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.76 2.7 1.25 3.36.96.1-.75.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.28 1.19-3.09-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.78 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.83 1.19 3.09 0 4.42-2.69 5.39-5.25 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5z"/>',
 "linkedin":'<path d="M2 2h20v20H2z M7 10v8h2.5v-8z M8.2 6a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3z M11 10v8h2.5v-4.3c0-1.2 1.6-1.3 1.6 0V18h2.5v-5c0-3-3-2.9-4.1-1.4V10z" fill-rule="evenodd"/>',
 "x":'<path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.3L5.3 21H2.2l7.3-8.3L2 3h6.4l4.4 5.8zm-1.1 16.2h1.7L7.4 4.7H5.6z"/>',
 "medium":'<path d="M2 2h20v20H2z M6 8l1 .2V15l-1 .3v.2h3.4v-.2l-1-.3V9.5l2.6 6h.3l2.6-6V15l-1 .3v.2H17v-.2l-.8-.3V8.2l.8-.2V8h-2.4l-2.2 5.2L10 8H6z" fill-rule="evenodd"/>',
 "scholar":'<path d="M12 2 0 9l12 7 10-5.8V17h2V9zM5 13.2V17c0 2.2 3.1 4 7 4s7-1.8 7-4v-3.8l-7 4.1z"/>',
 "rss":'<path d="M3 3h18v18H3z M6 17a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3z M5 10v2.5a6.5 6.5 0 0 1 6.5 6.5H14A9 9 0 0 0 5 10z M5 5v2.5A11.5 11.5 0 0 1 16.5 19H19A14 14 0 0 0 5 5z" fill-rule="evenodd"/>',
}
def icon(k,href,t):
    return f'<a href="{href}" title="{t}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24">{IC[k]}</svg></a>'

PAGES=[("about","index.html"),("publications","publications.html"),("experiences","experiences.html"),("projects","projects.html"),("open-source","open-source.html"),("blog","blog.html"),("grants","grants.html"),("cv","cv.html")]

def page(slug,fname,title,body):
    nav="".join(f'<a href="{f}"{" class=on" if s==slug else ""}>{s}</a>' for s,f in PAGES)
    icons="".join([icon("mail",f"mailto:{EMAIL}","email"),icon("github",GITHUB,"GitHub"),icon("linkedin",LINKEDIN,"LinkedIn"),
                   icon("x",TWITTER,"X / Twitter"),icon("medium",MEDIUM,"Medium"),icon("scholar",SCHOLAR,"Google Scholar"),icon("rss",SUBSTACK,"Newsletter")])
    out=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | {NAME_FIRST} {NAME_LAST}</title>
<meta name="description" content="{NAME_FIRST} {NAME_LAST}: AI researcher. Explainable and trustworthy machine learning, scalable AI systems, open source.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&family=Roboto+Mono:wght@400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css"></head><body>
<header><div class="bar"><div class="icons">{icons}</div><nav>{nav}</nav></div></header>
<main>{body}</main>
<footer>open to research collaborations in explainable and trustworthy AI<br>© 2026 {NAME_FIRST} {NAME_LAST}. Hosted on GitHub Pages.</footer>
</body></html>'''
    open(fname,"w",encoding="utf-8").write(out)

def item(when,title,sub,bullets=(),tags=()):
    b="<ul>"+"".join(f"<li>{x}</li>" for x in bullets)+"</ul>" if bullets else ""
    t='<div class="tags">'+"".join(f"<span>{x}</span>" for x in tags)+"</div>" if tags else ""
    return f'<div class="item"><div class="when">{when}</div><div><h3>{title}</h3><div class="note">{sub}</div>{b}{t}</div></div>'
def card(title,sub,desc,links=(),tags=()):
    l=" · ".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n,u in links)
    t='<div class="tags">'+"".join(f"<span>{x}</span>" for x in tags)+"</div>" if tags else ""
    return f'<div class="card"><h3>{title}</h3><div class="note">{sub}</div><p>{desc}</p>{l}{t}</div>'

# ---------------- ABOUT ----------------
def L(t,u): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
NEWS=[
("2026","My paper was <b>accepted for presentation and publication at ICCNCT 2026</b> (6th International Conference on Computer Networks and Inventive Communication Technologies), with the IEEE Xplore listing "+L("here",IEEE)+"."),
("Nov 2026","My paper <i>Explainable and Generalizable Machine Learning for Disease Diagnosis: A Cross-Domain Comparative Review</i> was <b>accepted at OPPA 2026</b> (iSAI-NLP 2026)."),
("Sep 2026","Wrapped up my internship at "+L("Weatherford","https://www.weatherford.com")+" in Mumbai, where AI-assisted UI test development cut test effort by 83%."),
("Aug 2026","Graduated with a <b>B.Tech in Computer Science &amp; Engineering</b> from Galgotias University (CGPA 8.5/10)."),
("2025","Named an "+L("MLH Top 50 Global Hacker",MLH)+"."),
("2025","Selected as a <b>BASIS AI Policy Fellow</b> and a <b>Linux Foundation LiFT Scholar</b>; received the "+L("AWS re:Invent",'https://reinvent.awsevents.com/')+" All Builders Welcome Grant."),
("2025","Attended the "+L("World Bank Youth Summit",'https://www.wbginstitute.org/')+" on Public Institutions Development as a Fellow Delegate."),
("2025","Became an "+L("AWS Cloud Captain",'https://www.meetup.com/aws-cloud-club-at-galgotias-university/')+", leading a 50+ member technical community."),
]
about=f"""<h1><b>{NAME_FIRST}</b> {NAME_LAST}</h1><p class="sub">AI researcher: explainable, trustworthy and scalable machine learning</p>
<div class="about"><div>
<p>I am an <b>AI researcher and engineer</b> (B.Tech in Computer Science, <b>Galgotias University</b>) working on <b>explainable and generalizable machine learning</b>, <b>trustworthy AI</b>, <b>representation learning</b> and <b>scalable AI systems</b>. My research includes a cross-domain review of explainable ML for disease diagnosis, accepted at <b>OPPA 2026</b>, a paper accepted at <b>ICCNCT 2026</b>, and a second paper accepted at <b>ICCNCT 2026</b>.</p>
<p>Alongside research I build and ship: CNN models in PyTorch and CUDA (<b>Udacity, Accenture</b>), LLM prompt and agent systems (<b>Scogo AI</b>), and AI-assisted test automation that cut test effort by 83% (<b>Weatherford</b>). I also contribute to open source, including <b>Google Gemini CLI</b> and <b>OWASP Nettacker</b>.</p>
<p>I am an <b>MLH Top 50 Global Hacker (2025)</b>, an <b>AWS AI/ML Scholar (Top 9 in India)</b>, a <b>BASIS AI Policy Fellow</b> and a <b>LiFT Scholar</b>, and a Fellow of the {L("European Network of AI Safety",'https://www.enais.co/')}, {L("Berkeley AI Safety Initiative",'https://berkeleyaisafety.com/')} and <b>AISES</b>, where I explored AI as a socio-technical system embedded in industry and society.</p>
<p>My research interests: <b>Machine Learning Foundations</b>, <b>Explainable &amp; Trustworthy AI</b>, <b>Data-Driven Decision Systems</b>, <b>Applied Deep Learning</b> and <b>AI Policy &amp; Safety</b>. I write a {L("newsletter",SUBSTACK)} on AI and tech. My earlier portfolio is at {L("roshphere.vercel.app",OLD)}.</p>
</div><div class="photo"><img src="assets/img/profile.jpg" alt="{NAME_FIRST} {NAME_LAST}">
<div class="mono">Lucknow, India<br>{EMAIL}</div></div></div>
<h2>news</h2><table class="news">{"".join(f"<tr><td>{d}</td><td>{t}</td></tr>" for d,t in NEWS)}</table>"""
page("about","index.html","About",about)

# ---------------- PUBLICATIONS ----------------
pub=f'<h1>publications</h1><p class="sub">Peer-reviewed research. Full list on {L("Google Scholar",SCHOLAR)}. Also on {L("LinkedIn",LINKEDIN)} and {L("GitHub",GITHUB)}.</p>'+"".join([
item("2026","Explainable and Generalizable Machine Learning for Disease Diagnosis: A Cross-Domain Comparative Review","OPPA 2026 (Opportunities for Pioneering Practices in AI), iSAI-NLP 2026. Accepted for presentation and inclusion in the proceedings.",
 ["Status: accepted (notification 9 Nov 2026); camera-ready in preparation."],["Explainable AI","Disease diagnosis","Review"]),
item("2026","Paper accepted at ICCNCT 2026","6th International Conference on Computer Networks and Inventive Communication Technologies (ICCNCT 2026), IEEE. Accepted for presentation and publication.",  # TODO: add the exact paper title and co-authors
 ["Status: accepted; final submission in IEEE conference format. IEEE Xplore Document No. 11590239.",L("Read on IEEE Xplore",IEEE)+" · "+L("Google Scholar profile",SCHOLAR)],["IEEE","Computer networks","Accepted"]),
])+'<h2>writing &amp; launches</h2>'+"".join([
item("Ongoing","Newsletter, articles and podcasts","Substack, Medium, YouTube",["Authored newsletters, technical articles and podcasts for a learning community of 60+ members: "+L("Substack",SUBSTACK)+", "+L("Medium",MEDIUM)+", "+L("YouTube",YOUTUBE)+"."]),
item("2025","Product launches","Peerlist, Product Hunt",["Launched AI products on Peerlist and "+L("Product Hunt","https://www.producthunt.com/posts/budgetlyzer")+", earning 11K+ impressions and 50+ votes."]),
])
page("publications","publications.html","Publications",pub)

# ---------------- EXPERIENCES ----------------
exp='<h1>experiences</h1><p class="sub">Research and industry experience in AI/ML.</p>'+"".join([
item("Jul 2026 – Sep 2026","AI Engineer (Summer Intern), Weatherford","Mumbai, Maharashtra",
 ["Designed an AI-assisted UI test development solution using GitHub Copilot and Playwright.","Automated execution and validation of 9 ESP sensitivity scenarios for regression testing.","Reduced test development effort by 83%, saving 200 hours across 20 complex test cases."],["Playwright","GitHub Copilot","Test automation"]),
item("Jun 2025 – Jul 2025","Prompt Engineer, "+L("Scogo AI","https://scogo.ai"),"Remote",
 ["Engineered LLM prompt systems using structured and algorithmic approaches, improving agent response accuracy by 35%.","Designed 5+ scalable prompt templates and built a testing framework that improved system efficiency by 30%."],["LLMs","Prompt engineering","Agents"]),
item("Jun 2024 – Oct 2024","AI/ML Research Scholar, "+L("Udacity (Accenture)","https://www.udacity.com/scholarships/aws-ai-ml-scholarship-program"),"Remote",
 ["Developed and trained CNN-based image classifiers in PyTorch with CUDA, reducing training time by 40%.","Increased model accuracy by 17% through algorithmic and data structure optimizations and systematic parameter tuning.","Contributed to AI solution design, improving deployment efficiency by 25%."],["PyTorch","CUDA","CNN"]),
])+'<h2>education</h2>'+item("Oct 2022 – Aug 2026","B.Tech, Computer Science &amp; Engineering","Galgotias University, Greater Noida. CGPA 8.5/10",
 ["Coursework: Machine Learning, Deep Learning, Data Structures and Algorithms, Distributed Systems, Cloud Computing, AI Systems."])
exp+='<h2>leadership &amp; community</h2>'+"".join([
item("2025","AWS Cloud Captain","",["Led a technical community of 50+ members and delivered workshops on cloud computing and AI tools."]),
item("Ongoing","Microsoft Learn Student Ambassador","",["Event host for student developer communities."]),
item("2025","Fellowships","",["BASIS AI Policy Fellow, LiFT Scholar, World Bank Fellow Delegate; Fellow of ENAIS, Berkeley AI Safety Initiative and AISES."]),
])
exp+='<h2>skills</h2><div class="cards">'+"".join(card(a,"",b) for a,b in [
("Languages","Python, JavaScript, C++, Java, SQL"),("AI / ML","Machine Learning, Deep Learning, NLP, LLMs, GPT-4, PyTorch, LSTM, CNN, explainable AI, model evaluation"),
("Data &amp; Systems","Pandas, NumPy, Scikit-learn, PostgreSQL, MongoDB, BigQuery, distributed systems"),
("Tools &amp; Cloud","Docker, Kubernetes, AWS (EC2, S3), Git, FastAPI, React, Node.js, Prometheus, Grafana")])+'</div>'
exp+='<h2>certifications</h2><p>'+" · ".join([L("Oracle Cloud Infrastructure Generative AI Professional","https://catalog-education.oracle.com/ords/certview/sharebadge?id=D00A30F85F363C8E81C269EB563AA56FC4A423408ECEE9549965759C28D989BD"),L("Google 5-Day AI Agents Intensive (Kaggle)","https://www.kaggle.com/certification/badges/rsn6011kri/105"),"AWS Academy Cloud Architecting","AWS Academy Data Engineering","Postman API Fundamentals Student Expert"])+'</p>'
page("experiences","experiences.html","Experiences",exp)

# ---------------- PROJECTS ----------------
proj='<h1>projects</h1><p class="sub">Selected projects.</p><div class="cards">'+"".join([
card("AMD LLM Navigator Engine","Electron, Python, ROCm, Groq API, Exa API","Desktop app that detects AMD hardware (GPU, VRAM, ROCm, CPU, RAM) and recommends compatible LLMs for local inference. A compatibility engine scores models 0–100 and generates ROCm-optimized llama.cpp launch scripts.",[("GitHub","https://github.com/RSN601KRI/LLM-Navigator")],["Local LLMs","ROCm"]),
card("DemandPulse: AI Forecasting Insights","Python, LSTM, FastAPI, React, AWS","Time-series forecasting with over 95% accuracy, reducing stockouts by 30% and excess inventory by 25%, with real-time insights for supply chain decisions.",[("Live demo","https://demandpulse-sable.vercel.app/"),("GitHub","https://github.com/RSN601KRI/Demand-Pulse")],["LSTM","Forecasting"]),
card("DecentrifyLabs: AI Memory Infrastructure","Web3, DAO systems, zero-knowledge","Web3 product strategy and governance frameworks including DAO tooling, tokenomics and decentralized identity, plus ecosystem research and GTM strategy.",[("Live demo","https://www.decentrifylabs.com/")],["Web3","Strategy"]),
card("Budgetlyzer","Python, OpenAI API, React.js, Payman SDK","AI budgeting tool that automates 85% of financial tracking and improves forecasting accuracy by 30%, with 90% automated expense categorization.",[("Live demo","https://budgetlyzer.vercel.app/")],["Fintech","LLMs"]),
])+'</div>'
page("projects","projects.html","Projects",proj)

# ---------------- OPEN SOURCE ----------------
G="https://github.com/"
oss='<h1>open-source</h1><p class="sub">Contributions and community projects.</p>'+"".join([
item("Google Gemini CLI","Contributor","",[L("Issue #21604",G+"google-gemini/gemini-cli/issues/21604")+" (onboarding gaps) and "+L("Issue #23410",G+"google-gemini/gemini-cli/issues/23410")+" (case-sensitivity bug).",L("PR #23432",G+"google-gemini/gemini-cli/pull/23432")+" improving documentation consistency and cross-platform reliability."]),
item("OWASP Nettacker","Contributor","",[L("Issue #1394",G+"OWASP/Nettacker/issues/1394")+": CSV stabilization, SIEM-compatible JSON schema and Markdown export to improve reporting reliability and security workflows."]),
item("C4GT AI Mentorship System","Contributor","",["Built a modular NLP-based chatbot with user profile and backend integration (Frappe APIs): "+L("issue",G+"reapbenefit/virtualmentorship_c4gt/issues/1")+"."]),
item("Codebooter","Contributor","",["UI responsiveness and front-page improvements: "+L("PR #12",G+"CodeBooter/CodeBooter-Main/pull/12")+"."]),
item("CyberCell","Contributor","",["Countdown feature and responsive UI: "+L("PR #29",G+"CyberCellGu/CyberCell/pull/29")+"."]),
])
page("open-source","open-source.html","Open source",oss)

# ---------------- BLOG ----------------
POSTS=[
("AI Unveiled: Smarter Tech, Bolder Futures","Substack newsletter",SUBSTACK,"My newsletter on AI and tech: insights that simplify the complex and what smarter technologies mean for you."),
("Paper2Code: turning machine learning papers into code","Substack","https://rsnkrzx.substack.com/p/paper2code-turning-machine-learning","On turning machine learning research papers into working code."),
("The AI Independence Movement: Why the Next Generation of Intelligence Must Be Decentralized","HackerNoon","https://hackernoon.com/the-ai-independence-movement-why-the-next-generation-of-intelligence-must-be-decentralized","Why the next generation of AI should be decentralized."),
("From Niche Experiment to Mainstream On-Ramp: Your Phone Is the Wallet (Solana)","Medium","https://medium.com/@roshni_k06/from-niche-experiment-to-mainstream-on-ramp-your-phone-is-the-wallet-solana-3ca2c6485d77","Solana's move from a niche experiment to a mainstream on-ramp."),
("The Solana Toolbox: How Dev Tools Are Fueling the Ecosystem's Hypergrowth and What's Next","Medium","https://medium.com/@roshni_k06/the-solana-toolbox-how-dev-tools-are-fueling-the-ecosystems-hypergrowth-and-what-s-next-fbfd73b1651c","How developer tools are driving Solana's growth."),
("XDCBot: Powering AI Trading for RWA Tokens with StorX's Decentralized Edge","Medium (StorX Network)","https://medium.com/storx-network/xdcbot-powering-ai-trading-for-rwa-tokens-with-storxs-decentralized-edge-21160f670415","AI-powered trading for RWA tokens on a decentralized edge."),
("Complete Tutorial on HyperLogLog in Redis","GeeksforGeeks","https://www.geeksforgeeks.org/system-design/complete-tutorial-on-hyperloglog-in-redis/","A system design tutorial on the HyperLogLog data structure in Redis."),
]
blog=f'<h1>blog</h1><p class="sub">Newsletters, technical articles and tutorials on AI and tech. Subscribe on {L("Substack",SUBSTACK)}, read on {L("Medium",MEDIUM)} or watch on {L("YouTube",YOUTUBE)}.</p><div class="cards">'+"".join(card(t,p,s,[("Read article",u)]) for t,p,u,s in POSTS)+'</div>'
page("blog","blog.html","Blog",blog)

# ---------------- GRANTS ----------------
gr='<h1>grants</h1><p class="sub">Grants, scholarships, fellowships and awards.</p>'+"".join([
item("2025","AWS re:Invent All Builders Welcome Grant","",[L("reinvent.awsevents.com","https://reinvent.awsevents.com/")]),
item("2025","AWS AI/ML Scholar","Top 9 in India",[L("Scholarship program","https://www.udacity.com/scholarships/aws-ai-ml-scholarship-program")]),
item("2025","Linux Foundation LiFT Scholar","",[]),
item("2025","BASIS AI Policy Fellow","",[]),
item("2025","MLH Top 50 Global Hacker","",[L("MLH profile",MLH)]),
item("2025","World Bank Fellow Delegate","Youth Summit on Public Institutions Development",[L("wbginstitute.org","https://www.wbginstitute.org/")]),
item("Hackathons","Awards","",["Top 10 Finalist, Google Build with India","Winner, "+L("Payman AI Hackathon","https://paymanai.com")+" ($100)","PAN India Hackathon Champion; Winner, Dexterix Hackathon (INR 21K)","Top 20 Finalist, "+L("Unleash LLM Innovation Challenge","https://unleashllm.in/"),"Snowflake GenAI Finalist; GFG Adobe GenAI Top 5"]),
])
page("grants","grants.html","Grants",gr)

# ---------------- CV ----------------
cv=f'<h1>cv</h1><p class="sub"><a href="assets/pdf/Roshni_Kumari_CV.pdf" download>Download PDF</a> · {L("roshni.cv","https://roshni.cv/")} · {L("Google Scholar",SCHOLAR)} · {L("Earlier portfolio",OLD)}</p><iframe src="assets/pdf/Roshni_Kumari_CV.pdf" title="CV"></iframe><p class="note">This CV PDF is a copy of your uploaded CV. Replace assets/pdf/Roshni_Kumari_CV.pdf when you update it.</p>'
page("cv","cv.html","CV",cv)
print("built")
