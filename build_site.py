"""Builds index.html (English) and de.html (German) from one template.

Edit the content below and run:  python build_site.py
Files are written as UTF-8, so umlauts (ä, ö, ü, ß) display correctly.
Diagrams live in assets/diagrams.js and are referenced by name (fem, montecarlo, estimator, crash, vision).
"""
import json
from html import escape as e

GH = "https://github.com/aliayanlakhani/"
LI = "https://www.linkedin.com/in/ali-ayan-lakhani"
MAIL = "aliayanlakhani@gmail.com"

EN = dict(
    file="index.html", lang="en", other=("DE", "de.html"),
    title="Ali Ayan Lakhani · Computational Mechanics, CAE & Simulation",
    desc="Ali Ayan Lakhani, M.Sc. Computational Mechanics student at TUM. CAE crash simulation and uncertainty quantification (AUDI), computer vision (Krones), nonlinear state estimation.",
    nav=[("work", "Work"), ("code", "Code"), ("experience", "Experience"), ("skills", "Skills"), ("contact", "Contact")],
    kicker="M.Sc. Computational Mechanics · TUM · Munich",
    h1='A simulation is only as good as its <span class="nw"><em>error bar</em>.</span>',
    sub=("Crash boxes at AUDI. A rotor blade with one sensor. A rescue drone in the Alps.", "One question every time: how far can we trust the answer?"),
    see="See the work", rail=["Start", "Work", "Code", "Journey", "Skills", "Contact"],
    wire_label="FIG.00 · pick and place: a robot arm detects a word and swaps it into the headline",
    words=["error bar", "mesh", "material model", "boundary conditions", "load case", "validation"],
    claim="I turn mechanics into reliable numbers: crash simulation, uncertainty quantification and state estimation.",
    lead="Simulation engineer in training with industry experience at AUDI AG (CAE crash simulation) and Krones AG (computer vision). I build the model, write the code that runs it, and check whether the answer can be trusted.",
    creds="AUDI · Krones · Wölfel · MathWorks  |  B.Sc. thesis 1.5  |  B.Sc. Mechatronics (Simulation)",
    cv=("CV · English [PDF]", "CV_Ali_Ayan_Lakhani_EN.pdf", "Lebenslauf · Deutsch [PDF]", "Lebenslauf_Ali_Ayan_Lakhani_DE.pdf"),
    hero_panel=("FIG.01 · Q4 cantilever, bending stress", "live", "hand-written canvas, no library", "session"),
    console=("My work, running", "FIG.01 · wind turbine blade with one MEMS sensor: particle filter vs. truth", "TUM × Wölfel Group · one MEMS accelerometer",
             "FIG.02 · my 3D A* reference flown by the multibody VTOL", "Figure 1, left: a rotor blade carries one MEMS accelerometer; my bootstrap particle filter recovers rotor azimuth and blade bending from it, starting from an unknown phase. Right: a 1.34 km corridor planned with 3D A* and flown by the Simscape Multibody drone through hover, transition and cruise. Both panels replay my own simulation output."),
    metrics=[("~80 %", "of factory layout generation automated at Krones"), ("1.5", "B.Sc. thesis grade: crash box UQ at AUDI"),
             ("1.0", "Modelling and Simulation (B.Sc.)"), ("4", "industry partners: AUDI, Krones, Wölfel, MathWorks")],
    ch_work=("CH.01", "Selected work", "systems built end to end"),
    work=[
        dict(diagram="crash", fig="FIG.02 · progressive folding, force–displacement", meta=["AUDI AG", "B.Sc. thesis", "grade 1.5"], status="completed 04/2025",
             title="Uncertainty quantification for automotive crash boxes",
             text="How much does the crash response of a crash box scatter when material and wall thickness vary within tolerance? I built a Monte Carlo framework around PAM-CRASH that answers this with statistics instead of a single nominal run.",
             bullets=["Sampled material and geometry parameters and generated the load cases automatically with Python, Bash and LoCo (SCALE).",
                      "Ran batches of explicit crash simulations and evaluated force level and energy absorption statistically.",
                      "Before the thesis: six-month CAE internship on body structures for the Audi A4/A5 (B10) and A7 (C9) in ANSA, PAM-CRASH and Animator4."],
             stack="pam-crash · ansa · animator4 · python · bash · loco · monte carlo"),
        dict(diagram="vision", fig="FIG.03 · equipment detection on a layout drawing", meta=["Krones AG", "working student"], status="since 10/2025",
             title="Finding machines in factory layout drawings",
             text="Factory layouts are drawn in CAD, but placing the 3D machine models still took manual work. I build the computer vision pipeline that finds each machine in the drawing and returns its position and orientation.",
             bullets=["Rotation-invariant template matching (OpenCV, Canny, normalised cross-correlation) for low-texture engineering drawings.",
                      "YOLO and Detectron2 detectors, combined with the classical matcher for robustness.",
                      "About 80 % of layout generation automated; engineers confirm the result in a human-in-the-loop step."],
             stack="python · opencv · yolo · detectron2 · ncc · canny"),
        dict(diagram="assets/img/beam_filter_comparison.png", src="8 scenarios × 10 runs", fig="FIG.04 · EKF / UKF / EnKF / PF across 8 scenarios", meta=["Wölfel Group", "TUM project"], status="since 11/2026",
             title="Orientation and deformation of a rotating beam from one accelerometer",
             text="A rotating cantilever beam carries a single tri-axial MEMS accelerometer. The goal is to reconstruct rotor angle and out-of-plane deformation from it.",
             bullets=["Physics-based simulation that separates gravitational, centripetal, tangential and elastic contributions.",
                      "Bootstrap particle filter, EKF, UKF and EnKF on the same model: azimuth error 0.20–0.27°, bending error 0.8–1.0 mm.",
                      "Showed that the particle filter collapses at 25 Hz sampling (ESS < 1 %) while EKF and UKF stay accurate, and that a vertical rotor axis is unobservable for every filter.",
                      "Sensor placement study: best position 0.7–0.8 L along the beam."],
             stack="ukf · particle filter · sensor fusion · structural dynamics · python"),
        dict(diagram="assets/img/pp_window_3d.png", src='<a href="https://github.com/andreas-apostolatos/Software-Lab-2026-Virtual-Development-of-Multi-Modal-Locomotion-Robots" target="_blank" rel="noopener">team repo (private) →</a>', fig="FIG.05 · 3D A* reference through two walls, coloured by planned speed", meta=["TUM × MathWorks", "Software Lab", "my part: path planning"], status="03/2026 – 12/2026",
             title="3D path planning for an alpine rescue VTOL",
             text="The team built a compound VTOL in Simscape Multibody. I own the path planning: from start, goal and obstacle map to a flyable [X, Y, Z, V] reference that the flight controller follows.",
             bullets=["26-direction 3D A* on a voxel grid with a continuous clearance guarantee (d_safe = 1.5 m, exact box distance).",
                      "String pulling, arc fillets that keep the clearance, and a curvature-limited speed profile that brakes before turns and stops at the goal.",
                      "Planning in 8.5 ms (median) on a 30 × 30 × 15 m arena and 1.16 s for a 1.34 km corridor; closed-loop RMS tracking 0.30–0.42 m in hover scenarios.",
                      "Live planner with Kalman tracking of moving obstacles and 1 Hz replanning: 20/20 goals in random worlds, no collisions."],
             stack="matlab · simulink · simscape multibody · 3d a* · kalman tracking · lqi integration"),
        dict(diagram="assets/img/pp_rgb_lwir_streams.png", src="dual-stream prototype", fig="FIG.06 · parallel YOLOv8 on RGB and thermal (LWIR) streams", meta=["TUM × MathWorks", "Software Lab", "my part: perception"], status="03/2026 – 12/2026",
             title="Finding people in snow, fog and darkness",
             text="A colour camera loses contrast over snow and at night; body heat does not. I designed the sensor concept and built the detection prototype that turns camera frames into a target position for the planner.",
             bullets=["Sensor concept and placement: LWIR thermal and RGB cameras on the lower fuselage centreline, GNSS/IMU for pose, optional LiDAR.",
                      "Dual-stream YOLOv8 detection in MATLAB with boxes and pixel centres per target (thermal detection confidence 0.93 in the example).",
                      "Geolocalization from pixel centre and drone pose to a map coordinate, designed as the planner's goal input (link not yet closed)."],
             stack="matlab · yolov8 · computer vision · lwir thermal · sensor fusion"),
    ],
    ch_code=("CH.02", "Open-source code", "verified against theory"),
    code=[
        ("vtol-sar-path-planning-perception", "VTOL path planning & perception", "My part of the TUM × MathWorks Software Lab: 3D A*, clearance-safe smoothing, speed profiles, live replanning and RGB + thermal YOLOv8 detection.", "matlab · simulink · a* · yolov8"),
        ("rotating-beam-state-estimation", "Rotating beam state estimation", "Modal beam and sensor model, particle filter, EKF, UKF and EnKF, 8 scenarios × 10 Monte Carlo runs and a sensor placement study.", "python · particle filter · ukf · structural dynamics"),
        ("fem2d-plane-stress", "2D FEM solver", "Q4 plane-stress solver written from scratch. Passes the patch test and converges to Timoshenko beam theory (0.4 % error).", "python · numpy · scipy · fem"),
        ("crashbox-uq-monte-carlo", "Crash box UQ", "Monte Carlo and Latin Hypercube sampling, FOSM, failure probability and Sobol indices on an analytical crash box model.", "python · uq · sobol"),
        ("openradioss-crash-postprocessing", "Crash result checks", "Energy balance, hourglass energy, added mass and crush force metrics for OpenRadioss and PAM-CRASH time histories.", "python · openradioss · explicit fem"),
    ],
    code_link="view on github →",
    ch_exp=("CH.03", "Experience & education", "one through-line: simulation"),
    timeline=[
        ("10/2025 – now", "Raubling", "Working Student – AI / Computer Vision", "Krones AG", "Computer vision pipelines for equipment detection in CAD layouts; about 80 % of layout generation automated.", True),
        ("10/2025 – now", "Munich", "M.Sc. Computational Mechanics", "Technical University of Munich", "FEM, continuum mechanics, material modelling, CFD, AI in computational mechanics.", True),
        ("11/2024 – 04/2025", "Neckarsulm", "Bachelor Thesis – CAE Crash Simulation", "AUDI AG", "Monte Carlo uncertainty quantification for crash boxes in PAM-CRASH. Grade 1.5.", False),
        ("04/2024 – 10/2024", "Neckarsulm", "Intern – CAE Structural Simulation", "AUDI AG", "Validation experiments and parametric studies on CMS structures; body structures for A4/A5 (B10) and A7 (C9).", False),
        ("09/2021 – 04/2024", "Kleve", "Student Assistant · Examination Board", "Rhine-Waal University", "Study guidance and Welcome Center tutor; elected student member of the Examination Board.", False),
        ("10/2020 – 04/2025", "Kleve", "B.Sc. Mechatronic Systems Engineering", "Rhine-Waal University", "Focus: Simulation in Mechatronics. Final grade 2.0; FEM 1.3, Multibody Dynamics 1.3, Modelling and Simulation 1.0.", False),
        ("2023", "Germany", "AUDI Hackathon – winning team", "AUDI AG", "LLM-based tool for internal processes, built in Java.", False),
    ],
    ch_skills=("CH.04", "Capabilities", "methods, tools, languages"),
    caps=[
        ("Simulation", ["FEM, CFD, continuum mechanics", "Crash and structural simulation", "Material modelling, multibody dynamics", "Uncertainty quantification, Monte Carlo, Sobol"]),
        ("Tools & code", ["PAM-CRASH, ANSA, Animator4, Ansys, OpenRadioss", "MATLAB / Simulink / Simscape", "Python, C/C++, Java, Bash", "CATIA, SolidWorks"]),
        ("Estimation & AI", ["Unscented Kalman Filter, particle filter", "Sensor fusion", "Computer vision: OpenCV, YOLO, Detectron2", "Languages: English C1, German B2, Urdu native"]),
    ],
    ch_contact=("CH.05", "Contact", "let's talk"),
    contact_h="Interested in simulation, CAE or a joint thesis topic?",
    contact_p="I am always glad to exchange ideas on computational mechanics, crash and structural simulation or scientific machine learning. Based in Munich.",
    term=[("email", f'<a href="mailto:{MAIL}">{MAIL}</a>'), ("linkedin", f'<a href="{LI}" target="_blank" rel="noopener">ali-ayan-lakhani</a>'),
          ("github", f'<a href="{GH}" target="_blank" rel="noopener">aliayanlakhani</a>'), ("location", "Munich, Germany")],
    mail_btn="Send an email",
    foot="Built by hand: HTML, CSS and canvas, no framework.",
)

