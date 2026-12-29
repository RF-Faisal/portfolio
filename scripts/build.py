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

def external(href, label, cls="evidence-link"):
    return link(href, label, cls)

def asset(p, path):
    return p + "assets/" + path

def photo(p, path, alt, cls="", eager=False):
    return f'<img class="{cls}" src="{asset(p, "images/" + path)}" alt="{escape(alt, quote=True)}" loading="{"eager" if eager else "lazy"}" decoding="async">'

def page(path, label, description, body, canonical=None):
    p = "" if path == "" else "../"
    nav = [("", "About"), ("projects/", "Research"), ("publications/", "Publications"), ("resume/", "CV"), ("achievements/", "Achievements"), ("leadership/", "Leadership"), ("contact/", "Contact")]
    active = "" if path == "about/" else path
    nav_html = "\n".join(f'<a href="{p + target or "./"}"'+(' aria-current="page"' if active == target else '')+f'>{text}</a>' for target,text in nav)
    title = NAME + " | Robotics & Autonomous Navigation" if active == "" else label + " | " + NAME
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
  <link rel="stylesheet" href="{asset(p,'css/style.css')}?v=20261230a">
  <script src="{asset(p,'js/main.js')}?v=20261230a" defer></script>
</head>
<body class="page-{active.strip('/') or 'home'}">
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="{p or './'}"><span class="monogram">RF</span><span class="brand-name">Rayhan Faisal</span></a>
      <button type="button" hidden class="menu" aria-controls="sections" aria-expanded="false">Menu</button>
      <nav class="nav" id="sections" aria-label="Main navigation">
        {nav_html}
      </nav>
    </div>
  </header>
  <main class="container" id="main">
    <div id="{path.strip('/') or 'about'}">{body(p)}</div>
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

def intro(title, description="", extra=""):
    copy = f'<p class="intro-copy">{description}</p>' if description else ""
    return f'<section class="panel page-intro"><h1>{title}</h1>{copy}{extra}</section>'

def tags(items):
    return '<ul class="tags" aria-label="Methods and topics">' + "".join(f"<li>{escape(t)}</li>" for t in items) + '</ul>'

PAPERS = [
    ("2025", "Peer-reviewed conference paper", "A Multi-Modal Assistive Robot Navigation System for Physically Impaired Users", "IEEE QPAIN 2025", ASSIST_PAPER, "Assistive robotics using multiple input modalities and a caregiver-facing remote interface.", "assistive"),
    ("2022", "Peer-reviewed journal article", "UVC-PURGE: A Novel Cost-Effective Disinfection Robot for Combating COVID-19 Pandemic", "IEEE Access, vol. 10, pp. 37613–37634", UVC_PAPER, "A cost-effective disinfecting robot with remote operation and indoor navigation safety features.", "uvc"),
    ("", "Manuscript under review", "A Novel Hybrid Framework of Attentive GRU-DenseNet and ViT-DenseNet for Thoracic Disease Detection", "Healthcare Technology Letters (IET) · submitted manuscript", "", "Multi-label chest X-ray classification addressing class imbalance and heterogeneous datasets.", "thesis"),
]

def paper_rows(p, full=False, brief=False):
    rows = []
    for year,status,title,venue,url,description,anchor in PAPERS:
        year_html = f'<span>{year}</span>' if year else '<span class="review-year">In review</span>'

        author = {
            "uvc":"A. Zaman, M. S. Majib, …, <b>M. R. F. Faisal</b> et al.",
            "assistive":"M. Bilwal, J. U. Tanvin, S. M. S. Rahman, <b>M. R. F. Faisal</b> et al.",
            "thesis":"Co-author · M Rayhan Ferdous Faisal",
        }[anchor]
        heading = escape(title)
        details = ""
        if brief and not url:
            details = '<p>In our undergraduate thesis, DLANet reached a mean AUROC of 0.8473 across 14 disease classes.</p>'
        if full:
            details = f'<p>{escape(description)}</p>'
            if url:
                details += f'<div class="inline-links paper-actions">{external(url,"Read paper")}{external(ASSIST_VIDEO if anchor=="assistive" else UVC_VIDEO,"Watch demonstration")}</div>'
        if url and not full:
            details += external(url, "Read paper")
        rows.append(f'<article class="paper" id="paper-{anchor}"><div class="paper-year">{year_html}</div><div><h3>{heading}</h3><p class="byline">{author}</p><p class="venue">{escape(venue)}</p>{details}</div></article>')
    return '<div class="paper-list">' + "".join(rows) + '</div>'

