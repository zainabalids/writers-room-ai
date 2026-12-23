
import base64
from pathlib import Path

import streamlit as st
from src.agent import ask_agent


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Writer's Room | Jane Austen",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

PROJECT_DIR = Path(__file__).resolve().parent
GIF_PATH = PROJECT_DIR / "assets" / "jane_austen_runner.gif"


# =====================================================
# 2. BACKGROUND, TYPOGRAPHY AND PAGE STYLING
# =====================================================

st.html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=DM+Sans:wght@400;500;600&display=swap');

:root {
    --cream: #f0e5d2;
    --muted: #b9a58b;
    --gold: #d0ad73;
    --line: rgba(218,183,126,.25);
}

/* Layered walnut / espresso ombre background */

html, body, .stApp,
[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(
            ellipse at 50% -10%,
            rgba(157,101,55,.38),
            transparent 48%
        ),
        radial-gradient(
            ellipse at 100% 45%,
            rgba(91,52,30,.34),
            transparent 42%
        ),
        radial-gradient(
            ellipse at 0% 85%,
            rgba(120,73,39,.24),
            transparent 45%
        ),
        linear-gradient(
            135deg,
            #160f0b 0%,
            #382217 26%,
            #21150f 55%,
            #49301f 78%,
            #170f0b 100%
        ) !important;

    color: var(--cream);
    font-family: 'DM Sans', sans-serif;
}

/* Soft 3D lighting and vignette */

[data-testid="stAppViewContainer"] {
    position: relative;
    isolation: isolate;
}

[data-testid="stAppViewContainer"]::before {
    content: "";
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;

    background:
        linear-gradient(
            115deg,
            rgba(255,224,177,.055),
            transparent 25%,
            transparent 72%,
            rgba(0,0,0,.22)
        ),
        radial-gradient(
            ellipse at center,
            transparent 35%,
            rgba(0,0,0,.36) 100%
        );
}

