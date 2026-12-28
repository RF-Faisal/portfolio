"""Render the academic portfolio's static HTML pages. No dependencies required."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
NAME = "M Rayhan Ferdous Faisal"
BASE = "https://rf-faisal.github.io/portfolio/"
EMAIL = "ferdous.faisal07@gmail.com"
SCHOLAR = "https://scholar.google.com/citations?user=rqjQN6wAAAAJ"
GITHUB = "https://github.com/RF-Faisal"
LINKEDIN = "https://www.linkedin.com/in/rf-faisal/"
UVC_PAPER = "https://doi.org/10.1109/ACCESS.2022.3163243"
ASSIST_PAPER = "https://doi.org/10.1109/QPAIN66474.2025.11171861"
UVC_NEWS = "https://www.thedailystar.net/star-youth/news/robot-built-mist-students-brings-glory-bangladesh-2061577"
ROVER_NEWS = "https://www.thedailystar.net/star-youth/news/mists-mongol-barota-tops-the-prestigious-university-rover-challenge-2021-bracu-ranks-4th-2107697"
UVC_VIDEO = "https://youtu.be/hXhjbASMYH0"
ROVER_VIDEO = "https://youtu.be/wBwTMOv7OeM"
ASSIST_VIDEO = "https://www.youtube.com/watch?v=BgpGymms6A8"

def link(href, label, cls=""):
    return f'<a class="{cls}" href="{escape(href, quote=True)}">{escape(label)}</a>'

def external(href, label, cls="text-link"):
    return link(href, label + " ↗", cls)

def asset(p, path):
    return p + "assets/" + path

def photo(p, path, alt, cls="", eager=False):
    return f'<img class="{cls}" src="{asset(p, "images/" + path)}" alt="{escape(alt, quote=True)}" loading="{"eager" if eager else "lazy"}" decoding="async">'

def page(path, label, description, body, canonical=None):
    p = "" if path == "" else "../"
    nav = [("", "About"), ("projects/", "Research"), ("publications/", "Publications"), ("resume/", "CV"), ("achievements/", "Honors"), ("leadership/", "Service"), ("contact/", "Contact")]
    active = "" if path == "about/" else path
    nav_html = "\n".join(f'<a href="{p + target or "./"}"'+(' aria-current="page"' if active == target else '')+f'>{text}</a>' for target,text in nav)
    title = NAME + " | Robotics, Sensing & Health AI" if active == "" else label + " | " + NAME
    canonical = BASE + (path if canonical is None else canonical)
    h = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description, quote=True)}">
  <meta name="theme-color" content="#f8f7f3">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(title, quote=True)}">
  <meta property="og:description" content="{escape(description, quote=True)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{BASE}assets/images/profile.jpg">
  <title>{escape(title)}</title>
  <link rel="icon" href="{asset(p, 'images/profile.jpg')}">
  <link rel="stylesheet" href="{asset(p,'css/style.css')}?v=20261228">
  <script src="{asset(p,'js/main.js')}?v=20261228" defer></script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="{p or './'}"><span class="monogram">RF<span>.</span></span><span class="brand-name">Rayhan Faisal</span></a>
      <nav class="nav" aria-label="Main navigation">
        {nav_html}
      </nav>
    </div>
  </header>
  <main class="container" id="main">
    {body(p)}
  </main>
  <footer class="site-footer">
    <div class="footer-inner">
      <div><strong>{NAME}</strong><br><span>Dhaka, Bangladesh · Software Engineer</span></div>
      <div class="footer-links">
        {link("mailto:" + EMAIL, "Email")} {link(SCHOLAR, "Google Scholar")} {link(GITHUB, "GitHub")} {link(LINKEDIN, "LinkedIn")}
      </div>
      <small>© <span id="year">2026</span> {NAME}</small>
    </div>
  </footer>
</body>
</html>
'''
    filename = ROOT / path / "index.html"
    filename.parent.mkdir(parents=True, exist_ok=True)
    filename.write_text(h, encoding="utf-8")

def section_head(title, subtitle=""):
    return f'<div class="section-heading"><h2>{title}</h2>{f"<p>{subtitle}</p>" if subtitle else ""}</div>'

def intro(title, description, extra=""):
    return f'<section class="page-intro"><h1>{title}</h1><p class="intro-copy">{description}</p>{extra}</section>'

def tags(items):
    return '<ul class="tags" aria-label="Methods and topics">' + "".join(f"<li>{escape(t)}</li>" for t in items) + '</ul>'

PAPERS = [
    ("2025", "Peer-reviewed conference paper", "A Multi-Modal Assistive Robot Navigation System for Physically Impaired Users", "IEEE QPAIN 2025", ASSIST_PAPER, "Assistive robotics using multiple input modalities and a caregiver-facing remote interface.", "assistive"),
    ("2022", "Peer-reviewed journal article", "UVC-PURGE: A Novel Cost-Effective Disinfection Robot for Combating COVID-19 Pandemic", "IEEE Access, vol. 10, pp. 37613–37634", UVC_PAPER, "A cost-effective disinfecting robot with remote operation and indoor navigation safety features.", "uvc"),
    ("", "Manuscript under review", "A Novel Hybrid Framework of Attentive GRU-DenseNet and ViT-DenseNet for Thoracic Disease Detection", "Healthcare Technology Letters (IET) · submitted manuscript", "", "Multi-label chest X-ray classification addressing class imbalance and heterogeneous datasets.", "thesis"),
]

def paper_rows(p, full=False):
    rows = []
    for year,status,title,venue,url,description,anchor in PAPERS:
        year_html = f'<span>{year}</span>' if year else '<span class="review-year">In review</span>'
        links = [external(url, "DOI / paper")] if url else []
        links.append(link(p+"projects/#"+anchor, "Research details →", "text-link"))
        rows.append(f'<article class="paper"><div class="paper-year">{year_html}</div><div><div class="paper-status">{status}</div><h3>{escape(title)}</h3><p class="venue">{escape(venue)}</p>{f"<p>{escape(description)}</p>" if full else ""}<div class="inline-links">{"".join(links)}</div></div></article>')
    return '<div class="paper-list">' + "".join(rows) + '</div>'

def home(p):
    return f'''
<section class="hero">
  <div class="hero-copy">
    <div class="eyebrow">Software engineer · research &amp; development</div>
    <h1>M Rayhan<br>Ferdous Faisal<span class="accent">.</span></h1>
    <p class="hero-line">Robotics, intelligent sensing &amp; health AI</p>
    <p class="intro-copy">I work on reliable sensing and intelligent systems, from autonomous robots operating in uncertain environments to health software that connects wearable devices and smartphones.</p>
    <p class="affiliation">Software Engineer, Samsung R&amp;D Institute Bangladesh<br>B.Sc. in Computer Science and Engineering, MIST · 2024</p>
    <div class="hero-actions">
      {link(p+"projects/", "Explore research →", "button primary")} {link(p+"resume/", "View CV", "button secondary")}
    </div>
    <div class="inline-links profile-links">{link(SCHOLAR, "Google Scholar ↗", "text-link")} {link(GITHUB, "GitHub ↗", "text-link")} {link(LINKEDIN, "LinkedIn ↗", "text-link")} {link("mailto:"+EMAIL, "Email", "text-link")}</div>
  </div>
  <figure class="hero-portrait">
    {photo(p, "profile.jpg", "Portrait of M Rayhan Ferdous Faisal", eager=True)}
    <figcaption><span>Based in Dhaka, Bangladesh</span><span>Engineer &amp; researcher</span></figcaption>
  </figure>
</section>
<section class="proof-strip" aria-label="Selected achievements">
  <a href="{p}achievements/#urc"><strong>1st</strong><span>University Rover Challenge</span><small>Global team champion · 2021</small></a>
  <a href="{p}publications/"><strong>2</strong><span>Peer-reviewed publications</span><small>IEEE Access &amp; IEEE QPAIN</small></a>
  <a href="{p}achievements/#icpc"><strong>17th</strong><span>ICPC Asia West Final</span><small>Best continental result</small></a>
  <a href="{p}projects/#thesis"><strong>0.8473</strong><span>Mean AUROC</span><small>DLANet thesis · 14 disease classes</small></a>
</section>
<section class="section-block">
  {section_head("Research interests", "How can intelligent systems remain useful and reliable when sensing is incomplete, noisy or constrained?")}
  <div class="interest-grid">
    <article class="interest"><span class="kicker">Robotics &amp; autonomy</span><h3>Perception under uncertainty</h3><p>Multimodal perception, sensor fusion, localization and decision making for mobile robots in challenging environments. I am particularly interested in robust navigation and resource-efficient embodied AI.</p>{link(p+"projects/#rover", "Related work: rover autonomy →", "text-link")}</article>
    <article class="interest"><span class="kicker">Wearables &amp; health AI</span><h3>Intelligent sensing for human health</h3><p>Unobtrusive wearable sensing, physiological signal quality, multimodal learning and reliable health monitoring. I want to explore sensing systems that remain useful in everyday conditions.</p>{link(p+"projects/#health", "Related work: health systems →", "text-link")}</article>
  </div>
</section>
<section class="section-block">
  <div class="section-heading paired"><div><h2>Selected research</h2><p>Research and engineering across real-world systems.</p></div>{link(p+"projects/", "All research →", "text-link")}</div>
  <div class="feature-grid">
    <article class="feature-card">
      <a class="feature-media" href="{p}projects/#rover">{photo(p, "achievements/mongol_barota.jpg", "MIST Mongol Barota rover team")}</a>
      <div class="feature-body"><span class="kicker">Field robotics · 2021–2023</span><h3><a href="{p}projects/#rover">Mongol Barota Mars Rover</a></h3><p>Integrated GNSS, IMU, LiDAR and RGB-D sensing into ROS autonomy. Worked on localization, mapping and safe navigation across uneven terrain.</p><div class="feature-result">URC 2021 champion · ARC 2022 third place</div>{link(p+"projects/#rover", "Project details →", "text-link")}</div>
    </article>
    <article class="feature-card">
      <a class="feature-media" href="{p}projects/#uvc">{photo(p, "achievements/uvc_purge.jpg", "Team UVC-PURGE with the disinfection robot")}</a>
      <div class="feature-body"><span class="kicker">Medical robotics · 2020–2021</span><h3><a href="{p}projects/#uvc">UVC-PURGE</a></h3><p>Designed the circuit board and implemented sonar obstacle and stair-edge detection for a low-cost disinfection robot.</p><div class="feature-result">UK-RAS Application Category Winner · IEEE Access</div>{link(p+"projects/#uvc", "Project details →", "text-link")}</div>
    </article>
  </div>
  <div class="compact-grid">
    <article class="compact-card"><span class="kicker">Medical imaging</span><h3><a href="{p}projects/#thesis">Thoracic disease classification</a></h3><p>DenseNet, GRU, attention and ViT for multi-label chest X-ray classification. Undergraduate thesis, manuscript under review.</p>{link(p+"projects/#thesis", "Methods and results →", "text-link")}</article>
    <article class="compact-card"><span class="kicker">Assistive robotics</span><h3><a href="{p}projects/#assistive">Hands-free robot navigation</a></h3><p>Head orientation, voice commands and caregiver control for physically impaired users. Published at IEEE QPAIN 2025.</p>{link(p+"projects/#assistive", "Project details →", "text-link")}</article>
  </div>
</section>
<section class="section-block">
  <div class="section-heading paired"><div><h2>Publications</h2><p>Peer-reviewed work and current manuscript.</p></div>{link(p+"publications/", "Publication list →", "text-link")}</div>
  {paper_rows(p)}
</section>
<section class="section-block final-section">
  <div class="section-heading paired"><div><h2>Beyond research</h2><p>Competitive programming, mathematics and technical mentorship.</p></div>{link(p+"achievements/", "Honors →", "text-link")}</div>
  <div class="two-col-text"><p>Three-time ICPC Asia West Continent Finalist and four-time ICPC Dhaka Regionalist. Placed 6th in the Dhaka North round of the National Undergraduate Mathematical Olympiad.</p><p>Former President of the MIST Math Olympiad Club and General Secretary of the MIST Computer Club. Served as a problem setter, instructor and Olympiad judge.{link(p+"leadership/", "Leadership and service →", "text-link block-link")}</p></div>
</section>'''

def case(p, ident, kicker, title, summary, image_data, facts, contributions, conclusion, methods, links):
    image_html = f'<figure class="case-figure">{photo(p,*image_data)}<figcaption>{escape(image_data[1])}</figcaption></figure>' if image_data else ""
    facts_html = '<dl class="fact-list">' + ''.join(f'<div><dt>{escape(k)}</dt><dd>{escape(v)}</dd></div>' for k,v in facts) + '</dl>'
    bullet_html = ''.join(f'<li>{escape(x)}</li>' for x in contributions)
    return f'''<article class="research-case" id="{ident}">
      <div class="case-top"><div><span class="kicker">{kicker}</span><h2>{title}</h2><p class="case-summary">{summary}</p></div>{facts_html}</div>
      {image_html}
      <div class="case-details"><div><h3>My work</h3><ul class="bullet-list">{bullet_html}</ul></div><div><h3>Outcome and research lessons</h3><p>{conclusion}</p></div></div>
      {tags(methods)}
      <div class="inline-links">{''.join(links)}</div>
    </article>'''

def projects(p):
    return intro("Research &amp; projects", "My work spans autonomous systems, medical and assistive robotics, medical imaging and production wearable health software. Each project distinguishes my own work from the team's broader outcomes.") + f'''
    <nav class="jump-nav" aria-label="Jump to a project">{link("#rover","Rover autonomy")}{link("#uvc","UVC-PURGE")}{link("#thesis","Thoracic disease")}{link("#assistive","Assistive robot")}{link("#health","Health systems")}</nav>
    {case(p,"rover","Autonomous systems · 2021–2023","Mongol Barota Mars Rover","A student rover developed to navigate simulated Martian terrain, combining autonomous navigation with manual operation.",("achievements/mongol_barota.jpg","MIST Mongol Barota team at University Rover Challenge 2021"),[("Role","Electrical & software subteams; later autonomy lead"),("Team results","URC 2021 global champion; ARC 2022 third place"),("Platform","ROS Navigation Stack")],["Worked on Li-Po power distribution, voltage conversion and protection circuitry before moving to software.","Integrated GPS, IMU, LiDAR and ZED2 RGB-D sensing for EKF-based localization and SLAM.","Worked on waypoint navigation, global and local planning, obstacle avoidance and switching between autonomous and manual control."],"Uneven terrain exposed localization drift and unstable mapping. Adjusting GNSS configuration and combining RGB-D depth with LiDAR helped, but the experience motivated my interest in robust autonomy under uncertain sensing.",["ROS","EKF","SLAM","LiDAR","RGB-D","GPS / IMU"],[external(ROVER_VIDEO,"Rover demonstration"),external(ROVER_NEWS,"URC news coverage")])}
    {case(p,"uvc","Medical robotics · 2020–2021","UVC-PURGE","A cost-effective mobile disinfection robot designed during the COVID-19 pandemic for remote and semi-autonomous operation in indoor environments.",("achievements/uvc_purge.jpg","Team UVC-PURGE with the medical disinfection robot"),[("Supervisor","Dr. Muhammad Nazrul Islam"),("Recognition","UK-RAS Medical Robotics Challenge, application category winner"),("Publication","IEEE Access, 2022")],["Designed the circuit board and programmed the Arduino-based sensor and control system.","Implemented sonar obstacle avoidance and stair-edge detection using eight ultrasonic sensors.","Worked on subsystem integration and supported broader disinfection and usability evaluation."],"Indoor trials showed that the initial 50 cm stopping threshold was too conservative. A 15 cm threshold enabled more practical movement in the tested setting. The project taught me to balance safety with usability through hardware testing.",["Arduino","Raspberry Pi","Ultrasonic sensing","Embedded control"],[external(UVC_PAPER,"IEEE Access paper"),external(UVC_VIDEO,"Robot demonstration"),external(UVC_NEWS,"News coverage")])}
    {case(p,"thesis","Undergraduate thesis · 2023–2024","Multi-label thoracic disease detection","A study of hybrid neural architectures for identifying multiple thoracic disease labels from chest X-rays, where class imbalance and dataset variability complicate learning.",None,[("Supervisor","Dr. Muhammad Nazrul Islam"),("Datasets","NIH ChestX-ray14 and CheXpert"),("DLANet result","Mean AUROC 0.8473 across 14 disease classes"),("Status","Manuscript under review")],["Investigated multi-label classification using DenseNet121, GRU and attention-based modeling, alongside a ViT–DenseNet hybrid framework.","Used focal loss to mitigate class imbalance and evaluated model discrimination across disease classes.","Examined class activation heatmaps to interpret regions influencing model predictions."],"DLANet achieved a mean AUROC of 0.8473 across 14 disease classes in the study. The result is an experimental classification metric, not a clinical validation claim. This work strengthened my interest in model reliability and interpretable medical AI.",["DenseNet121","GRU","Attention","ViT","Focal loss","AUROC"],[link(p+"publications/","Publication status →","text-link")])}
    {case(p,"assistive","Assistive robotics · 2023–2024","Multi-modal assistive robot navigation","A capstone system exploring hands-free navigation for physically impaired users using multiple control modalities and remote caregiver assistance.",None,[("Supervisor","Prof. M. Akhtaruzzaman"),("Publication","IEEE QPAIN, 2025"),("Control modes","Head orientation, voice and wireless control")],["Implemented vision-based head orientation detection and gesture-to-motion control using face tracking.","Integrated a web interface that allows remote caregiver monitoring and assistance.","Supported evaluation of the system against conventional joystick control."],"The evaluation highlighted the trade-offs between hands-free interaction and navigation efficiency. In a small study with student participants, head-based control was slower than joystick control, motivating future work on responsiveness and user adaptation.",["Computer vision","Head pose","Human–robot interaction","Web control"],[external(ASSIST_PAPER,"IEEE QPAIN paper"),external(ASSIST_VIDEO,"System demonstration")])}
    {case(p,"health","Professional engineering · 2026–present","Wearable health systems","Application-level work on Samsung Health Monitor, a regulated Software as a Medical Device product that supports health measurement workflows across mobile and wearable devices.",None,[("Affiliation","Samsung R&D Institute Bangladesh"),("Role","Level 2 Software Engineer"),("Scope","Application software and cross-device reliability")],["Develop and maintain Android and Wear OS functionality for sleep apnea, ECG and blood pressure workflows.","Support application and plugin compatibility across smartphones, Galaxy Watch and Galaxy Ring.","Work on software reliability, data handling and user experience under medical-data and privacy requirements."],"This experience motivates my interest in reliable, everyday physiological sensing and resource-conscious health AI. My professional responsibilities are at the software and integration layer, rather than the underlying diagnostic algorithms.",["Android","Kotlin","Wear OS","SaMD","Cross-device integration"],[link(p+"resume/#experience","Professional experience →","text-link")])}
    <section class="section-block final-section"><div class="section-heading"><h2>Additional engineering projects</h2><p>Earlier coursework and systems development.</p></div><div class="compact-grid">
      <article class="compact-card"><span class="kicker">Database project · 2022</span><h3>MCC Virtual Assistant</h3><p>Built a database project using Oracle Database and a Bootstrap frontend.</p>{tags(["Oracle Database","Bootstrap","Database design"])}</article>
      <article class="compact-card"><span class="kicker">Embedded systems</span><h3>Universal Remote Cloner</h3><p>Developed a microprocessor and microcontroller system to capture, store and replay infrared signals.</p>{tags(["Microcontrollers","Infrared","Embedded systems"])}</article>
    </div></section>'''

def publications(p):
    return intro("Publications", "Two peer-reviewed publications in medical and assistive robotics, plus an undergraduate thesis manuscript under review.", f'<div class="inline-links">{external(SCHOLAR,"Google Scholar profile")}</div>') + f'<section class="section-block">{paper_rows(p,True)}</section><section class="callout"><h2>Research context</h2><p>See individual project pages for my technical contributions, methods, experimental results and demonstration videos.</p>{link(p+"projects/","Explore research →","button primary")}</section>'

def item(title, meta, bullets):
    return f'<article class="cv-item"><h3>{title}</h3><p class="meta">{meta}</p><ul class="bullet-list">{"".join(f"<li>{x}</li>" for x in bullets)}</ul></article>'

def cv(p):
    return intro("Curriculum vitae", "Research, education, experience, publications and selected honors.", f'<div class="hero-actions">{link("mailto:"+EMAIL,"Email","button secondary")} <button class="button primary print-button" type="button" hidden>Print / save as PDF</button></div><noscript><p>Use your browser’s Print command to save this page as a PDF.</p></noscript>') + f'''
    <div class="print-name"><h1>{NAME}</h1><p>{EMAIL} · {BASE}</p></div>
    <nav class="jump-nav" aria-label="CV sections">{link("#education","Education")}{link("#research","Research")}{link("#papers","Publications")}{link("#experience","Experience")}{link("#honors","Honors")}{link("#skills","Skills")}{link("#service","Service")}</nav>
    <section class="cv-section" id="education"><h2>Education</h2>{item("B.Sc. in Computer Science and Engineering","Military Institute of Science and Technology (MIST), Dhaka · 2020–2024",["CGPA: 3.35 / 4.00"])}</section>
    <section class="cv-section" id="research"><h2>Research &amp; robotics experience</h2>
      {item("Mongol Barota · Mars rover","Electrical and software subteams; later autonomy lead · 2021–2023",["Integrated GPS, IMU, LiDAR and ZED2 RGB-D sensing for ROS localization and mapping.", "Worked on EKF-based sensor fusion, SLAM, path planning and obstacle avoidance.", "Earlier designed and integrated power distribution and protection components."])}
      {item("UVC-PURGE · Disinfection robot","Undergraduate research · 2020–2021",["Designed circuit board and sonar-based obstacle and stair-edge detection.", "Implemented embedded control and supported navigation and system integration.", "Team won the UK-RAS Medical Robotics Challenge application category; published in IEEE Access."])}
      {item("Thoracic disease classification","Undergraduate thesis · 2023–2024",["Investigated hybrid DenseNet121–GRU–Attention and ViT–DenseNet models for multi-label chest X-ray classification.", "DLANet achieved mean AUROC of 0.8473 across 14 disease classes; manuscript under review."])}
      {item("Multi-modal assistive robot navigation","Capstone project · 2023–2024",["Implemented head orientation control and remote caregiver interface.", "Explored multimodal hands-free navigation; published at IEEE QPAIN 2025."])}
    </section>
    <section class="cv-section" id="papers"><h2>Publications</h2>{paper_rows(p)}</section>
    <section class="cv-section" id="experience"><h2>Professional experience</h2>
      {item("Samsung Health Monitor","Level 2 Software Engineer · Samsung R&amp;D Institute Bangladesh · Jan 2026–present",["Maintain application-level Android and Wear OS functionality supporting sleep apnea, ECG and blood pressure workflows.", "Support device integration, reliability, compatibility and medical-data handling across mobile and wearable devices in a regulated SaMD environment."])}
      {item("Tizen SDK","Software Engineer · Samsung R&amp;D Institute Bangladesh · Feb 2024–Dec 2025",["Redesigned Tizen Certificate Manager with an Express backend, React frontend and REST API documentation.", "Replaced the Java dependency using Node-based certificate workflows and contributed to Package Manager and Installer tools."])}
    </section>
    <section class="cv-section" id="honors"><h2>Selected honors</h2><ul class="bullet-list">
      <li>Global team champion, University Rover Challenge 2021</li><li>Third place, Anatolian Rover Challenge 2022</li><li>Application Category Winner, UK-RAS Medical Robotics Challenge 2020</li><li>ICPC Asia West Continent Final: three-time qualifier; best rank 17th</li><li>ICPC Dhaka Regional: four-time qualifier; best rank 16th</li><li>6th place, National Undergraduate Mathematical Olympiad, Dhaka North round</li><li>Departmental Best Engineer Award, Samsung R&amp;D Institute Bangladesh, Q3 2024</li><li>Samsung SWC Professional Certification, 2024</li></ul>{link(p+"achievements/","Full honors list →","text-link")}</section>
    <section class="cv-section" id="skills"><h2>Technical skills</h2><dl class="skills">
      <div><dt>Programming</dt><dd>Python, C/C++, Java, Kotlin, TypeScript, C#</dd></div>
      <div><dt>Robotics</dt><dd>ROS, autonomous navigation, SLAM, sensor integration and fusion, embedded systems</dd></div>
      <div><dt>Machine learning</dt><dd>Computer vision, deep learning, CNN/GRU, attention, multi-label classification, evaluation</dd></div>
      <div><dt>Systems and platforms</dt><dd>Android, Wear OS, Node.js, Express, React, REST APIs, Git, Linux, Arduino, Raspberry Pi</dd></div>
    </dl></section>
    <section class="cv-section final-section" id="service"><h2>Leadership &amp; service</h2><ul class="bullet-list"><li>President, MIST Math Olympiad Club · Apr 2023–Feb 2024</li><li>General Secretary, MIST Computer Club · Apr 2023–Feb 2024</li><li>Academic Team Member, Bangladesh Mathematical Olympiad · Feb 2020–Mar 2024</li><li>Question setter and onsite judge, Bangladesh AI Olympiad · Jan–Mar 2025</li></ul>{link(p+"leadership/","Service details →","text-link")}</section>'''

HONORS = [
("urc","2021 · International robotics","Global Champion — University Rover Challenge","MIST Mongol Barota placed first in the team competition. I worked in the electrical subteam and later moved into autonomous navigation.", "mongol_barota.jpg", ROVER_NEWS, "News coverage"),
("ukras","2020 · International medical robotics","Application Category Winner — UK-RAS Medical Robotics Challenge","The UVC-PURGE team won the application category with its cost-effective disinfection robot. Other category winners included Johns Hopkins University and the University of Leeds.", "uvc_purge.jpg", UVC_NEWS, "News coverage"),
("arc","2022 · International robotics","Third place — Anatolian Rover Challenge","Our rover team secured third place at the international competition in Türkiye.", "arc22.jpg", "https://verified.sertifier.com/en/verify/99099599512592/", "Verify certificate"),
("icpc","2021–2023 · Competitive programming","Three-time ICPC Asia West Continent Finalist","Best continental final rank: 17th. Qualified three times for the Asia West Continent Final.", "icpc-asia-west.jpg","",""),
("dhaka","2020–2023 · Competitive programming","Four-time ICPC Dhaka Regionalist","Best regional result: 16th.", "icpc-dhaka.jpg","",""),
("math","Undergraduate mathematics","6th place — National Undergraduate Mathematical Olympiad","Placed sixth in the Dhaka North regional round.", "undergrad-math-olympiad.jpg","",""),
("engineer","2024 · Professional recognition","Departmental Best Engineer Award — Samsung R&D Institute Bangladesh","Recognized in Q3 2024 for work on Tizen SDK development.", "samsung-best-engineer.jpg","",""),
("programmer","2021 · MIST CSE Talent Hunt","Best Programmer, Senior Level","Recognized in the senior programming category.", "bestProgrammerMistTH.png","",""),
("samurai","2022 · Hackathon","Code Samurai — Finalist","Qualified for the final round; ranked 27th among 250 teams in the preliminary round.", "code-samurai-2022.jpg","https://lightoj.com/contest/code-samurai-2022-preliminary/ranklist","Ranklist"),
("bdmo","2012–2018 · Mathematics","Bangladesh Mathematical Olympiad","Three regional championships, two runner-up placements and a national honorable mention in 2014.", "bdmo-high-school.jpg","",""),
("shaheen","2015 · School recognition","Student of the Year","BAF Shaheen College Jashore recognition for academic and extracurricular performance.", "shaheen-best-student.jpg","",""),
("inter","2014–2015 · Mathematics","Inter-Shaheen Math Competition","Two team runner-up finishes; achieved the top individual score in 2015.", "inter-shaheen.jpg","",""),
]
def honor_card(p, entry):
    ident,meta,title,desc,img,url,label = entry
    return f'<article class="honor-card" id="{ident}"><div class="honor-media">{photo(p,"achievements/"+img,title)}</div><div class="honor-body"><span class="kicker">{meta}</span><h2>{escape(title)}</h2><p>{escape(desc)}</p>{external(url,label) if url else ""}</div></article>'

def honors(p):
    return intro("Honors &amp; achievements","International team awards in robotics, individual and team achievements in programming and mathematics, and professional recognition.") + f'<div class="honors-grid">{"".join(honor_card(p,x) for x in HONORS)}</div><section class="section-block final-section"><h2>Professional certification</h2><p>Samsung SWC Professional Certification · 2024</p></section>'

def service(p):
    return intro("Leadership &amp; service","Teaching, organizing contests and helping students develop mathematical and algorithmic thinking.") + f'''
    <section class="cv-section"><h2>University leadership</h2>
      {item("MIST Math Olympiad Club","President · Apr 2023–Feb 2024",["Organized workshops and training sessions for students.", "Managed an intra-university mathematics Olympiad involving more than 100 participants.", "Promoted mathematical problem solving and Olympiad culture on campus."])}
      {item("MIST Computer Club","General Secretary · Apr 2023–Feb 2024; Vice President (Programming classes) · Apr 2022–Mar 2023",["Organized the Inter-Army University Programming Contest, prepared problem sets and served as onsite judge.", "Taught programming, data structures and algorithms through more than 50 classes; mentored over 120 students.", "Arranged practice contests and prepared new problems for junior students."])}
      {item("MIST Mongol Barota","Rover team member · 2021–2023",["Helped revive the student rover team and worked across the electrical and software subteams.", "Later led the autonomous navigation work, helping integrate and tune the autonomy stack."])}
    </section>
    <section class="cv-section final-section"><h2>National academic service</h2>
      {item("Bangladesh Mathematical Olympiad","Academic Team Member · Feb 2020–Mar 2024",["Set and evaluated problems for divisional and national rounds.", "Helped conduct regional rounds and nationwide mathematics outreach in schools and colleges."])}
      {item("Bangladesh AI Olympiad","Question setter and onsite judge · Jan–Mar 2025",["Judged the online preliminary round and onsite national final round for the team selection process."])}
    </section>'''

def contact(p):
    return intro("Contact","I welcome conversations about research, engineering and collaboration in robotics, intelligent sensing and health AI.") + f'''
    <section class="contact-layout">
      <div class="contact-main"><h2>Email</h2><p>The best way to reach me for academic and research discussions.</p><a class="email-large" href="mailto:{EMAIL}">{EMAIL}</a><div class="hero-actions">{link("mailto:"+EMAIL,"Compose email →","button primary")}<button class="button secondary copy-email" data-email="{EMAIL}" type="button" hidden>Copy email</button></div><p class="copy-status" role="status" aria-live="polite"></p></div>
      <div class="contact-profiles"><h2>Profiles</h2><a href="{SCHOLAR}">Google Scholar <span>Publications ↗</span></a><a href="{GITHUB}">GitHub <span>Code &amp; projects ↗</span></a><a href="{LINKEDIN}">LinkedIn <span>Professional profile ↗</span></a><p><strong>Location</strong><br>Dhaka, Bangladesh</p></div>
    </section>'''

DESCRIPTION = "M Rayhan Ferdous Faisal, software engineer and researcher in robotics, intelligent sensing, wearable computing and health AI. Publications, research projects, CV and honors."
page("", "About", DESCRIPTION, home)
page("about/", "About", DESCRIPTION, home, canonical="")
page("projects/", "Research & projects", "Research in autonomous robotics, UVC-PURGE, assistive robot navigation, thoracic disease classification and wearable health software.", projects)
page("publications/", "Publications", "Peer-reviewed IEEE Access and IEEE QPAIN publications and a thoracic disease classification manuscript under review.", publications)
page("resume/", "Curriculum vitae", "Academic curriculum vitae of M Rayhan Ferdous Faisal: research, publications, education, professional experience, honors and skills.", cv)
page("achievements/", "Honors & achievements", "Robotics, ICPC, mathematics and professional awards of M Rayhan Ferdous Faisal.", honors)
page("leadership/", "Leadership & service", "University leadership, teaching, competitive programming and mathematics Olympiad service.", service)
page("contact/", "Contact", "Contact M Rayhan Ferdous Faisal for academic research and engineering conversations.", contact)