MIST_REPORT = "https://computerclub.mist.ac.bd/achievements/2e1b1808-4777-4553-b263-4b8d5da7344e"
PATENT = "I submitted an invention disclosure to Samsung for a lightweight computational photography method for smartphones. The submission is under patent review."
POC = "I built an internal semantic search prototype to find results by meaning, even when the wording differs. My goal was to reduce the system’s dependence on GPUs."

def samsung():
    return f"""<section class="panel samsung" id="samsung">
      <div class="rail"><h2>At Samsung R&amp;D</h2><p>Dhaka, Bangladesh<br>February 2024 to present</p></div>
      <div class="writing">
        <p>I develop Android software for Samsung Health Monitor. I work on keeping measurements consistent across devices, even when a connection drops.</p>
        <div class="inventions">
          <article id="patent"><h3>Smartphone photography</h3><div class="note-label">Patent submission</div><p>{PATENT}</p></article>
          <article id="poc"><h3>Semantic search</h3><div class="note-label">Internal AI proof of concept</div><p>{POC}</p></article>
        </div>
      </div></section>"""

def album(p):
    shots = [
        ("profile.jpg","Rayhan Faisal by the sea",""),
        ("achievements/mongol_barota.jpg","Our MIST Mongol Barota team after the 2021 University Rover Challenge","Our rover team, 2021"),
        ("achievements/icpc-asia-west.jpg","My teammates and me at the ICPC Dhaka Regional","ICPC Dhaka Regional, 2023"),
        ("achievements/uvc_purge.jpg","Our UVC-PURGE team with the disinfection robot","The UVC-PURGE team"),
    ]
    buttons = ''.join(f'<button type="button" data-caption="{caption}" data-alt="{alt}" aria-label="Show photo: {caption or alt}" aria-pressed="{str(i==0).lower()}">{photo(p,path,alt)}</button>' for i,(path,alt,caption) in enumerate(shots))
    return f"""<aside class="album" aria-label="Photographs">
      <figure class="photoprint">{photo(p,shots[0][0],shots[0][1],"album-main",True)}
      <figcaption aria-live="polite">{shots[0][2]}</figcaption></figure>
      <div class="proofs" hidden>{buttons}</div>
    </aside>"""

def home(p):
    return f"""
    <section class="panel opening">
      <div class="bio">
        <p class="place">Dhaka, Bangladesh</p>
        <h1>M <em>Rayhan</em><br>Ferdous Faisal</h1>
        <p class="role">Software Engineer, Samsung R&amp;D Institute Bangladesh</p>
        <p>I started out designing power distribution circuits for our university’s {link(p+"projects/#rover","Mars rover")}. By my third year on the team, I was leading autonomous navigation. On uneven ground, our estimate of the rover’s position kept drifting.</p>
        <p>I want to study a question that came out of those field tests. <strong>How should a robot plan its next move when it is unsure of its position?</strong></p>
        <p class="education">B.Sc. in Computer Science and Engineering, Military Institute of Science and Technology (MIST), 2024</p>
        <div class="profile-links inline-links">{link("mailto:"+EMAIL,"Email")}{link(SCHOLAR,"Google Scholar")}{link(GITHUB,"GitHub")}{link(LINKEDIN,"LinkedIn")}</div>
      </div>
      {album(p)}
    </section>
    <section class="double" aria-label="Robotics and competitive programming">
      <article class="panel">
        <p class="minor">University Rover Challenge · 2021</p>
        <h2>Global champion</h2>
        <p>Six teammates and I helped bring MIST’s rover team back after five years of inactivity. In 2021, Mongol Barota won the University Rover Challenge. A year later we placed third at the Anatolian Rover Challenge in Türkiye.</p>
        {external(ROVER_NEWS,"The Daily Star on our win")}
      </article>
      <article class="panel">
        <p class="minor">ICPC Asia West · Three-time finalist</p>
        <h2>17th overall <i>·</i> <em>Top 0.3%</em></h2>
        <p>I was on MIST’s first team to reach the continental final in 2021. In the 2023 season, my team placed 17th among 72 finalists. That put us in roughly the top 0.3% of the 6,000+ teams across the qualifying rounds.</p>
        {external(MIST_REPORT,"MIST Computer Club’s team report")}
      </article>
    </section>
    <section class="panel lined">
      <div class="rail"><h2>Research interests</h2></div>
      <div class="writing">
        <h3>Robot perception and navigation</h3>
        <p>Combining depth images with LiDAR reduced the drift on our rover, but it didn’t eliminate it. I want to study how robots can tell when to trust each sensor and how that uncertainty should affect the paths they take.</p>
        <h3>Assistive robotics</h3>
        <p>In our {link(p+"projects/#assistive","assistive robot study")}, participants took about twice as long to navigate using head movements as they did with a joystick. I’m interested in how a robot can help with steering while keeping the user in control.</p>
        <p>I’m also interested in wearable health sensing, especially how gaps in everyday measurements affect what we can learn from physiological signals.</p>
      </div>
    </section>
    {samsung()}
    <section class="panel lined"><div class="rail"><h2>Research papers</h2><p>2 peer-reviewed papers<br>1 manuscript under review</p></div><div>{paper_rows(p,brief=True)}</div></section>
    <section class="panel lined personal"><div class="rail"><h2>Outside work</h2></div><div class="writing"><p>I’ve {link(p+"leadership/","volunteered")} in the math and programming communities as a mentor, problem setter and contest judge.</p><p>In my free time, I enjoy playing football and tennis and going cycling. I also like travelling, photography and art.</p></div></section>
    """