.block-container {
    max-width: 1160px;
    padding-top: 2.4rem;
    padding-bottom: 5rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

h1, h2, h3, h4 {
    color: var(--cream) !important;
    font-family: 'Cormorant Garamond', serif !important;
}


/* =====================================================
   HERO SECTION
   ===================================================== */

.hero {
    text-align: center;
    padding: 74px 24px 56px;
    margin: 10px 0 58px;

    border-top: 1px solid var(--line);
    border-bottom: 1px solid var(--line);

    background:
        radial-gradient(
            ellipse at 50% 0%,
            rgba(210,164,101,.12),
            transparent 70%
        ),
        linear-gradient(
            180deg,
            rgba(20,13,9,.16),
            rgba(20,13,9,.34)
        );

    box-shadow:
        0 18px 55px rgba(0,0,0,.12),
        inset 0 1px rgba(255,255,255,.035);
}

.hero-kicker {
    color: var(--gold);
    letter-spacing: 5px;
    font-size: 10px;
    margin-bottom: 16px;
}

.hero h1 {
    font-size: clamp(60px, 8vw, 94px);
    line-height: .98;
    font-weight: 500;
    letter-spacing: 1.5px;
    margin: 0;

    text-shadow: 0 5px 25px rgba(0,0,0,.35);
}

.hero-subtitle {
    color: #d0bda2;
    font: italic 24px 'Cormorant Garamond', serif;
    margin-top: 17px;
}

.hero-quote {
    color: var(--gold);
    font-size: 9px;
    letter-spacing: 4px;
    margin-top: 29px;
}


/* =====================================================
   SECTION HEADINGS
   ===================================================== */

.section-heading {
    color: var(--cream);
    font: 500 39px 'Cormorant Garamond', serif;
    margin-bottom: 3px;
}

.section-subtitle {
    color: var(--muted);
    font-size: 12px;
    margin-bottom: 23px;
}

.ornament {
    color: var(--gold);
    letter-spacing: 7px;
    font-size: 12px;
    margin-bottom: 16px;
}


/* =====================================================
   NOVEL CARDS
   ===================================================== */

.novel-card {
    min-height: 156px;
    padding: 25px 23px;
    margin-bottom: 16px;

    background:
        linear-gradient(
            145deg,
            rgba(93,59,37,.46),
            rgba(27,18,13,.86)
        ),
        rgba(31,21,15,.9);

    border: 1px solid rgba(211,174,116,.25);

    box-shadow:
        0 13px 28px rgba(0,0,0,.20),
        inset 0 1px rgba(255,255,255,.045),
        inset 0 -12px 28px rgba(0,0,0,.13);

    transition: transform .25s ease,
                border-color .25s ease,
                box-shadow .25s ease;
}

.novel-card:hover {
    transform: translateY(-4px);
    border-color: rgba(225,190,132,.62);

    box-shadow:
        0 18px 34px rgba(0,0,0,.28),
        inset 0 1px rgba(255,255,255,.06);
}

.novel-number {
    color: var(--gold);
    font-size: 9px;
    letter-spacing: 3px;
    margin-bottom: 15px;
}

.novel-title {
    color: var(--cream);
    font: 500 25px/1.1 'Cormorant Garamond', serif;
}

.novel-description {
    color: #b6a38c;
    font-size: 10px;
    margin-top: 11px;
}


/* =====================================================
   RESEARCH FORM
   ===================================================== */

.stTextInput label,
.stSelectbox label {
    color: var(--cream) !important;
    font-size: 12px !important;
}

.stTextInput input,
.stSelectbox [data-baseweb="select"] > div {
    color: var(--cream) !important;
    background: rgba(24,16,11,.88) !important;
    border-color: rgba(211,174,116,.32) !important;
    border-radius: 3px !important;
}

.stTextInput input::placeholder {
    color: #8f7c66 !important;
}

.stButton button,
.stFormSubmitButton button {
    color: #21150e !important;

    background:
        linear-gradient(
            135deg,
            #e0c18b,
            #b98d52
        ) !important;

    border: 1px solid rgba(255,231,190,.35) !important;
    border-radius: 2px !important;

    font-weight: 600 !important;
    letter-spacing: .4px;

    box-shadow: 0 7px 20px rgba(0,0,0,.2);
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background:
        linear-gradient(
            135deg,
            #edd3a3,
            #c69b60
        ) !important;
}

[data-testid="stForm"] {
    background:
        linear-gradient(
            145deg,
            rgba(67,43,27,.55),
            rgba(24,16,11,.83)
        );

    border: 1px solid var(--line);
    border-radius: 3px;
    padding: 27px 28px 18px;

    box-shadow:
        0 18px 40px rgba(0,0,0,.16),
        inset 0 1px rgba(255,255,255,.04);
}


/* =====================================================
   RESULTS
   ===================================================== */

[data-testid="stExpander"] {
    background: rgba(30,20,14,.7);
    border: 1px solid var(--line);
}

.stMarkdown,
[data-testid="stMarkdownContainer"] {
    color: var(--cream);
}

.footer-note {
    text-align: center;
    color: #a18b70;
    font-size: 9px;
    letter-spacing: 3px;
    margin-top: 70px;
    padding: 25px 0 10px;
    border-top: 1px solid var(--line);
}


/* =====================================================
   DRAGGABLE JANE AUSTEN
   ===================================================== */

#jane-mascot {
    position: fixed;
    left: 18px;
    top: 125px;

    width: 190px;

    z-index: 2147483000;

    cursor: grab;
    user-select: none;
    -webkit-user-select: none;
    touch-action: none;

    filter: drop-shadow(
        0 12px 15px rgba(0,0,0,.38)
    );
}

#jane-mascot.dragging {
    cursor: grabbing;
}

#jane-mascot img {
    display: block;
    width: 100%;
    height: auto;

    pointer-events: none;
    user-select: none;
}


/* Sparkles */

.jane-sparkle {
    position: absolute;
    z-index: 2;

    color: #e7c88e;

    text-shadow:
        0 0 8px rgba(239,204,139,.8),
        0 0 17px rgba(213,165,91,.45);

    pointer-events: none;

    animation: jane-twinkle 1.8s ease-in-out infinite;
}

.jane-sparkle:nth-child(1) {
    top: 2%;
    left: 5%;
    font-size: 24px;
}

.jane-sparkle:nth-child(2) {
    top: 20%;
    right: -2%;
    font-size: 18px;
    animation-delay: .45s;
}

.jane-sparkle:nth-child(3) {
    bottom: 18%;
    left: -4%;
    font-size: 21px;
    animation-delay: .9s;
}

.jane-sparkle:nth-child(4) {
    bottom: 3%;
    right: 8%;
    font-size: 17px;
    animation-delay: .25s;
}

.jane-sparkle:nth-child(5) {
    top: 52%;
    left: -7%;
    font-size: 15px;
    animation-delay: 1.15s;
}

