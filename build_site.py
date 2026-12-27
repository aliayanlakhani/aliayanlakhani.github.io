"""Builds index.html (English) and de.html (German) from one template.

Edit the content below and run:  python build_site.py
Files are written as UTF-8, so umlauts (ä, ö, ü, ß) display correctly.
"""
from html import escape

GH = "https://github.com/aliayanlakhani/"

EN = {
    "file": "index.html", "lang": "en", "other": ("DE", "de.html"),
    "title": "Ali Ayan Lakhani | Computational Mechanics, CAE & Simulation",
    "desc": "Ali Ayan Lakhani, M.Sc. Computational Mechanics student at TUM. CAE crash simulation (AUDI), uncertainty quantification, state estimation and computer vision (Krones).",
    "nav": ["Profile", "Experience", "Education", "Projects", "Skills", "Contact"],
    "role": "M.Sc. Computational Mechanics Student, Technical University of Munich",
    "summary": "Engineer with industry experience in CAE crash and structural simulation at AUDI AG and in computer vision at Krones AG. I combine FEM, uncertainty quantification and state estimation with solid programming in Python, MATLAB and C/C++.",
    "cv": [("CV (English, PDF)", "CV_Ali_Ayan_Lakhani_EN.pdf"), ("Lebenslauf (Deutsch)", "Lebenslauf_Ali_Ayan_Lakhani_DE.docx")],
    "contact_btn": "Contact me",
    "quick_title": "At a glance",
    "quick": [("Looking for", "Working student, internship, master thesis"), ("Field", "Computational Mechanics, CAE, Simulation"),
              ("Location", "Munich, Germany"), ("Languages", "English C1, German A2"), ("Email", '<a href="mailto:aliayanlakhani@gmail.com">aliayanlakhani@gmail.com</a>')],
    "highlights": [("AUDI AG", "CAE internship and B.Sc. thesis"), ("Krones AG", "Working student, AI / computer vision"),
                   ("~80 %", "of factory layout generation automated"), ("1.5", "B.Sc. thesis grade (German scale)")],
    "h_profile": "Profile",
    "profile": [
        "I studied Mechatronic Systems Engineering at Rhine-Waal University with a focus on simulation. My best results were in Modelling and Simulation (1.0), the Finite Element Method (1.3) and Multibody Dynamics (1.3).",
        "At AUDI in Neckarsulm I worked in crash and structural simulation, first as an intern on body structures for the A4/A5 (B10) and A7 (C9), then with my bachelor thesis on uncertainty quantification of crash boxes. Today I study Computational Mechanics at TUM and work at Krones on computer vision for engineering drawings.",
    ],
    "h_exp": "Experience",
    "exp": [
        ("10/2025 – present", "Raubling", "Working Student – AI / Computer Vision", "Krones AG", [
            "Develop computer vision pipelines that detect and localise machinery in CAD and factory layout drawings.",
            "Built rotation-invariant template matching (OpenCV, Canny, normalised cross-correlation) for low-texture engineering data.",
            "Trained and deployed YOLO and Detectron2 models, combined with classical methods for robustness.",
            "About 80 % of layout generation automated, with human-in-the-loop validation."], ["Python", "OpenCV", "YOLO", "Detectron2"]),
        ("11/2024 – 04/2025", "Neckarsulm", "Bachelor Thesis – CAE Crash Simulation", "AUDI AG", [
            "Thesis: “Uncertainty Quantification for Automotive Crash Boxes: A Monte Carlo Simulation Approach” (grade 1.5).",
            "Built a framework that propagates input uncertainties through PAM-CRASH simulations and evaluates the scatter of the structural response.",
            "Automated load cases and batch runs with Python, Bash and LoCo (SCALE)."], ["PAM-CRASH", "Python", "Bash", "Monte Carlo"]),
        ("04/2024 – 10/2024", "Neckarsulm", "Intern – CAE Structural Simulation", "AUDI AG", [
            "Validation experiments and parametric studies on CMS structures; improved simulation accuracy through material property analysis.",
            "Contributed to the design and optimisation of body structures for the Audi A4/A5 (B10) and A7 (C9)."], ["ANSA", "Animator4", "PAM-CRASH", "CATIA"]),
        ("09/2021 – 04/2024", "Kleve", "Student Assistant", "Rhine-Waal University of Applied Sciences", [
            "Study guidance, alumni relations and Welcome Center tutor for international students.",
            "Elected student member of the Examination Board (10/2021 – 10/2022)."], []),
        ("03/2022 – 04/2022", "Kleve", "CNC Manufacturing Intern", "Roterberg Maschinenbau GmbH", [
            "CNC milling and turning, basic welding and grinding, quality control."], []),
    ],
    "h_edu": "Education",
    "edu": [
        ("10/2025 – present", "Munich", "M.Sc. Computational Mechanics", "Technical University of Munich (TUM)", [
            "Finite Element Method, Continuum Mechanics, Computational Material Modelling, Computational Fluid Dynamics, AI in Computational Mechanics, Advanced Fluid Mechanics."], []),
        ("10/2020 – 04/2025", "Kleve", "B.Sc. Mechatronic Systems Engineering", "Rhine-Waal University of Applied Sciences", [
            "Focus: Simulation in Mechatronics. Final grade 2.0, thesis 1.5."], []),
        ("2009 – 2019", "Dubai", "IGCSE and A-Levels", "The Westminster School (GEMS Education)", [], []),
    ],
    "h_proj": "Projects",
    "sub_work": "University and industry projects",
    "sub_code": "Open-source code on GitHub",
    "proj": [
        ("Wölfel Group, since 11/2026", "Nonlinear Estimation of a Rotating Beam", "Physics-based model of a rotating cantilever beam with a MEMS accelerometer. Unscented Kalman Filter and particle filter reconstruct rotor orientation and deformation.", ["UKF", "Particle Filter", "Sensor Fusion"], None),
        ("TUM Software Lab with MathWorks, since 03/2026", "Simulation and Path Planning for a Rescue Drone", "MATLAB, Simulink and Simscape Multibody framework with degraded GNSS, A* path planning and a YOLOv8 RGB/thermal perception pipeline.", ["MATLAB", "Simulink", "Simscape", "YOLOv8"], None),
        ("AUDI Hackathon 2023", "Winning Team: LLM Tools for Internal Processes", "AI solution using Large Language Models and Java to improve internal workflows.", ["LLM", "Java"], None),
        ("Rhine-Waal University, 2021 – 2023", "Robotics and Embedded Systems", "Line-following robot (ROS, OpenCV), IEEE autonomous delivery robot, microcontroller data logger in C.", ["ROS", "Python", "C"], None),
    ],
    "code": [
        ("Python", "2D FEM Solver (Plane Stress)", "Finite element solver written from scratch, verified by patch test and against beam theory (0.4 % error).", ["FEM", "NumPy", "SciPy"], "fem2d-plane-stress"),
        ("Python", "Crash Box Uncertainty Quantification", "Monte Carlo and Latin Hypercube sampling, failure probability and Sobol sensitivity indices.", ["UQ", "Monte Carlo", "Sobol"], "crashbox-uq-monte-carlo"),
        ("Python", "UKF vs. Particle Filter", "Benchmark of two nonlinear estimators on a pendulum measured with accelerometer and gyroscope.", ["UKF", "Particle Filter"], "pendulum-ukf-vs-particle-filter"),
        ("Python", "Crash Simulation Quality Checks", "Energy balance, hourglass energy and crush force metrics for OpenRadioss and PAM-CRASH results.", ["OpenRadioss", "Explicit FEM"], "openradioss-crash-postprocessing"),
    ],
    "code_link": "View code on GitHub",
    "h_skills": "Skills",
    "skills": [
        ("Simulation methods", "FEM, CFD, Continuum Mechanics, Material Modelling, Crash Simulation, Multibody Dynamics, Uncertainty Quantification"),
        ("CAE software", "PAM-CRASH, ANSA, Animator4, Ansys Mechanical, OpenRadioss, MATLAB/Simulink, Simscape"),
        ("Programming", "Python, MATLAB, C/C++, Java, Bash, ROS"),
        ("AI and estimation", "Computer Vision, Deep Learning, YOLO, Detectron2, Kalman and Particle Filters"),
        ("CAD", "CATIA, SolidWorks"),
        ("Languages", "English (C1), German (A2), Urdu (native), Arabic (A2)"),
        ("Certifications", "Associate – Mechanical Design; Scientific Computing – OpenRadioss"),
    ],
    "h_contact": "Contact",
    "contact": "I am open to working student positions, internships and master thesis topics in computational mechanics, CAE and simulation. I usually reply within one day.",
    "rights": "Ali Ayan Lakhani",
}