def case(p, ident, kicker, title, summary, image_data, facts, contributions, conclusion, methods, links):
    image_html = ""
    if image_data:
        url = ROVER_VIDEO if ident=="rover" else UVC_VIDEO
        image_html = f'<figure class="case-figure"><a href="{url}" aria-label="Watch the {title} demonstration">{photo(p,*image_data)}<span>▶ &nbsp; Watch demo</span></a><figcaption>{escape(image_data[1])}</figcaption></figure>'
        # Keep the linked action underneath the photograph as well.
    elif ident == "assistive":
        video_id = ASSIST_VIDEO.split("v=")[1]
        image_html = f'<figure class="case-figure video-figure"><div class="video-player"><iframe src="https://www.youtube-nocookie.com/embed/{video_id}" title="Multi-modal assistive robot navigation demonstration" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div><figcaption>System demonstration</figcaption></figure>'

    facts_html = '<dl class="fact-list">' + ''.join(f'<div><dt>{escape(k)}</dt><dd>{escape(v)}</dd></div>' for k,v in facts) + '</dl>'
    bullet_html = ''.join(f'<li>{escape(x)}</li>' for x in contributions)
    return f'''<article class="panel research-case" id="{ident}">
      <div class="case-top"><div><span class="kicker">{kicker}</span><h2>{title}</h2><p class="case-summary">{summary}</p></div>{facts_html}</div>
      <div class="case-layout">{image_html}
      <div class="case-details"><div><h3>My work</h3><ul class="bullet-list">{bullet_html}</ul></div>{f"<div><h3>What I learned</h3><p>{conclusion}</p></div>" if conclusion else ""}</div></div>
      {safety_demo() if ident=="uvc" else thesis_diagram() if ident=="thesis" else ""}
      {tags(methods)}
      <div class="inline-links">{''.join(links)}</div>
    </article>'''

def safety_demo():
    return """
    <figure class="safety-demo" id="uvc-safety">
      <div class="figure-heading"><h3>Ultrasonic obstacle and stair-edge detection</h3><button class="evidence-link replay-safety" type="button" hidden>Play demonstration</button></div>
      <div class="safety-grid">
        <div class="safety-scene">
          <h4>Obstacle avoidance</h4>
          <div class="safety-drawing obstacle-scene" aria-hidden="true">
            <span class="scene-label obstacle-label">Obstacle</span>
            <div class="floor"></div><div class="barrier"></div>
            <div class="demo-robot"><span class="robot-label">Robot</span><span class="wheel left"></span><span class="wheel right"></span><span class="sensor"></span><span class="sonar forward"></span></div>
            <span class="stop-mark">STOP</span>
          </div>
          <p>Forward-facing sonar detects an obstruction and the control system stops the robot before contact.</p>
        </div>
        <div class="safety-scene">
          <h4>Stair-edge detection</h4>
          <div class="safety-drawing stair-scene" aria-hidden="true">
            <span class="scene-label edge-label">Stair edge</span>
            <div class="floor"></div><div class="stair-flight"></div>
            <div class="demo-robot"><span class="robot-label">Robot</span><span class="wheel left"></span><span class="wheel right"></span><span class="sensor"></span><span class="sonar downward"></span></div>
            <span class="stop-mark">STOP</span>
          </div>
          <p>A downward-facing sensor detects a drop in the floor. The controller stops the robot before its wheels reach the edge.</p>
        </div>
      </div>
      <figcaption>Illustration of the sensor-based safety system. Geometry and motion are schematic.</figcaption>
      <span class="visually-hidden safety-status" role="status"></span>
    </figure>"""