DE = dict(
    file="de.html", lang="de", other=("EN", "index.html"),
    title="Ali Ayan Lakhani · Computational Mechanics, CAE & Simulation",
    desc="Ali Ayan Lakhani, Masterstudent Computational Mechanics an der TUM. CAE-Crashsimulation und Unsicherheitsquantifizierung (AUDI), Computer Vision (Krones), nichtlineare Zustandsschätzung.",
    nav=[("work", "Projekte"), ("code", "Code"), ("experience", "Werdegang"), ("skills", "Kenntnisse"), ("contact", "Kontakt")],
    kicker="M.Sc. Computational Mechanics · TUM · München",
    h1='Eine Simulation ist nur so gut wie ihr <span class="nw"><em>Fehlerbalken</em>.</span>',
    sub=("Crashboxen bei AUDI. Ein Rotorblatt mit einem Sensor. Eine Rettungsdrohne in den Alpen.", "Jedes Mal dieselbe Frage: Wie weit können wir dem Ergebnis trauen?"),
    see="Zu den Projekten", rail=["Start", "Projekte", "Code", "Werdegang", "Kenntnisse", "Kontakt"],
    wire_label="ABB.00 · Pick and Place: ein Roboterarm erkennt ein Wort und setzt es in die Überschrift",
    words=["Fehlerbalken", "Netz", "Materialmodell", "Lastfall", "Ersatzmodell", "Konfidenzintervall"],
    claim="Ich mache aus Mechanik belastbare Zahlen: Crashsimulation, Unsicherheitsquantifizierung und Zustandsschätzung.",
    lead="Angehender Simulationsingenieur mit Praxiserfahrung bei der AUDI AG (CAE-Crashsimulation) und der Krones AG (Computer Vision). Ich baue das Modell, schreibe den Code dazu und prüfe, ob man dem Ergebnis trauen kann.",
    creds="AUDI · Krones · Wölfel · MathWorks  |  Bachelorarbeit 1,5  |  B.Sc. Mechatronik (Simulation)",
    cv=("Lebenslauf · Deutsch [PDF]", "Lebenslauf_Ali_Ayan_Lakhani_DE.pdf", "CV · English [PDF]", "CV_Ali_Ayan_Lakhani_EN.pdf"),
    hero_panel=("ABB.01 · Q4-Kragbalken, Biegespannung", "live", "handgeschriebenes Canvas, ohne Bibliothek", "Sitzung"),
    console=("Meine Arbeit, live", "ABB.01 · Windturbinenblatt mit einem MEMS-Sensor: Partikelfilter vs. Wahrheit", "TUM × Wölfel Group · ein MEMS-Sensor",
             "ABB.02 · meine 3D-A*-Referenz, geflogen vom Mehrkörpermodell", "Abbildung 1, links: Ein Rotorblatt trägt einen einzigen MEMS-Sensor; mein Bootstrap-Partikelfilter rekonstruiert daraus Rotorwinkel und Blattbiegung, ausgehend von unbekannter Phase. Rechts: ein 1,34 km langer Korridor, mit 3D-A* geplant und vom Simscape-Multibody-Modell in Schwebeflug, Transition und Reiseflug geflogen. Beide Diagramme spielen meine eigenen Simulationsergebnisse ab."),
    metrics=[("~80 %", "der Fabriklayout-Erstellung bei Krones automatisiert"), ("1,5", "Bachelorarbeit: UQ von Crashboxen bei AUDI"),
             ("1,0", "Modelling and Simulation (B.Sc.)"), ("4", "Industriepartner: AUDI, Krones, Wölfel, MathWorks")],
    ch_work=("KAP.01", "Ausgewählte Projekte", "von Anfang bis Ende umgesetzt"),
    work=[
        dict(diagram="crash", fig="ABB.02 · Faltenbildung, Kraft-Weg-Verlauf", meta=["AUDI AG", "Bachelorarbeit", "Note 1,5"], status="abgeschlossen 04/2025",
             title="Unsicherheitsquantifizierung für Crashboxen",
             text="Wie stark streut das Crashverhalten einer Crashbox, wenn Werkstoff und Wandstärke innerhalb der Toleranzen schwanken? Ich habe ein Monte-Carlo-Framework um PAM-CRASH aufgebaut, das diese Frage statistisch statt mit einer einzelnen Nominalrechnung beantwortet.",
             bullets=["Variation von Werkstoff- und Geometrieparametern, automatische Lastfallerstellung mit Python, Bash und LoCo (SCALE).",
                      "Batch-Rechnungen expliziter Crashsimulationen und statistische Auswertung von Kraftniveau und Energieaufnahme.",
                      "Davor: sechsmonatiges CAE-Praktikum an Karosseriestrukturen für Audi A4/A5 (B10) und A7 (C9) mit ANSA, PAM-CRASH und Animator4."],
             stack="pam-crash · ansa · animator4 · python · bash · loco · monte carlo"),
        dict(diagram="vision", fig="ABB.03 · Maschinenerkennung im Layout", meta=["Krones AG", "Werkstudent"], status="seit 10/2025",
             title="Maschinen in Fabriklayouts automatisch finden",
             text="Fabriklayouts entstehen im CAD, die 3D-Maschinenmodelle wurden aber noch von Hand platziert. Ich entwickle die Computer-Vision-Pipeline, die jede Maschine in der Zeichnung findet und Position und Orientierung liefert.",
             bullets=["Rotationsinvariantes Template-Matching (OpenCV, Canny, normierte Kreuzkorrelation) für texturarme technische Zeichnungen.",
                      "YOLO- und Detectron2-Detektoren in Kombination mit klassischem Matching für höhere Robustheit.",
                      "Rund 80 % der Layout-Erstellung automatisiert; Ingenieure bestätigen das Ergebnis im Human-in-the-Loop-Schritt."],
             stack="python · opencv · yolo · detectron2 · ncc · canny"),
        dict(diagram="assets/img/beam_filter_comparison.png", src="8 Szenarien × 10 Läufe", fig="ABB.04 · EKF / UKF / EnKF / PF in 8 Szenarien", meta=["Wölfel Group", "TUM-Projekt"], status="seit 11/2026",
             title="Orientierung und Verformung eines rotierenden Balkens aus einem Beschleunigungssensor",
             text="Ein rotierender Kragbalken trägt einen einzigen triaxialen MEMS-Beschleunigungssensor. Ziel ist, daraus Rotorwinkel und Biegeverformung zu rekonstruieren.",
             bullets=["Physikbasierte Simulation, die Gravitations-, Zentripetal-, Tangential- und elastische Anteile trennt.",
                      "Bootstrap-Partikelfilter, EKF, UKF und EnKF am selben Modell: Winkelfehler 0,20–0,27°, Biegefehler 0,8–1,0 mm.",
                      "Nachweis, dass der Partikelfilter bei 25 Hz Abtastung kollabiert (ESS < 1 %), EKF und UKF dagegen genau bleiben, und dass eine vertikale Rotorachse für jeden Filter unbeobachtbar ist.",
                      "Studie zur Sensorposition: optimal bei 0,7–0,8 L."],
             stack="ukf · partikelfilter · sensorfusion · strukturdynamik · python"),
        dict(diagram="assets/img/pp_window_3d.png", src='<a href="https://github.com/andreas-apostolatos/Software-Lab-2026-Virtual-Development-of-Multi-Modal-Locomotion-Robots" target="_blank" rel="noopener">Team-Repo (privat) →</a>', fig="ABB.05 · 3D-A*-Referenz durch zwei Wände, eingefärbt nach Sollgeschwindigkeit", meta=["TUM × MathWorks", "Software Lab", "mein Teil: Pfadplanung"], status="03/2026 – 12/2026",
             title="3D-Pfadplanung für eine alpine Rettungsdrohne (VTOL)",
             text="Das Team hat eine Compound-VTOL in Simscape Multibody aufgebaut. Mein Teil ist die Pfadplanung: von Start, Ziel und Hinderniskarte zu einer fliegbaren [X, Y, Z, V]-Referenz für den Flugregler.",
             bullets=["3D-A* mit 26 Richtungen auf einem Voxelgitter und kontinuierlicher Abstandsgarantie (d_safe = 1,5 m, exakter Quaderabstand).",
                      "String Pulling, Bogenverrundung mit eingehaltenem Abstand und krümmungsbegrenztes Geschwindigkeitsprofil, das vor Kurven bremst und am Ziel stoppt.",
                      "Planung in 8,5 ms (Median) auf 30 × 30 × 15 m und 1,16 s für einen 1,34-km-Korridor; RMS-Folgefehler im geschlossenen Regelkreis 0,30–0,42 m im Schwebeflug.",
                      "Live-Planer mit Kalman-Tracking bewegter Hindernisse und 1-Hz-Neuplanung: 20/20 Ziele in Zufallswelten, keine Kollisionen."],
             stack="matlab · simulink · simscape multibody · 3d-a* · kalman-tracking · lqi-integration"),
        dict(diagram="assets/img/pp_rgb_lwir_streams.png", src="Dual-Stream-Prototyp", fig="ABB.06 · parallele YOLOv8-Detektion auf RGB- und Thermalbild (LWIR)", meta=["TUM × MathWorks", "Software Lab", "mein Teil: Wahrnehmung"], status="03/2026 – 12/2026",
             title="Personen in Schnee, Nebel und Dunkelheit finden",
             text="Eine Farbkamera verliert über Schnee und nachts den Kontrast, Körperwärme nicht. Ich habe das Sensorkonzept entworfen und den Detektionsprototyp gebaut, der aus Kamerabildern eine Zielposition für den Planer macht.",
             bullets=["Sensorkonzept und Platzierung: LWIR-Thermal- und RGB-Kamera an der Rumpfunterseite, GNSS/IMU für die Lage, optional LiDAR.",
                      "Dual-Stream-YOLOv8-Detektion in MATLAB mit Boxen und Pixelzentren je Ziel (Thermal-Konfidenz 0,93 im Beispiel).",
                      "Geolokalisierung aus Pixelzentrum und Drohnenlage zu einer Kartenkoordinate, ausgelegt als Zieleingabe des Planers (Kopplung noch offen)."],
             stack="matlab · yolov8 · computer vision · lwir-thermal · sensorfusion"),
    ],
    ch_code=("KAP.02", "Open-Source-Code", "gegen Theorie verifiziert"),
    code=[
        ("vtol-sar-path-planning-perception", "VTOL-Pfadplanung & Wahrnehmung", "Mein Teil des TUM × MathWorks Software Labs: 3D-A*, abstandssichere Glättung, Geschwindigkeitsprofile, Live-Neuplanung und RGB- und Thermal-YOLOv8-Detektion.", "matlab · simulink · a* · yolov8"),
        ("rotating-beam-state-estimation", "Zustandsschätzung am rotierenden Balken", "Modales Balken- und Sensormodell, Partikelfilter, EKF, UKF und EnKF, 8 Szenarien × 10 Monte-Carlo-Läufe und eine Studie zur Sensorposition.", "python · partikelfilter · ukf · strukturdynamik"),
        ("fem2d-plane-stress", "2D-FEM-Solver", "Selbst entwickelter Q4-Solver für den ebenen Spannungszustand. Besteht den Patch-Test und konvergiert gegen die Timoshenko-Balkentheorie (0,4 % Abweichung).", "python · numpy · scipy · fem"),
        ("crashbox-uq-monte-carlo", "UQ einer Crashbox", "Monte-Carlo- und Latin-Hypercube-Sampling, FOSM, Versagenswahrscheinlichkeit und Sobol-Indizes an einem analytischen Crashbox-Modell.", "python · uq · sobol"),
        ("openradioss-crash-postprocessing", "Prüfung von Crashergebnissen", "Energiebilanz, Hourglass-Energie, Massenzuwachs und Crashkraft-Kennwerte für OpenRadioss- und PAM-CRASH-Ergebnisse.", "python · openradioss · explizite fem"),
    ],
    code_link="auf github ansehen →",
    ch_exp=("KAP.03", "Werdegang", "ein roter Faden: Simulation"),
    timeline=[
        ("10/2025 – heute", "Raubling", "Werkstudent – KI / Computer Vision", "Krones AG", "Computer-Vision-Pipelines zur Maschinenerkennung in CAD-Layouts; rund 80 % der Layout-Erstellung automatisiert.", True),
        ("10/2025 – heute", "München", "M.Sc. Computational Mechanics", "Technische Universität München", "FEM, Kontinuumsmechanik, Materialmodellierung, CFD, KI in der Computational Mechanics.", True),
        ("11/2024 – 04/2025", "Neckarsulm", "Bachelorarbeit – CAE-Crashsimulation", "AUDI AG", "Monte-Carlo-Unsicherheitsquantifizierung für Crashboxen mit PAM-CRASH. Note 1,5.", False),
        ("04/2024 – 10/2024", "Neckarsulm", "Praktikant – CAE-Struktursimulation", "AUDI AG", "Validierungsversuche und Parameterstudien an CMS-Strukturen; Karosseriestrukturen für A4/A5 (B10) und A7 (C9).", False),
        ("09/2021 – 04/2024", "Kleve", "Studentische Hilfskraft · Prüfungsausschuss", "Hochschule Rhein-Waal", "Studienberatung und Tutor im Welcome Center; gewähltes studentisches Mitglied des Prüfungsausschusses.", False),
        ("10/2020 – 04/2025", "Kleve", "B.Sc. Mechatronic Systems Engineering", "Hochschule Rhein-Waal", "Schwerpunkt Simulation in der Mechatronik. Gesamtnote 2,0; FEM 1,3, Mehrkörperdynamik 1,3, Modelling and Simulation 1,0.", False),
        ("2023", "Deutschland", "AUDI Hackathon – Siegerteam", "AUDI AG", "LLM-basiertes Werkzeug für interne Prozesse, entwickelt in Java.", False),
    ],
    ch_skills=("KAP.04", "Kenntnisse", "Methoden, Werkzeuge, Sprachen"),
    caps=[
        ("Simulation", ["FEM, CFD, Kontinuumsmechanik", "Crash- und Struktursimulation", "Materialmodellierung, Mehrkörperdynamik", "Unsicherheitsquantifizierung, Monte Carlo, Sobol"]),
        ("Werkzeuge & Code", ["PAM-CRASH, ANSA, Animator4, Ansys, OpenRadioss", "MATLAB / Simulink / Simscape", "Python, C/C++, Java, Bash", "CATIA, SolidWorks"]),
        ("Schätzung & KI", ["Unscented Kalman Filter, Partikelfilter", "Sensorfusion", "Computer Vision: OpenCV, YOLO, Detectron2", "Sprachen: Englisch C1, Deutsch B2, Urdu Muttersprache"]),
    ],
    ch_contact=("KAP.05", "Kontakt", "gerne im Austausch"),
    contact_h="Interesse an Simulation, CAE oder einem gemeinsamen Thema?",
    contact_p="Ich tausche mich gerne zu Computational Mechanics, Crash- und Struktursimulation oder Scientific Machine Learning aus. Wohnhaft in München.",
    term=[("e-mail", f'<a href="mailto:{MAIL}">{MAIL}</a>'), ("linkedin", f'<a href="{LI}" target="_blank" rel="noopener">ali-ayan-lakhani</a>'),
          ("github", f'<a href="{GH}" target="_blank" rel="noopener">aliayanlakhani</a>'), ("ort", "München")],
    mail_btn="E-Mail schreiben",
    foot="Von Hand gebaut: HTML, CSS und Canvas, ohne Framework.",
)