@keyframes jane-twinkle {
    0%, 100% {
        opacity: .25;
        transform: scale(.65) rotate(0deg);
    }

    50% {
        opacity: 1;
        transform: scale(1.25) rotate(22deg);
    }
}

.jane-hint {
    color: #ead7b5;
    font: 9px 'DM Sans', sans-serif;
    letter-spacing: 2px;
    text-align: center;
    margin-top: -2px;
    opacity: .85;
    pointer-events: none;
}


/* Mobile adjustments */

@media (max-width: 800px) {
    #jane-mascot {
        width: 112px;
        left: 8px;
        top: 90px;
    }

    .hero {
        padding: 55px 14px 42px;
    }

    .hero-subtitle {
        font-size: 20px;
    }

    [data-testid="stForm"] {
        padding: 18px 16px 12px;
    }
}
</style>
""")


# =====================================================
# 3. JANE AUSTEN GIF AND DRAG FUNCTIONALITY
# =====================================================

if GIF_PATH.is_file() and GIF_PATH.stat().st_size > 0:

    gif_b64 = base64.b64encode(
        GIF_PATH.read_bytes()
    ).decode("ascii")

    st.html(
        f"""
        <div id="jane-mascot">

            <span class="jane-sparkle">✦</span>
            <span class="jane-sparkle">✧</span>
            <span class="jane-sparkle">✦</span>
            <span class="jane-sparkle">✧</span>
            <span class="jane-sparkle">✦</span>

            <img
                src="data:image/gif;base64,{gif_b64}"
                alt="Animated Jane Austen"
                draggable="false"
            >

            <div class="jane-hint">
                ✧ DRAG ME ✧
            </div>

        </div>

        <script>
        (() => {{

            const jane = document.getElementById("jane-mascot");

            if (!jane || jane.dataset.dragReady === "yes") {{
                return;
            }}

            jane.dataset.dragReady = "yes";

            let dragging = false;
            let offsetX = 0;
            let offsetY = 0;

            jane.addEventListener("pointerdown", (event) => {{

                dragging = true;

                const rect = jane.getBoundingClientRect();

                offsetX = event.clientX - rect.left;
                offsetY = event.clientY - rect.top;

                jane.classList.add("dragging");

                jane.style.right = "auto";
                jane.style.bottom = "auto";

                try {{
                    jane.setPointerCapture(event.pointerId);
                }} catch (error) {{}}

                event.preventDefault();

            }});


            jane.addEventListener("pointermove", (event) => {{

                if (!dragging) return;

                const maxX = Math.max(
                    0,
                    window.innerWidth - jane.offsetWidth
                );

                const maxY = Math.max(
                    0,
                    window.innerHeight - jane.offsetHeight
                );

                const x = Math.max(
                    0,
                    Math.min(maxX, event.clientX - offsetX)
                );

                const y = Math.max(
                    0,
                    Math.min(maxY, event.clientY - offsetY)
                );

                jane.style.left = x + "px";
                jane.style.top = y + "px";

            }});


            const stopDragging = () => {{

                dragging = false;
                jane.classList.remove("dragging");

            }};

            jane.addEventListener("pointerup", stopDragging);
            jane.addEventListener("pointercancel", stopDragging);

            window.addEventListener("blur", stopDragging);


            window.addEventListener("resize", () => {{

                const rect = jane.getBoundingClientRect();

                jane.style.left = Math.max(
                    0,
                    Math.min(
                        rect.left,
                        window.innerWidth - jane.offsetWidth
                    )
                ) + "px";

                jane.style.top = Math.max(
                    0,
                    Math.min(
                        rect.top,
                        window.innerHeight - jane.offsetHeight
                    )
                ) + "px";

            }});

        }})();
        </script>
        """,
        unsafe_allow_javascript=True,
    )

else:

    st.warning(
        "Jane's GIF was not found. Check that "
        "assets/jane_austen_runner.gif exists."
    )


# =====================================================
# 4. HERO SECTION
# =====================================================

st.html("""
<div class="hero">

    <div class="hero-kicker">
        THE LITERARY RESEARCH COMPANION
    </div>

    <h1>Writer's Room</h1>

    <div class="hero-subtitle">
        An exploration of the world of Jane Austen
    </div>

    <div class="hero-quote">
        SIX NOVELS · ENDLESS STORIES · ONE RESEARCH COMPANION
    </div>