def thesis_diagram():
    return """
    <figure class="model-diagram" id="thesis-architecture">
      <h3>Proposed model architectures</h3>
      <div class="model-grid">
        <div class="model">
          <h4>DLANet</h4>
          <div class="model-input">Chest X-ray <small>150 × 150 × 3</small></div>
          <div class="model-arrow" aria-hidden="true">↓</div>
          <div class="model-node">DenseNet121 <small>Global average pooling</small></div>
          <div class="model-arrow" aria-hidden="true">↓</div>
          <div class="model-node">Dense layer <small>Reshape for GRU</small></div>
          <div class="model-arrow" aria-hidden="true">↓</div>
          <div class="model-node">GRU + attention</div>
          <div class="model-arrow" aria-hidden="true">↓</div>
          <div class="model-output">Sigmoid <small>14 disease labels</small></div>
        </div>
        <div class="model">
          <h4>HybridNet</h4>
          <div class="model-input">Chest X-ray <small>224 × 224 × 3</small></div>
          <div class="model-arrow model-fork" aria-hidden="true"><span>↓</span><span>↓</span></div>
          <div class="model-branches">
            <div class="model-node">ViT-B/16 <small>Flatten + batch norm</small></div>
            <div class="model-node">DenseNet121 <small>Global average pooling</small></div>
          </div>
          <div class="model-arrow model-fork merge" aria-hidden="true"><span>↓</span><span>↓</span></div>
          <div class="model-node">Feature concatenation</div>
          <div class="model-arrow" aria-hidden="true">↓</div>
          <div class="model-node">Dense layer (512 units) <small>Dropout + batch norm</small></div>
          <div class="model-arrow" aria-hidden="true">↓</div>
          <div class="model-output">Sigmoid <small>14 disease labels</small></div>
        </div>
      </div>
      <figcaption>Architecture overview based on the thesis manuscript. Intermediate layers grouped for readability.</figcaption>
    </figure>"""

