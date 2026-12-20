"""All site content in one place.

Edit text here, then run `python3 tools/build.py` to regenerate the HTML pages.
Wording is carried over from the Framer project (Dec 2026).
"""

SITE = {
    "name": "Sriraj Rajkumar",
    "title": "Sriraj Rajkumar — XR / Spatial Product Designer",
    "description": "Portfolio of Sriraj Rajkumar, a product designer specialising in XR — AR, VR, multimodal interaction and UX/UI — based in the United States.",
    "url": "https://srirajportfolio.com",
    "email": "sriraj1997@gmail.com",
    "resume": "https://drive.google.com/uc?export=download&id=1I-_ddWc3faunND-kMBUzSVeTYpj6YwRU",
    "copyright": "© 2026 Sriraj Rajkumar. USA.",
}

SOCIAL = [  # (label shown in footer, label in phone menu, url)
    ("X", "X", "https://www.x.com/sriraj167"),
    ("Be", "Behance", "https://www.behance.net/Sriraj07"),
    ("LINKEDIN", "LinkedIn", "https://www.linkedin.com/in/sriraj-rajkumar"),
    ("INSTA", "Instagram", "https://www.instagram.com/xr_explorer"),
]

HOME = {
    "first": "Sriraj",
    "last": "Rajkumar",
    "lines": ["AR, VR, Multimodal Interaction, UX and UI",
              "Based in United States. Open to opportunities any location in US."],
    "tags": ["Spatial Design", "XR Product Designer"],
    "intro": "I design experiences rooted in user research and validated through working prototypes. "
             "I integrate AI workflows to prototype faster and ship with confidence.",
}

# Home "Selected cases" grid (order and titles as on the Framer home page)
HOME_CARDS = [
    ("ar-guided-vascular-access", "AR GUIDED VASCULAR ACCESS", "2026", "card-vascular", None),
    ("ar-journalism-mati-greece-fire", "AR JOURNALISM APP", "2025", "card-journalism", "card-journalism-hover"),
    ("virtual-insomnia-patient", "VIRTUAL INSOMNIA PATIENT", "2025 – 2026", "card-insomnia", None),
    ("nextgen-badge-vr-police-training", "NEXTGEN BADGE", "2024 – 2025", "card-nextgen", None),
    ("nyc-subway-app", "NYC SUBWAY APP", "2021", "card-nyc", None),
    ("dell-supply-chain-management", "DELL SUPPLY CHAIN MANAGEMENT", "2021", "card-dell", None),
]

SERVICES = [
    ("AR Experiences", "On-body and in-world AR — from guided vascular access to AR journalism and subway wayfinding — designed to put the right information exactly where it’s needed."),
    ("VR Experiences", "Scenario-driven VR for therapy and police training — spatial interaction, realistic 3D environments and real-time decision-making."),
    ("Multimodal Interaction", "Designing for presence, movement and perception — spatial audio, motion and interaction working together, not just what someone sees on a screen."),
    ("UX/UI", "Gen-AI immersive interfaces with measurable outcomes — 65% higher task performance, measured across Gen-AI immersive interfaces."),
    ("XR Design Systems", "Scalable XR component systems and structured documentation — enabling 50% faster component development and saving 6 hrs/week in sprint planning."),
]

ABOUT = {
    "paragraphs": [
        "Product designer specialising in XR, based in the USA. I started in graphic design in India, then earned my master's in Extended Reality at Arizona State.",
        "I design immersive tools for moments that matter: clinicians training with virtual patients, officers practising de-escalation, patients guided through their own care.",
        "I've always been curious about people: how they react, what they intend, why they hesitate. I turn that into products that feel natural to use.",
    ],
    "open": "Currently open to product design roles in XR and beyond.",
}

JOBS = [
    ("2026 – Now", "CUS Solutions", "Senior Product Designer, UI/UX, XR-VR/AR"),
    ("2025 – 2026", "RVCO Labs", "Interaction Designer, UI/UX, VR"),
    ("2023 – 2025", "Meteor Studio, Mix Center, ASU", "Creative Lead Designer, UI/UX, XR-VR/AR"),
    ("2021 – 2022", "Yummychopps", "Senior Product Designer, UI/UX"),
    ("2019 – 2021", "Deloitte", "Product Designer, UI/UX"),
]

STATS = [  # (number, prefix, suffix, label)
    (7, "", "+", "Years Experience"),
    (12, "", "", "Projects Shipped"),
    (985, "$", "K+", "Funding secured"),
    (50, "", "+", "Users Tested"),
]