</div>
""")


# =====================================================
# 5. JANE AUSTEN'S SIX NOVELS
# =====================================================

st.html("""
<div class="ornament">
    ✧ &nbsp; THE COLLECTION &nbsp; ✧
</div>

<div class="section-heading">
    A world in six volumes
</div>

<div class="section-subtitle">
    Explore the characters, relationships and social worlds of Jane Austen.
</div>
""")

novels = [
    (
        "01",
        "Pride and Prejudice",
        "Love, class and first impressions."
    ),
    (
        "02",
        "Sense and Sensibility",
        "Reason, emotion and the heart."
    ),
    (
        "03",
        "Emma",
        "Matchmaking, misunderstandings and self-discovery."
    ),
    (
        "04",
        "Mansfield Park",
        "Morality, family and social expectations."
    ),
    (
        "05",
        "Northanger Abbey",
        "Gothic imagination and growing up."
    ),
    (
        "06",
        "Persuasion",
        "Regret, second chances and enduring love."
    ),
]

columns = st.columns(3)

for index, (number, title, description) in enumerate(novels):

    with columns[index % 3]:

        st.html(f"""
        <div class="novel-card">

            <div class="novel-number">
                {number} &nbsp; / &nbsp; THE NOVEL
            </div>

            <div class="novel-title">
                {title}
            </div>

            <div class="novel-description">
                {description}
            </div>

        </div>
        """)


# =====================================================
# 6. RESEARCH ENGINE
# =====================================================

st.html("""
<div style="margin-top: 48px;">

    <div class="ornament">
        ✧ &nbsp; THE RESEARCH DESK &nbsp; ✧
    </div>

    <div class="section-heading">
        Ask the literature
    </div>

    <div class="section-subtitle">
        Search the six novels and investigate themes, characters and relationships.
    </div>

</div>
""")

novel_options = [
    "All six novels",
    "Pride and Prejudice",
    "Sense and Sensibility",
    "Emma",
    "Mansfield Park",
    "Northanger Abbey",
    "Persuasion",
]

with st.form("research_form", clear_on_submit=False):

    selected_novel = st.selectbox(
        "Select a novel",
        novel_options
    )

    question = st.text_input(
        "Your research question",
        placeholder=(
            "For example: How does Austen portray marriage and social class?"
        )
    )

    submitted = st.form_submit_button(
        "Explore the literature  →",
        use_container_width=True
    )


# =====================================================
# 7. CONNECT TO THE LANGGRAPH RESEARCH AGENT
# =====================================================

if submitted:

    if not question.strip():

        st.warning("Please enter a research question.")

    else:

        novel_filter = (
            None
            if selected_novel == "All six novels"
            else selected_novel
        )

        with st.spinner("Searching the literary archives..."):

            try:

                result = ask_agent(
                    question=question.strip(),
                    novel=novel_filter
                )

                st.session_state["latest_answer"] = result.get(
                    "answer", ""
                )

                st.session_state["latest_sources"] = result.get(
                    "sources", []
                )

                st.session_state["latest_question"] = question.strip()

            except Exception:

                st.error(
                    "The research agent could not complete the search. "
                    "Check that Ollama is running and reachable from WSL."
                )

                st.exception(Exception)


# =====================================================
# 8. DISPLAY RESEARCH RESULTS
# =====================================================

if "latest_answer" in st.session_state:

    st.html("""
    <div style="margin-top: 42px;">

        <div class="ornament">
            ✧ &nbsp; YOUR FINDINGS &nbsp; ✧
        </div>

        <div class="section-heading">
            Research findings
        </div>

    </div>
    """)

    st.markdown("**Research question**")

    st.write(
        st.session_state["latest_question"]
    )

    st.markdown(
        st.session_state["latest_answer"]
    )

    sources = st.session_state.get(
        "latest_sources", []
    )

    if sources:

        with st.expander("Read the supporting passages"):

            for index, source in enumerate(sources, start=1):

                st.markdown(
                    f"**{index}. {source.get('novel', 'Unknown')} "
                    f"— Page {source.get('page', 'Unknown')}**"
                )

                st.write(
                    source.get("passage", "")
                )

                if index < len(sources):
                    st.divider()


# =====================================================
# 9. FOOTER
# =====================================================

st.html("""
<div class="footer-note">

    A LITTLE WORLD OF LITERATURE
    &nbsp; ✧ &nbsp;
    INSPIRED BY JANE AUSTEN

</div>
""")