def projects(p):
    return intro("Research &amp; projects") + f'''
    <nav class="jump-nav" aria-label="Jump to a project">{link("#rover","Rover autonomy")}{link("#uvc","UVC-PURGE")}{link("#assistive","Assistive robot")}{link("#thesis","Undergraduate thesis")}{link("#samsung","Samsung R&D")}</nav>
    {case(p,"rover","Autonomous systems · 2021–2023","Mongol Barota Mars Rover","Seven of us helped revive MIST Mongol Barota. I spent my first year on the electrical team, moved to software in my second year and led autonomous navigation in my third. Our PHOENIX 2.0 rover could switch between manual control and autonomous navigation.",("achievements/mongol_barota.jpg","MIST Mongol Barota team at University Rover Challenge 2021"),[("Role","Electrical & software subteams; later autonomy lead"),("Team results","URC 2021 global champion; ARC 2022 third place"),("Platform","ROS Navigation Stack")],["Worked on Li-Po power distribution, voltage conversion and protection circuitry before moving to software.","Integrated GPS, IMU, LiDAR and ZED2 RGB-D sensing for EKF-based localization and SLAM.","Integrated ROS nodes for waypoint navigation and tuned the global and local planners. I also used sonar for obstacle and drop-off detection."],"On uneven ground, the rover’s estimated position drifted and the map became unstable. I adjusted the GPS configuration, changed how we built the map and combined ZED 2 depth measurements with 2D LiDAR. That helped, but the drift persisted. I wanted to know how a planner could account for the uncertainty left in the position estimate.",["ROS","EKF","SLAM","LiDAR","RGB-D","GPS / IMU"],[external(ROVER_VIDEO,"Rover demonstration"),external(ROVER_NEWS,"URC news coverage")])}
    {case(p,"uvc","Medical robotics · 2020–2021","UVC-PURGE","During the COVID-19 lockdown, my teammates and I spent months in our robotics lab at MIST building a low-cost disinfection robot. An operator could steer it remotely using a camera, while the robot checked for obstacles and stair edges.",("achievements/uvc_purge.jpg","Team UVC-PURGE with the medical disinfection robot"),[("Supervisor","Dr. Muhammad Nazrul Islam"),("Recognition","UK-RAS Medical Robotics Challenge, application category winner"),("Publication","IEEE Access, 2022")],["Designed the circuit board and programmed the Arduino-based sensor and control system.","Implemented sonar obstacle avoidance and stair-edge detection using eight ultrasonic sensors.","Helped assemble the robot and integrate the motors, power supply and communication between subsystems. Our team evaluated disinfection through microbial testing and usability with SUPR-Q."],"",["Arduino","Raspberry Pi","Ultrasonic sensing","Embedded control"],[external(UVC_PAPER,"IEEE Access paper"),external(UVC_VIDEO,"Robot demonstration"),external(UVC_NEWS,"News coverage")])}
    {case(p,"assistive","Assistive robotics · 2023–2024","Multi-modal assistive robot navigation","A capstone system exploring hands-free navigation for physically impaired users using multiple control modalities and remote caregiver assistance.",None,[("Supervisor","Prof. M. Akhtaruzzaman"),("Publication","IEEE QPAIN, 2025"),("Control modes","Head orientation, voice and wireless control")],["After initially considering EEG, we switched to a camera. I used face-api.js to map head orientation to movement commands.","Integrated a web interface that allows remote caregiver monitoring and assistance.","Supported evaluation of the system against conventional joystick control."],"In a study with ten students, the task took an average of 20.56 seconds with head control and 10.01 seconds with a joystick. The difference raised two questions for me. How much time did the interface add, and how much would disappear with practice?",["Computer vision","Head pose","Human–robot interaction","Web control"],[external(ASSIST_PAPER,"IEEE QPAIN paper"),external(ASSIST_VIDEO,"System demonstration")])}
    {case(p,"thesis","Undergraduate thesis · 2023–2024","Multi-label thoracic disease detection","A study of hybrid neural architectures for identifying multiple thoracic disease labels from chest X-rays, where class imbalance and dataset variability complicate learning.",None,[("Supervisor","Dr. Muhammad Nazrul Islam"),("Datasets","NIH ChestX-ray14 and CheXpert"),("DLANet result","Mean AUROC 0.8473 across 14 disease classes"),("Status","Manuscript under review")],["Investigated multi-label classification using DenseNet121, GRU and attention-based modeling, alongside a ViT–DenseNet hybrid framework.","Used focal loss to address class imbalance and evaluated both models with patient-level stratified validation.","Examined class activation heatmaps to interpret regions influencing model predictions."],"Across the 14 disease classes, DLANet achieved a mean AUROC of 0.8473 and HybridNet achieved 0.8445. The two models differed in how they incorporated context. DLANet used a GRU with attention, while HybridNet paired a vision transformer with DenseNet.",["DenseNet121","GRU","Attention","ViT","Focal loss","AUROC"],[link(p+"publications/","Publication status","evidence-link")])}
    <section class="panel industry" id="samsung"><h2>Samsung R&amp;D</h2>
      <p id="health">I work on Samsung Health Monitor for Android and Wear OS. I maintain the data flows, permissions and recovery paths that keep measurements available across phones, Galaxy Watch and Galaxy Ring. {link(p+"resume/#experience","Professional experience")}</p>
      <div class="inventions"><article><h3>Smartphone photography · Patent submission</h3><p>{PATENT}</p></article><article><h3>Semantic search · Internal AI proof of concept</h3><p>{POC}</p></article></div></section>
    <section class="panel section-block final-section"><div class="section-heading"><h2>Additional engineering projects</h2><p>Earlier coursework and systems development.</p></div><div class="compact-grid">
      <article class="compact-card"><span class="kicker">Database project · MIST · Feb–Jul 2022</span><h3>MCC Virtual Assistant</h3><p>We built a database management system using Oracle Database and Bootstrap and implemented a modified Elo rating system.</p>{tags(["Oracle Database","Bootstrap","Database design","Elo rating"])}</article>
      <article class="compact-card"><span class="kicker">Embedded systems</span><h3>Universal Remote Cloner</h3><p>Developed a microprocessor and microcontroller system to capture, store and replay infrared signals so that one remote could act as a substitute for all of the original remotes.</p>{tags(["Microcontrollers","Infrared","Embedded systems"])}</article>
    </div></section>'''

def publications(p):
    return intro("Publications", "Two peer-reviewed publications in medical and assistive robotics, plus an undergraduate thesis manuscript under review.", f'<div class="inline-links">{external(SCHOLAR,"Google Scholar profile")}</div>') + f'<section class="panel section-block">{paper_rows(p,True)}</section>'

def item(title, meta, bullets):
    return f'<article class="cv-item"><h3>{title}</h3><p class="meta">{meta}</p><ul class="bullet-list">{"".join(f"<li>{x}</li>" for x in bullets)}</ul></article>'