HOBBIES = [
    ("Coffee", "hobby-coffee", "I’ve been getting pretty deep into coffee lately, trying different recipes, obsessing over extraction, and learning more about beans than I probably need to."),
    ("Piano", "hobby-piano", "Piano’s been a constant since I was a kid, eventually turning into composing and producing music for short films and music videos on the side."),
    ("Tennis", "hobby-tennis", "I’ve always been into sports too, especially basketball, but tennis has become a bit of a muse lately."),
    ("Motorcycle", "hobby-motorcycle", "Outside of that, I ride a Bonneville and have a thing for modern classics, the bikes, the design, and the whole aesthetic around them."),
]

EDUCATION = [
    ("2023–2025", "M.S. Extended Reality Technology", "Arizona State University · Tempe, USA"),
    ("2015–2019", "B.Des. Communication Design", "Symbiosis University · Pune, India"),
]

PROJECT_TYPES = ["Full-time role", "Contract / freelance", "XR / VR project", "AR project", "Product / UX design", "Other"]

PROJECTS_INTRO = "I’ve helped businesses across industries achieve their goals. Here are some of our recent projects."

# Projects CMS (order = Projects page order). Images: hero, wide, pair-left, pair-right (None = skip).
PROJECTS = [
    {
        "slug": "virtual-insomnia-patient",
        "title": "Virtual Insomnia Patient",
        "slogan": "VR Therapy Experience",
        "overview": "Designed a VR Therapy Experience and Clinical Feedback Loop framework, turning high-stakes therapy sessions into measurable growth. A glimpse of what’s shaping how new therapists train — more in development.",
        "year": "2025 – 2026", "client": "", "turnaround": "", "industry": "Therapy training",
        "scope": "VR UX, Gen-AI UX, XR Design System, Unreal Engine 5",
        "images": ["insomnia-1", "card-insomnia", "insomnia-3", "insomnia-4"],
        "body": """<h3>Impact</h3><ul><li><strong>65% higher task performance</strong> — measured across Gen-AI immersive interfaces</li><li><strong>50% faster component development</strong> — enabled by a scalable XR design system</li><li><strong>6 hrs/week saved in sprint planning</strong> — validated through structured documentation</li></ul><h3>The Experience</h3><p>Virtual Patient in VR Therapy Experience.</p><h3>Building It</h3><ul><li>Designed this therapy room in Unreal Engine 5.</li><li>Record, edit and mix audio of both virtual patients.</li><li>Editing animation of the virtual patient in UE5.</li></ul>""",
    },
    {
        "slug": "ar-guided-vascular-access",
        "title": "AR Guided Vascular Access",
        "slogan": "On-body AR guidance for safer self-cannulation",
        "overview": "Designed to turn a patient’s own vascular imaging into real-time, on-body guidance for safer self-cannulation. Sole designer on a $500K+ R&amp;D initiative; more of this work is still taking shape behind the scenes.",
        "year": "2026", "client": "", "turnaround": "", "industry": "Healthcare / Medical AR",
        "scope": "AR UX, Spatial Interaction, Usability Testing",
        # Framer lists the same image in all four slots; it is shown once here.
        "images": ["card-vascular", None, None, None],
        "body": """<h3>Impact</h3><ul><li><strong>$500K+ funding secured</strong> — for AR-guided vascular access</li><li><strong>65% higher task accuracy</strong> — validated through clinician testing</li><li><strong>7 clinicians tested</strong> — across 2 rounds of usability testing</li></ul><h3>How It Works</h3><ul><li><strong>Vein identified.</strong> The headset locates the cephalic vein and confirms it’s ready to guide the injection.</li><li><strong>Vein mapping.</strong> A live AR overlay maps the vein beneath the skin directly from the phone’s camera feed.</li><li><strong>Guided injection.</strong> The app overlays real-time guidance, walking the injection to the mapped vein.</li></ul>""",
    },
    {
        "slug": "ar-journalism-mati-greece-fire",
        "title": "AR Journalism App",
        "slogan": "Mati Greece Fire",
        "overview": "An experimental AR journalism app bringing news into the real world. It overlays contextual data, multimedia, and interactive stories onto real-world scenes for a more immersive, spatial experience.",
        "year": "2025", "client": "", "turnaround": "", "industry": "Journalism / Media",
        "scope": "Mobile AR, Spatial UX, Interactive Storytelling, Unreal Engine 5",
        "images": ["journalism-1", "journalism-2", "journalism-3", "journalism-4"],
        "body": """<h3>Impact</h3><ul><li><strong>$485K secured in funding</strong> — backed by stakeholder and investor approval</li><li><strong>Cause-driven</strong> — built to fight news avoidance, focused on younger audiences</li><li><strong>Spatial UX</strong> — interactive storytelling, tested through mobile AR prototypes</li></ul><h3>Home Screen Blends Live AR</h3><p>An aerial 3D map of Mati, Greece with survivor experience story cards up top, and articles in a simple 4-tab nav.</p><h3>AR Storytelling</h3><p>Point your phone at any flat surface and Mati, Greece rises up in 3D beneath you. Tap into someone’s story and it’s like they’re standing right there, telling you what happened, in their own space.</p><h3>Built in Unreal Engine 5</h3><p>The Mati Greece Fire scene was designed in Unreal Engine 5.</p><h3>Timeline Interaction</h3><p>Slide through a timeline of the entire event of the Mati fire.</p>""",
    },
    {
        "slug": "nyc-subway-app",
        "title": "New York City Subway App",
        "slogan": "AR-powered spatial wayfinding",
        "overview": "Started in 2021 as an exploration of contactless payments and mobile navigation, this project evolved into an AR-powered spatial wayfinding concept in 2026, reimagining how commuters find subway entrances, navigate complex stations, and reach the right platform with confidence.",
        "year": "2021", "client": "", "turnaround": "", "industry": "Transit / Mobility",
        "scope": "AR wayfinding, Mobile navigation, Contactless payments",
        "images": ["nyc-1", "nyc-2", "nyc-3", "nyc-4"],
        "body": """<h3>Focus</h3><ul><li><strong>AR spatial wayfinding</strong> — contextual, real-world navigation guidance.</li><li><strong>A → B effortless commuting</strong> — helps to navigate unfamiliar subway stations.</li><li><strong>Human-centered design</strong> — simplifying navigation clarity and confidence.</li></ul>""",
    },
    {
        "slug": "nextgen-badge-vr-police-training",
        "title": "NextGen Badge",
        "slogan": "VR Police Training Simulation",
        "overview": "A scenario-driven VR training experience built around spatial interaction, realistic 3D environments, and real-time decision-making for high-pressure police training scenarios.",
        "year": "2024 – 2025", "client": "", "turnaround": "", "industry": "Public Safety / Training",
        "scope": "VR UX, Spatial Interaction, 3D Environments, Branching Dialogue",
        "images": ["card-nextgen", "nextgen-2", "nextgen-3", "nextgen-4"],
        "body": """<h3>Impact</h3><ul><li><strong>45 police officers trained in VR</strong> — Minneapolis Police Department</li><li><strong>40% higher engagement &amp; knowledge retention</strong> — measured through post-training assessments</li><li><strong>65% improvement in situational readiness</strong> — based on scenario-based performance scores</li></ul><h3>Traffic Stop Scenario</h3><p>An officer questions a driver and runs through their driver’s license.</p><h3>First Contact</h3><p>Approaching the vehicle at the start of the stop.</p><h3>Branching Dialogue</h3><p>Branching dialogue lets trainees choose how to respond in the moment.</p>""",
    },
    {
        "slug": "dell-supply-chain-management",
        "title": "DELL SCM",
        "slogan": "Management Tools for Global High Efficiency",
        # NOTE: overview and case study below are still the Framer template's placeholder text.
        "overview": "Dell Supply Chain Management us with a clear mission: create a bold yet premium brand identity for their growing line of AirPods accessories—ranging from protective cases to charging docks and customizable add-ons. The product was technically solid, but the brand lacked clarity and visual impact.",
        "year": "2019-2021", "client": "Dell Technologies - Deloitte", "turnaround": "2 Weeks / 2 Years", "industry": "Information Technology",
        "scope": "Brand Identity, Product Launch Website, UI/UX Design, Digital Strategy",
        "images": ["dell-1", "dell-2", "dell-3", "dell-4"],
        "body": """<h3>The Challenge</h3><p>The luxury skincare space is saturated with minimalist white packaging and gold type. The brief was to create something that felt premium without being predictable — a brand world that could hold its own next to Aesop and Le Labo without looking like either. The founders wanted restraint, but with a distinct point of view.</p><h3>The Approach</h3><p>The identity was built around the cedar tree as a symbol of patience, depth, and permanence. The primary mark is a geometric reduction of a cedar branch — precise enough to read as a modern logo, organic enough to feel rooted in nature. The color system draws from the tree itself: deep resinous greens, warm bark browns, and a single pale cream as the base. Typography pairs a refined serif for the wordmark with a narrow grotesque for all functional text — the contrast creates visual tension that feels considered rather than accidental.</p><h3>Deliverables:</h3><p>Re-Vamp Website · Management Tools · Color &amp; typography system · Brand Style Guidelines · Stationery suite</p><h3>Result:</h3><p>Launched in three Parisian concept stores in Spring 2024. Featured in Étapes Magazine's annual packaging review.</p>""",
    },
]