DE = {
    "file": "de.html", "lang": "de", "other": ("EN", "index.html"),
    "title": "Ali Ayan Lakhani | Computational Mechanics, CAE & Simulation",
    "desc": "Ali Ayan Lakhani, Masterstudent Computational Mechanics an der TUM. CAE-Crashsimulation (AUDI), Unsicherheitsquantifizierung, Zustandsschätzung und Computer Vision (Krones).",
    "nav": ["Profil", "Erfahrung", "Ausbildung", "Projekte", "Kenntnisse", "Kontakt"],
    "role": "Masterstudent Computational Mechanics, Technische Universität München",
    "summary": "Ingenieur mit Praxiserfahrung in der CAE-Crash- und Struktursimulation bei der AUDI AG und in Computer Vision bei der Krones AG. Ich verbinde FEM, Unsicherheitsquantifizierung und Zustandsschätzung mit fundierter Programmierung in Python, MATLAB und C/C++.",
    "cv": [("Lebenslauf (Deutsch)", "Lebenslauf_Ali_Ayan_Lakhani_DE.docx"), ("CV (English, PDF)", "CV_Ali_Ayan_Lakhani_EN.pdf")],
    "contact_btn": "Kontakt aufnehmen",
    "quick_title": "Auf einen Blick",
    "quick": [("Gesucht", "Werkstudentenstelle, Praktikum, Masterarbeit"), ("Bereich", "Computational Mechanics, CAE, Simulation"),
              ("Ort", "München"), ("Sprachen", "Englisch C1, Deutsch A2"), ("E-Mail", '<a href="mailto:aliayanlakhani@gmail.com">aliayanlakhani@gmail.com</a>')],
    "highlights": [("AUDI AG", "CAE-Praktikum und Bachelorarbeit"), ("Krones AG", "Werkstudent KI / Computer Vision"),
                   ("~80 %", "der Fabriklayout-Erstellung automatisiert"), ("1,5", "Note der Bachelorarbeit")],
    "h_profile": "Profil",
    "profile": [
        "Ich habe Mechatronic Systems Engineering an der Hochschule Rhein-Waal mit Schwerpunkt Simulation studiert. Meine besten Ergebnisse: Modelling and Simulation (1,0), Finite-Elemente-Methode (1,3) und Mehrkörperdynamik (1,3).",
        "Bei der AUDI AG in Neckarsulm war ich in der Crash- und Struktursimulation tätig, zunächst als Praktikant an Karosseriestrukturen für A4/A5 (B10) und A7 (C9), danach mit meiner Bachelorarbeit zur Unsicherheitsquantifizierung von Crashboxen. Heute studiere ich Computational Mechanics an der TUM und arbeite bei Krones an Computer Vision für technische Zeichnungen.",
    ],
    "h_exp": "Berufserfahrung",
    "exp": [
        ("10/2025 – heute", "Raubling", "Werkstudent – KI / Computer Vision", "Krones AG", [
            "Entwicklung von Computer-Vision-Pipelines zur Erkennung und Lokalisierung von Maschinen in CAD- und Fabriklayouts.",
            "Rotationsinvariantes Template-Matching (OpenCV, Canny, normierte Kreuzkorrelation) für texturarme technische Daten.",
            "Training und Einsatz von YOLO- und Detectron2-Modellen in Kombination mit klassischen Verfahren.",
            "Rund 80 % der Layout-Erstellung automatisiert, mit Human-in-the-Loop-Validierung."], ["Python", "OpenCV", "YOLO", "Detectron2"]),
        ("11/2024 – 04/2025", "Neckarsulm", "Bachelorarbeit – CAE-Crashsimulation", "AUDI AG", [
            "Thema: „Uncertainty Quantification for Automotive Crash Boxes: A Monte Carlo Simulation Approach“ (Note 1,5).",
            "Framework zur Propagation von Eingangsunsicherheiten durch PAM-CRASH-Simulationen und Bewertung der Streuung der Strukturantwort.",
            "Automatisierte Lastfälle und Batch-Rechnungen mit Python, Bash und LoCo (SCALE)."], ["PAM-CRASH", "Python", "Bash", "Monte Carlo"]),
        ("04/2024 – 10/2024", "Neckarsulm", "Praktikant – CAE-Struktursimulation", "AUDI AG", [
            "Validierungsversuche und Parameterstudien an CMS-Strukturen; höhere Simulationsgenauigkeit durch Analyse von Materialkennwerten.",
            "Mitarbeit an Auslegung und Optimierung von Karosseriestrukturen für Audi A4/A5 (B10) und A7 (C9)."], ["ANSA", "Animator4", "PAM-CRASH", "CATIA"]),
        ("09/2021 – 04/2024", "Kleve", "Studentische Hilfskraft", "Hochschule Rhein-Waal", [
            "Studienberatung, Alumni-Relations und Tutor im Welcome Center für internationale Studierende.",
            "Gewähltes studentisches Mitglied des Prüfungsausschusses (10/2021 – 10/2022)."], []),
        ("03/2022 – 04/2022", "Kleve", "Praktikant CNC-Fertigung", "Roterberg Maschinenbau GmbH", [
            "CNC-Fräsen und -Drehen, Grundlagen Schweißen und Schleifen, Qualitätskontrolle."], []),
    ],
    "h_edu": "Ausbildung",
    "edu": [
        ("10/2025 – heute", "München", "M.Sc. Computational Mechanics", "Technische Universität München (TUM)", [
            "Finite-Elemente-Methode, Kontinuumsmechanik, Computational Material Modeling, Numerische Strömungsmechanik (CFD), KI in der Computational Mechanics, Advanced Fluid Mechanics."], []),
        ("10/2020 – 04/2025", "Kleve", "B.Sc. Mechatronic Systems Engineering", "Hochschule Rhein-Waal", [
            "Schwerpunkt: Simulation in der Mechatronik. Gesamtnote 2,0, Bachelorarbeit 1,5."], []),
        ("2009 – 2019", "Dubai", "IGCSE und A-Levels", "The Westminster School (GEMS Education)", [], []),
    ],
    "h_proj": "Projekte",
    "sub_work": "Hochschul- und Industrieprojekte",
    "sub_code": "Open-Source-Code auf GitHub",
    "proj": [
        ("Wölfel Group, seit 11/2026", "Nichtlineare Schätzung eines rotierenden Balkens", "Physikbasiertes Modell eines rotierenden Kragbalkens mit MEMS-Beschleunigungssensor. Unscented Kalman Filter und Partikelfilter rekonstruieren Orientierung und Verformung.", ["UKF", "Partikelfilter", "Sensorfusion"], None),
        ("TUM Software Lab mit MathWorks, seit 03/2026", "Simulation und Pfadplanung für eine Rettungsdrohne", "Framework in MATLAB, Simulink und Simscape Multibody mit gestörtem GNSS, A*-Pfadplanung und YOLOv8-Wahrnehmung (RGB/Thermal).", ["MATLAB", "Simulink", "Simscape", "YOLOv8"], None),
        ("AUDI Hackathon 2023", "Siegerteam: LLM-Werkzeuge für interne Prozesse", "KI-Lösung mit Large Language Models und Java zur Verbesserung interner Abläufe.", ["LLM", "Java"], None),
        ("Hochschule Rhein-Waal, 2021 – 2023", "Robotik und Embedded Systems", "Linienfolge-Roboter (ROS, OpenCV), IEEE-Lieferroboter, Mikrocontroller-Datenlogger in C.", ["ROS", "Python", "C"], None),
    ],
    "code": [
        ("Python", "2D-FEM-Solver (ebener Spannungszustand)", "Selbst entwickelter Finite-Elemente-Solver, verifiziert durch Patch-Test und Balkentheorie (0,4 % Abweichung).", ["FEM", "NumPy", "SciPy"], "fem2d-plane-stress"),
        ("Python", "Unsicherheitsquantifizierung einer Crashbox", "Monte-Carlo- und Latin-Hypercube-Sampling, Versagenswahrscheinlichkeit und Sobol-Sensitivitätsindizes.", ["UQ", "Monte Carlo", "Sobol"], "crashbox-uq-monte-carlo"),
        ("Python", "UKF vs. Partikelfilter", "Vergleich zweier nichtlinearer Schätzer an einem Pendel mit Beschleunigungssensor und Gyroskop.", ["UKF", "Partikelfilter"], "pendulum-ukf-vs-particle-filter"),
        ("Python", "Qualitätsprüfung von Crashsimulationen", "Energiebilanz, Hourglass-Energie und Crashkraft-Kennwerte für OpenRadioss- und PAM-CRASH-Ergebnisse.", ["OpenRadioss", "Explizite FEM"], "openradioss-crash-postprocessing"),
    ],
    "code_link": "Code auf GitHub ansehen",
    "h_skills": "Kenntnisse",
    "skills": [
        ("Simulationsmethoden", "FEM, CFD, Kontinuumsmechanik, Materialmodellierung, Crashsimulation, Mehrkörperdynamik, Unsicherheitsquantifizierung"),
        ("CAE-Software", "PAM-CRASH, ANSA, Animator4, Ansys Mechanical, OpenRadioss, MATLAB/Simulink, Simscape"),
        ("Programmierung", "Python, MATLAB, C/C++, Java, Bash, ROS"),
        ("KI und Schätzverfahren", "Computer Vision, Deep Learning, YOLO, Detectron2, Kalman- und Partikelfilter"),
        ("CAD", "CATIA, SolidWorks"),
        ("Sprachen", "Englisch (C1), Deutsch (A2), Urdu (Muttersprache), Arabisch (A2)"),
        ("Zertifikate", "Associate – Mechanical Design; Scientific Computing – OpenRadioss"),
    ],
    "h_contact": "Kontakt",
    "contact": "Ich freue mich über Angebote für Werkstudentenstellen, Praktika und Masterarbeiten in Computational Mechanics, CAE und Simulation. Ich antworte in der Regel innerhalb eines Tages.",
    "rights": "Ali Ayan Lakhani",
}