def cv(p):
    return intro("Curriculum vitae", "Research, education, experience, publications and selected honors.", f'<div class="hero-actions">{link("mailto:"+EMAIL,"Email","button secondary")} <button class="button primary print-button" type="button" hidden>Print / save as PDF</button></div><noscript><p>Use your browser’s Print command to save this page as a PDF.</p></noscript>') + f'''
    <div class="print-name"><h1>{NAME}</h1><p>{EMAIL} · {BASE}</p></div>
    <nav class="jump-nav" aria-label="CV sections">{link("#education","Education")}{link("#research","Research")}{link("#papers","Publications")}{link("#experience","Experience")}{link("#honors","Honors")}{link("#skills","Skills")}{link("#service","Service")}</nav>
    <section class="panel cv-section" id="education"><h2>Education</h2>{item("B.Sc. in Computer Science and Engineering","Military Institute of Science and Technology (MIST), Dhaka · 2020–2024",["CGPA 3.35 / 4.00"])}
      {item("Higher Secondary Certificate · Science","Adamjee Cantonment College · Oct 2016–Jun 2019",["GPA 5.00 / 5.00"])}
      {item("Secondary School Certificate · Science","BAF Shaheen College Jashore · Feb 2008–May 2016",["GPA 5.00 / 5.00 · Talent pool scholarship · 53rd in the Jessore Board"])}
    </section>
    <section class="panel cv-section" id="research"><h2>Research &amp; robotics experience</h2>
      {item("Mongol Barota · Mars rover","Electrical and software subteams; later autonomy lead · 2021–2023",["Integrated GPS, IMU, LiDAR and ZED2 RGB-D sensing for ROS localization and mapping.", "Worked on EKF-based sensor fusion, SLAM, path planning and obstacle avoidance.", "Earlier designed and integrated power distribution and protection components."])}
      {item("UVC-PURGE · Disinfection robot","Undergraduate research · 2020–2021",["Designed circuit board and sonar-based obstacle and stair-edge detection.", "Implemented embedded control and supported navigation and system integration.", "Team won the UK-RAS Medical Robotics Challenge application category; published in IEEE Access."])}
      {item("Multi-modal assistive robot navigation","Capstone project · 2023–2024",["Implemented head orientation control and remote caregiver interface.", "Explored multimodal hands-free navigation; published at IEEE QPAIN 2025."])}
      {item("Thoracic disease classification","Undergraduate thesis · 2023–2024",["Investigated hybrid DenseNet121–GRU–Attention and ViT–DenseNet models for multi-label chest X-ray classification.", "DLANet achieved mean AUROC of 0.8473 across 14 disease classes; manuscript under review."])}
    </section>
    <section class="panel cv-section" id="papers"><h2>Publications</h2>{paper_rows(p)}</section>
    <section class="panel cv-section" id="experience"><h2>Professional experience</h2>
      {item("Samsung Health Monitor","Senior Software Engineer · Samsung R&amp;D Institute Bangladesh · Jan 2026–present",["Maintain application-level Android and Wear OS functionality supporting sleep apnea, ECG and blood pressure workflows.", "Support device integration, reliability, compatibility and medical-data handling across phones, Galaxy Watch and Galaxy Ring in a regulated SaMD environment.", "Develop and maintain the phone-side Galaxy Ring plugin, handling incoming measurement data through a secure channel and supporting reliable measurement delivery to Samsung Health Monitor."])}
      {item("Tizen SDK","Software Engineer · Samsung R&amp;D Institute Bangladesh · Feb 2024–Dec 2025",["Redesigned Tizen Certificate Manager with an Express backend, React frontend and REST API documentation.", "Replaced Java and Bouncy Castle with Node Forge for PKCS#12 certificate generation. Documented the REST API with Swagger.", "Worked on proxy handling across platforms and secure credential storage on Ubuntu for Tizen Package Manager and Installer."])}
      {item("Patent submission and internal AI proof of concept","Samsung R&amp;D Institute Bangladesh",[PATENT,POC])}
    </section>
    <section class="panel cv-section" id="honors"><h2>Selected honors</h2><ul class="bullet-list">
      <li>Global team champion, University Rover Challenge 2021</li><li>Third place, Anatolian Rover Challenge 2022</li><li>Application Category Winner, UK-RAS Medical Robotics Challenge 2020</li><li>ICPC Asia West Continent Final · Three-time qualifier. Placed 17th among 72 finalists in the 2023 season, approximately the top 0.3% of 6,000+ teams.</li><li>ICPC Dhaka Regional · Four-time qualifier, best rank 16th of 300 teams</li><li>6th place, National Undergraduate Mathematical Olympiad, Dhaka North round</li><li>Departmental Best Engineer Award, Samsung R&amp;D Institute Bangladesh, Q3 2024</li><li>Samsung SWC Professional Certification, 2024</li></ul>{link(p+"achievements/","Full honors list","text-link")}</section>
    <section class="panel cv-section" id="skills"><h2>Technical skills</h2><dl class="skills">
      <div><dt>Programming</dt><dd>Python, C/C++, Java, Kotlin, TypeScript, C#</dd></div>
      <div><dt>Robotics</dt><dd>ROS, autonomous navigation, SLAM, sensor integration and fusion, embedded systems</dd></div>
      <div><dt>Machine learning</dt><dd>Computer vision, deep learning, CNN/GRU, attention, multi-label classification, evaluation</dd></div>
      <div><dt>Systems and platforms</dt><dd>Android, Wear OS, Node.js, Express, React, REST APIs, Git, Linux, Arduino, Raspberry Pi</dd></div>
    </dl></section>
    <section class="panel cv-section final-section" id="service"><h2>Leadership &amp; service</h2><ul class="bullet-list"><li>President, MIST Math Olympiad Club · Apr 2023–Feb 2024</li><li>General Secretary, MIST Computer Club · Apr 2023–Feb 2024</li><li>Academic Team Member, Bangladesh Mathematical Olympiad · Feb 2020–Mar 2024</li><li>Question setter and onsite judge, Bangladesh AI Olympiad · Jan–Mar 2025</li></ul>{link(p+"leadership/","Service details","text-link")}</section>'''