def panel(diagram, fig, right, foot_l, foot_r, small=False):
    body = (f'<img src="{diagram}" alt="{e(fig)}" loading="lazy">' if diagram.endswith(".png")
            else f'<canvas data-diagram="{diagram}" aria-label="{e(fig)}" role="img"></canvas>')
    return (f'<figure class="panel{" small" if small else ""}"><div class="panel-head"><b>{e(fig)}</b><span>{right}</span></div>'
            f'{body}'
            f'<div class="panel-foot"><span>{e(foot_l)}</span><span>{foot_r}</span></div></figure>')


def chapter_head(t):
    return f'<div class="chapter-head"><span class="ch">{e(t[0])}</span><h2>{e(t[1])}</h2><span class="label">{e(t[2])}</span></div>'


def page(L):
    nav = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in L["nav"])
    code, (olab, ohref) = L["lang"].upper(), L["other"]
    lang = (f'<span>EN</span><a href="{ohref}" hreflang="de">DE</a>' if code == "EN" else f'<a href="{ohref}" hreflang="en">EN</a><span>DE</span>')
    cv = L["cv"]
    hp = L["hero_panel"]
    metrics = "".join(f"<div><strong>{e(a)}</strong><span>{e(b)}</span></div>" for a, b in L["metrics"])
    work = ""
    order = {"beam_filter_comparison": (0, "beamreal"), "pp_window_3d": (1, "flight"), "pp_rgb_lwir": (2, "perceive")}
    def key(w):
        for k, (i, _) in order.items():
            if k in w["diagram"]: return i
        return 9
    items = []
    for w in sorted(L["work"], key=key):
        w = dict(w)
        for k, (_, live) in order.items():
            if k in w["diagram"] and live: w["diagram"] = live
        items.append(w)
    links = {"beamreal": '<a href="' + GH + 'rotating-beam-state-estimation" target="_blank" rel="noopener">code →</a>',
             "flight": '<a href="' + GH + 'vtol-sar-path-planning-perception" target="_blank" rel="noopener">code →</a>',
             "perceive": '<a href="' + GH + 'vtol-sar-path-planning-perception" target="_blank" rel="noopener">code →</a>'}
    for w in items:
        wide = w["diagram"] in links
        meta = "".join(f"<b>{e(m)}</b>" if i == 0 else f"<span>{e(m)}</span>" for i, m in enumerate(w["meta"]))
        bullets = "".join(f"<li>{e(b)}</li>" for b in w["bullets"])
        work += (f'<article class="work reveal{" wide" if wide else ""}"><div><div class="meta">{meta}<span class="status">● {e(w["status"])}</span></div>'
                 f'<h3>{e(w["title"])}</h3><p>{e(w["text"])}</p><ul>{bullets}</ul><p class="stack">{e(w["stack"])}</p></div>'
                 f'{panel(w["diagram"], {"beamreal": L["console"][1], "flight": L["console"][3]}.get(w["diagram"], w["fig"]), "result" if w["diagram"].endswith(".png") else ("● live · real data" if w["diagram"] != "perceive" else "● live") if wide else "live", w["meta"][0], links.get(w["diagram"], w.get("src", "canvas")), small=not wide)}</article>')
    code_cards = "".join(
        f'<article class="card reveal"><p class="tag">github · {e(r)}</p><h3>{e(t)}</h3><p>{e(d)}</p>'
        f'<a class="more" href="{GH}{r}" target="_blank" rel="noopener">{e(L["code_link"])}</a><p class="stack">{e(s)}</p></article>'
        for r, t, d, s in L["code"])
    tl = "".join(
        f'<div class="tl reveal{" now" if now else ""}"><div class="when">{e(a)}<span>{e(b)}</span></div>'
        f'<div><h3>{e(c)}</h3><p class="org">{e(d)}</p><p>{e(x)}</p></div></div>'
        for a, b, c, d, x, now in L["timeline"])
    caps = "".join(f'<div class="cap reveal"><h3>{e(h)}</h3><ul>{"".join(f"<li>{e(i)}</li>" for i in items)}</ul></div>' for h, items in L["caps"])
    ids = ["top", "work", "code", "experience", "skills", "contact"]
    rail = "".join(f'<a href="#{i}" data-i="{k}"><b>{k:02d}</b><span>{e(n)}</span></a>' for k, (i, n) in enumerate(zip(ids, L["rail"])))
    term = "<br>".join(f"<span>{e(k)}:</span> {v}" for k, v in L["term"])
    return f"""<!DOCTYPE html>
<html lang="{L['lang']}">
<head>
<meta charset="UTF-8">
<script>document.documentElement.classList.add('js');try{{const s=new URLSearchParams(location.search).get('theme')||localStorage.getItem('theme');if(s)document.documentElement.dataset.theme=s}}catch(e){{}}</script>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(L['title'])}</title>
<meta name="description" content="{e(L['desc'])}">
<meta name="author" content="Ali Ayan Lakhani">
<meta property="og:title" content="{e(L['title'])}">
<meta property="og:description" content="{e(L['desc'])}">
<link rel="alternate" hreflang="en" href="https://aliayanlakhani.github.io/">
<link rel="alternate" hreflang="de" href="https://aliayanlakhani.github.io/de.html">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
<meta name="theme-color" content="#0b0f14">
<link rel="stylesheet" href="assets/main.css">
</head>
<body>
<header class="nav"><div class="wrap nav-inner">
  <a href="#top" class="brand">ALI AYAN LAKHANI <i>/ COMPUTATIONAL MECHANICS</i></a>
  <nav>{nav}</nav>
  <div class="lang">{lang}</div>
  <button class="theme" id="themeBtn" aria-label="Switch between dark and light theme" title="Dark / light"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16z" fill="currentColor"/></svg></button>
  <button class="menu" aria-label="Menu" onclick="document.body.classList.toggle('open')">☰</button>
</div></header>

<nav class="rail" aria-label="Sections">{rail}</nav>
<main id="top" class="wrap">
<section class="hero" data-rail="0">
  <div class="hero-text">
    <p class="kicker">{e(L['kicker'])}</p>
    <p class="name">Ali Ayan Lakhani</p>
    <h1>{L['h1']}</h1>
    <p class="sub"><i>{e(L['sub'][0])}</i> <b>{e(L['sub'][1])}</b></p>
    <p class="lead">{e(L['lead'])}</p>
    <div class="actions">
      <a class="btn primary" href="#work">{e(L['see'])} ↓</a>
      <a class="btn" href="{cv[1]}" target="_blank" rel="noopener">{e(cv[0])}</a>
      <a class="btn" href="{cv[3]}" target="_blank" rel="noopener">{e(cv[2])}</a>
    </div>
    <p class="creds">{e(L['creds'])}</p>
    <p class="socials"><a href="{LI}" target="_blank" rel="noopener">LinkedIn ↗</a><a href="{GH}" target="_blank" rel="noopener">GitHub ↗</a><a href="mailto:{MAIL}">{MAIL}</a></p>
  </div>
  <div class="hero-wire"><canvas data-diagram="robot" data-noplayer data-words='{e(json.dumps(L["words"], ensure_ascii=False))}' aria-label="{e(L['wire_label'])}" role="img"></canvas></div>
</section>
<div class="metrics reveal">{metrics}</div>

<section id="work" class="chapter" data-rail="1">{chapter_head(L['ch_work'])}{work}</section>
<section id="code" class="chapter" data-rail="2">{chapter_head(L['ch_code'])}<div class="grid">{code_cards}</div></section>
<section id="experience" class="chapter" data-rail="3">{chapter_head(L['ch_exp'])}<div class="timeline">{tl}</div></section>
<section id="skills" class="chapter" data-rail="4">{chapter_head(L['ch_skills'])}<div class="caps">{caps}</div></section>
<section id="contact" class="chapter" data-rail="5">{chapter_head(L['ch_contact'])}
  <div class="contact reveal"><div><h3>{e(L['contact_h'])}</h3><p>{e(L['contact_p'])}</p>
  <div class="actions"><a class="btn primary" href="mailto:{MAIL}">{e(L['mail_btn'])}</a><a class="btn" href="{cv[1]}" download>{e(cv[0])}</a></div></div>
  <div class="term">{term}</div></div>
</section>
</main>
<footer class="wrap foot"><span>© 2026 Ali Ayan Lakhani · München</span><span>{e(L['foot'])}</span></footer>
<script src="assets/data/showcase.js"></script>
<script src="assets/data/vtol_mesh.js"></script>
<script src="assets/diagrams.js"></script>
<script>
document.querySelectorAll('.nav nav a').forEach(a=>a.addEventListener('click',()=>document.body.classList.remove('open')));
const io=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add('in');io.unobserve(x.target)}}}}),{{threshold:.12}});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
const rl=[...document.querySelectorAll('.rail a')];
const ro=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting){{rl.forEach(a=>a.classList.toggle('on',a.dataset.i===x.target.dataset.rail))}}}}),{{rootMargin:'-45% 0px -50% 0px'}});
document.querySelectorAll('[data-rail]').forEach(s=>ro.observe(s));
document.getElementById('themeBtn').onclick=()=>{{const d=document.documentElement,n=d.dataset.theme==='light'?'dark':'light';d.dataset.theme=n;try{{localStorage.setItem('theme',n)}}catch(e){{}}window.__retheme&&window.__retheme()}};
const tilt=null;
const onScroll=()=>{{if(!tilt)return;const r=tilt.getBoundingClientRect(),p=Math.max(0,Math.min(1,(innerHeight-r.top)/(innerHeight*0.9)));tilt.style.transform=`perspective(1400px) rotateX(${{(1-p)*14}}deg) scale(${{0.94+0.06*p}})`;}};
addEventListener('scroll',onScroll,{{passive:true}});onScroll();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    for L in (EN, DE):
        with open(L["file"], "w", encoding="utf-8", newline="\n") as fh:
            fh.write(page(L))
        print("wrote", L["file"])