IDS = ["profile", "experience", "education", "projects", "skills", "contact"]


def keys(items):
    return '<div class="keys">' + "".join(f"<span>{escape(k)}</span>" for k in items) + "</div>" if items else ""


def entries(rows):
    out = []
    for when, where, title, org, bullets, tags in rows:
        ul = "<ul>" + "".join(f"<li>{escape(b)}</li>" for b in bullets) + "</ul>" if bullets else ""
        out.append(f'<div class="entry"><div class="when">{escape(when)}<span>{escape(where)}</span></div>'
                   f'<div><h3>{escape(title)}</h3><p class="org">{escape(org)}</p>{ul}{keys(tags)}</div></div>')
    return "\n".join(out)


def cards(rows, link_text):
    out = []
    for ctx, title, text, tags, repo in rows:
        link = f'<p style="margin-top:10px"><a href="{GH}{repo}" target="_blank" rel="noopener">{escape(link_text)} →</a></p>' if repo else ""
        out.append(f'<article class="card"><p class="context">{escape(ctx)}</p><h3>{escape(title)}</h3>'
                   f'<p>{escape(text)}</p>{link}{keys(tags)}</article>')
    return '<div class="grid">' + "\n".join(out) + "</div>"


def page(L):
    nav = "".join(f'<a href="#{i}">{escape(n)}</a>' for i, n in zip(IDS, L["nav"]))
    code, other = L["lang"].upper(), L["other"]
    lang = (f'<span>{code}</span><a href="{other[1]}" hreflang="{other[0].lower()}">{other[0]}</a>' if code == "EN"
            else f'<a href="{other[1]}" hreflang="en">{other[0]}</a><span>{code}</span>')
    btns = (f'<a class="btn primary" href="{L["cv"][0][1]}" download>{escape(L["cv"][0][0])}</a>'
            f'<a class="btn" href="{L["cv"][1][1]}" download>{escape(L["cv"][1][0])}</a>'
            f'<a class="btn" href="https://www.linkedin.com/in/ali-ayan-lakhani" target="_blank" rel="noopener">LinkedIn</a>'
            f'<a class="btn" href="{GH}" target="_blank" rel="noopener">GitHub</a>')
    quick = "".join(f"<dt>{escape(k)}</dt><dd>{v if k in ('Email', 'E-Mail') else escape(v)}</dd>" for k, v in L["quick"])
    hl = "".join(f"<div><strong>{escape(a)}</strong><span>{escape(b)}</span></div>" for a, b in L["highlights"])
    profile = "".join(f'<p style="margin-bottom:12px">{escape(p)}</p>' for p in L["profile"])
    skills = "".join(f"<dt>{escape(a)}</dt><dd>{escape(b)}</dd>" for a, b in L["skills"])
    return f"""<!DOCTYPE html>
<html lang="{L['lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(L['title'])}</title>
<meta name="description" content="{escape(L['desc'])}">
<meta name="author" content="Ali Ayan Lakhani">
<link rel="alternate" hreflang="en" href="https://aliayanlakhani.github.io/">
<link rel="alternate" hreflang="de" href="https://aliayanlakhani.github.io/de.html">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/main.css">
</head>
<body>
<header class="nav"><div class="wrap nav-inner">
  <a href="#top" class="brand">Ali Ayan Lakhani</a>
  <nav>{nav}</nav>
  <div class="lang">{lang}</div>
  <button class="menu" aria-label="Menu" onclick="document.body.classList.toggle('open')">☰</button>
</div></header>

<main id="top" class="wrap">
<section class="hero"><div class="hero-grid">
  <div>
    <h1>Ali Ayan Lakhani</h1>
    <p class="role">{escape(L['role'])}</p>
    <p class="summary">{escape(L['summary'])}</p>
    <div class="actions">{btns}</div>
  </div>
  <aside class="quick"><h2>{escape(L['quick_title'])}</h2><dl>{quick}</dl></aside>
</div>
<div class="highlights">{hl}</div>
</section>

<section id="profile" class="section"><h2>{escape(L['h_profile'])}</h2>{profile}</section>
<section id="experience" class="section"><h2>{escape(L['h_exp'])}</h2>{entries(L['exp'])}</section>
<section id="education" class="section"><h2>{escape(L['h_edu'])}</h2>{entries(L['edu'])}</section>
<section id="projects" class="section"><h2>{escape(L['h_proj'])}</h2>
<h3 class="subhead">{escape(L['sub_work'])}</h3>{cards(L['proj'], L['code_link'])}
<h3 class="subhead">{escape(L['sub_code'])}</h3>{cards(L['code'], L['code_link'])}
</section>
<section id="skills" class="section"><h2>{escape(L['h_skills'])}</h2><dl class="skills">{skills}</dl></section>
<section id="contact" class="section"><h2>{escape(L['h_contact'])}</h2>
<div class="contact-box"><p>{escape(L['contact'])}</p>
<a class="btn primary" href="mailto:aliayanlakhani@gmail.com">aliayanlakhani@gmail.com</a></div></section>
</main>
<footer class="wrap foot">© 2026 {escape(L['rights'])} · München</footer>
<script>document.querySelectorAll('.nav nav a').forEach(a=>a.addEventListener('click',()=>document.body.classList.remove('open')));</script>
</body>
</html>
"""


if __name__ == "__main__":
    for L in (EN, DE):
        with open(L["file"], "w", encoding="utf-8", newline="\n") as fh:
            fh.write(page(L))
        print("wrote", L["file"])