HONORS = [
("urc","2021 · International robotics","Global Champion · University Rover Challenge","In 2021, MIST Mongol Barota ranked first worldwide. I worked on the microcontroller and power distribution system for that rover. I later moved to software and eventually led the team’s autonomous navigation work.", "mongol_barota.jpg", ROVER_NEWS, "News coverage"),
("ukras","2020 · International medical robotics","Application Category Winner · UK-RAS Medical Robotics Challenge","Our UVC-PURGE team received £5,000 for our disinfection robot. We won the application category alongside teams from Johns Hopkins University and the University of Leeds who won in the other categories. The Daily Star covered our work.", "uvc_purge.jpg", UVC_NEWS, "News coverage"),
("arc","2022 · International robotics","Third place · Anatolian Rover Challenge","After the University Rover Challenge, we took the rover to Türkiye and competed against teams from Europe and Asia. We finished third at the 2022 Anatolian Rover Challenge.", "arc22.jpg", "https://verified.sertifier.com/en/verify/99099599512592/", "Verify certificate"),
("icpc","2021–2023 · Competitive programming","ICPC Asia West · 17th overall · Top 0.3%","I qualified three times, starting with MIST’s first appearance in 2021. In the 2023 season, Tariq Hasan Rizu, Munjib Hasan Chowdhury and I competed as MIST_FrostByte_1.2. We placed 17th among 72 finalists and 6th among teams from Bangladesh. It was MIST’s best finish to date. With more than 6,000 teams competing across the preliminary and regional rounds in Bangladesh, India, Pakistan, Afghanistan and Iran, our finish put us in approximately the top 0.3% of the original field.", "icpc-asia-west.jpg",MIST_REPORT,"MIST Computer Club report"),
("dhaka","2020–2023 · Competitive programming","Four-time ICPC Dhaka Regionalist","I qualified for the Dhaka Regional four times between 2020 and 2023. My best finish was 16th in a field of 300 teams.", "icpc-dhaka.jpg","",""),
("math","Undergraduate mathematics","6th place · National Undergraduate Mathematical Olympiad","I placed sixth among the top ten winners in the Dhaka North round, competing with 180+ top students from around 30 universities.", "undergrad-math-olympiad.jpg","",""),
("engineer","2024 · Professional recognition","Departmental Best Engineer Award · Samsung R&D Institute Bangladesh","Recognized in Q3 2024 for work on Tizen SDK development.", "samsung-best-engineer.jpg","",""),
("programmer","2021 · MIST CSE Talent Hunt","Best Programmer, Senior Level","Recognized in the senior programming category.", "bestProgrammerMistTH.png","",""),
("samurai","2022 · Hackathon","Code Samurai · Finalist","Qualified for the final round; ranked 27th among 250 teams in the preliminary round.", "code-samurai-2022.jpg","https://lightoj.com/contest/code-samurai-2022-preliminary/ranklist","Ranklist"),
("bdmo","2012–2018 · Mathematics","Bangladesh Mathematical Olympiad","Three regional championships, two runner-up placements and a national honorable mention in 2014.", "bdmo-high-school.jpg","",""),
("shaheen","2015 · School recognition","Student of the Year","BAF Shaheen College Jashore recognition for academic and extracurricular performance.", "shaheen-best-student.jpg","",""),
("inter","2014–2015 · Mathematics","Inter-Shaheen Math Competition","Our BAF Shaheen College Jashore team finished second among seven schools in two consecutive years. In 2015, I also received the highest individual score.", "inter-shaheen.jpg","",""),
]
def honor_card(p, entry):
    ident,meta,title,desc,img,url,label = entry
    media = photo(p,"achievements/"+img,title)
    target = url if ident in ("urc","ukras") else asset(p,"images/achievements/"+img)
    return f'<article class="panel honor-card" id="{ident}"><a class="honor-media" href="{target}">{media}</a><div class="honor-body"><span class="kicker">{meta}</span><h2>{escape(title)}</h2><p>{escape(desc)}</p>{external(url,label) if url else ""}</div></article>'

def honors(p):
    return intro("Honors &amp; achievements","International team awards in robotics, individual and team achievements in programming and mathematics, and professional recognition.") + f'<div class="honors-grid">{"".join(honor_card(p,x) for x in HONORS)}</div><section class="panel section-block final-section"><h2>Professional certification</h2><p>Samsung SWC Professional Certification · 2024</p></section>'

def service(p):
    return intro("Leadership &amp; service","Teaching, organizing contests and helping students develop mathematical and algorithmic thinking.") + f'''
    <section class="panel cv-section"><h2>University leadership</h2>
      {item("MIST Math Olympiad Club","President · Apr 2023–Feb 2024",["Organized at least five workshops and training sessions for students.", "Managed an intra-university mathematics Olympiad involving more than 100 participants from 12 departments.", "Promoted mathematical problem solving and Olympiad culture on campus."])}
      {item("MIST Computer Club","General Secretary · Apr 2023–Feb 2024; Vice President (Programming classes) · Apr 2022–Mar 2023",["Organized the Inter-Army University Programming Contest, prepared problem sets, set up the lab and served as an onsite judge. Around 50 teams from seven universities took part.", "Taught programming, data structures and algorithms through more than 50 classes; mentored over 120 students.", "Arranged more than ten practice contests and prepared new problems for junior students."])}
      {item("MIST Mongol Barota","Rover team member · 2021–2023",["Helped revive the student rover team and worked across the electrical and software subteams.", "Later led the autonomous navigation work, helping integrate and tune the autonomy stack."])}
    </section>
    <section class="panel cv-section final-section"><h2>National academic service</h2>
      {item("Bangladesh Mathematical Olympiad","Academic Team Member · Feb 2020–Mar 2024",["Set and evaluated problems for divisional and national rounds.", "Helped run the Sylhet regional round for more than 500 students. Visited rural schools and colleges through the national outreach program."])}
      {item("Bangladesh AI Olympiad","Question setter and onsite judge · Jan–Mar 2025",["Judged the online preliminary round with more than 300 participants and the national final for selection to the International AI Olympiad team."])}
    </section>'''

def contact(p):
    return intro("Contact","I welcome conversations about research, engineering and collaboration in robot perception, autonomous navigation and assistive robotics.") + f'''
    <section class="contact-layout">
      <div class="panel contact-main"><h2>Email</h2><p>The best way to reach me for academic and research discussions.</p><a class="email-large" href="mailto:{EMAIL}">{EMAIL}</a><div class="hero-actions">{link("mailto:"+EMAIL,"Email me","button primary")}<button class="button secondary copy-email" data-email="{EMAIL}" type="button" hidden>Copy email</button></div><p class="copy-status" role="status" aria-live="polite"></p>
      <form id="contact-form" hidden><h3>Write an email</h3>
      <label>Your name<input id="contact-name" name="name" autocomplete="name" required></label>
      <label>Your email<input id="contact-email" type="email" name="email" autocomplete="email" required></label>
      <label>Message<textarea id="contact-message" name="message" rows="5" required></textarea></label>
      <button class="button primary" type="submit">Open in email app</button>
      <p>You can review and send the message in your email app.</p></form></div>
      <div class="panel contact-profiles"><h2>Profiles</h2><a href="{SCHOLAR}">Google Scholar <span>Publications</span></a><a href="{GITHUB}">GitHub <span>Code &amp; projects</span></a><a href="{LINKEDIN}">LinkedIn <span>Professional profile</span></a><p><strong>Location</strong><br>Dhaka, Bangladesh</p></div>
    </section>'''

DESCRIPTION = "M Rayhan Ferdous Faisal, software engineer and researcher in robotics, autonomous navigation and sensor fusion. Publications, research projects, CV and honors."
page("", "About", DESCRIPTION, home)
page("about/", "About", DESCRIPTION, home, canonical="")
page("projects/", "Research & projects", "Rover autonomy, UVC-PURGE, assistive robot navigation, a chest X-ray thesis and engineering work at Samsung R&D.", projects)
page("publications/", "Publications", "Peer-reviewed IEEE Access and IEEE QPAIN publications and a thoracic disease classification manuscript under review.", publications)
page("resume/", "Curriculum vitae", "Academic curriculum vitae of M Rayhan Ferdous Faisal: research, publications, education, professional experience, honors and skills.", cv)
page("achievements/", "Honors & achievements", "Robotics, ICPC, mathematics and professional awards of M Rayhan Ferdous Faisal.", honors)
page("leadership/", "Leadership & service", "University leadership, teaching, competitive programming and mathematics Olympiad service.", service)
page("contact/", "Contact", "Contact M Rayhan Ferdous Faisal for academic research and engineering conversations.", contact)
