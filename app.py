import streamlit as st
import random
import html

st.set_page_config(page_title="The Curious Case Files", page_icon="🕵️", layout="wide")

# ---------- Characters and case engine ----------
CHARACTERS = [
    ("🦊", "Fiona Fox", "Sharp-eyed investigator", "Observation"),
    ("🦉", "Oliver Owl", "The night-shift genius", "Patience"),
    ("🐼", "Penny Panda", "Calm and methodical", "Logic"),
    ("🐺", "Winston Wolf", "A brilliant tracker", "Tracking"),
    ("🐱", "Cleo Cat", "Notices the tiniest details", "Observation"),
    ("🐸", "Felix Frog", "A master of patterns", "Pattern spotting"),
    ("🦝", "Rory Raccoon", "Finds what others overlook", "Forensics"),
    ("🐰", "Ruby Rabbit", "Quick-thinking and curious", "Speed"),
    ("🦅", "Eddie Eagle", "Sees the bigger picture", "Perspective"),
    ("🐬", "Daisy Dolphin", "Reads people brilliantly", "Empathy"),
    ("🐻", "Benny Bear", "Steady under pressure", "Deduction"),
    ("🦜", "Polly Parrot", "Remembers every conversation", "Memory"),
    ("🦔", "Hugo Hedgehog", "Careful with evidence", "Forensics"),
    ("🐧", "Pip Penguin", "Cool-headed problem solver", "Logic"),
    ("🦋", "Bella Butterfly", "Connects surprising clues", "Connections"),
    ("🐢", "Theo Turtle", "Never rushes a conclusion", "Patience"),
    ("🐴", "Hazel Horse", "Follows trails with ease", "Tracking"),
    ("🐿️", "Sammy Squirrel", "Collects useful details", "Preparation"),
    ("🦢", "Sophie Swan", "Elegant and analytical", "Analysis"),
    ("🐙", "Oscar Octopus", "Thinks in eight directions", "Multitasking"),
]

PLACES = [
    "Moonlight Museum", "Willow Creek Library", "Pinecone Theatre",
    "Crystal Aquarium", "Maplewood Bakery", "Starlight Observatory",
    "Fernhill Greenhouse", "Golden Acorn Hotel", "Pebble Beach Café",
    "Clocktower Station", "Misty Meadow Farm", "Rainbow Art Gallery",
    "Whispering Woods Camp", "Bluebell School", "Silverlake Marina",
    "Old Oak Manor", "Sunbeam Market", "Cloud Nine Airship",
    "Winterberry Lodge", "The Lantern Festival"
]
OBJECTS = [
    "silver compass", "ruby necklace", "ancient map", "golden trophy",
    "mystery manuscript", "crystal key", "painted music box",
    "rare blue diamond", "festival crown", "brass telescope",
    "signed first edition", "emerald brooch", "pocket watch",
    "star-shaped medal", "tiny golden bell", "royal invitation",
    "moonstone pendant", "antique camera", "secret recipe book",
    "sapphire fountain pen"
]
MOTIVES = [
    "wanted to hide an embarrassing mistake",
    "was trying to protect a family secret",
    "wanted to win a long-running rivalry",
    "feared the object would reveal a past lie",
    "was desperate to repay a debt",
    "wanted credit for someone else's work",
    "believed the object rightfully belonged to them",
    "was trying to stop an unfair sale",
    "wanted to impress an important visitor",
    "was angry about being left out"
]
SPECIES = ["fox", "owl", "rabbit", "badger", "deer", "otter", "squirrel", "raccoon", "hedgehog", "beaver"]

@st.cache_data
def build_cases():
    cases = []
    for i in range(200):
        rng = random.Random(9300 + i)
        place = PLACES[i % len(PLACES)]
        item = OBJECTS[(i * 7) % len(OBJECTS)]
        victim = f"{rng.choice(['Mayor', 'Professor', 'Captain', 'Curator', 'Chef', 'Ranger'])} {rng.choice(['Maple', 'Bramble', 'River', 'Thistle', 'Clover', 'Pebble'])}"
        names = rng.sample(
            ["Milo", "Tilly", "Arthur", "Mabel", "Poppy", "Jasper", "Hazel", "Theo",
             "Dottie", "Felix", "Maisie", "Basil", "Nora", "Cedar", "Wren", "Pip"],
            4
        )
        suspects = [{"name": n, "species": rng.choice(SPECIES)} for n in names]
        culprit_idx = rng.randrange(4)
        culprit = suspects[culprit_idx]
        motive = MOTIVES[i % len(MOTIVES)]
        alibi_places = ["the garden", "the kitchen", "the station", "the reading room"]
        rng.shuffle(alibi_places)
        for j, s in enumerate(suspects):
            s["alibi"] = alibi_places[j]
        # Each case has three evidence clues, one uniquely linking the culprit.
        clues = [
            f"A muddy {culprit['species']}-shaped pawprint was found beside the display case.",
            f"A witness heard someone mention: “{culprit['name']} said they would return before closing.”",
            f"A small thread matching {culprit['name']}'s distinctive {culprit['species']} scarf was caught on the window latch."
        ]
        # Add red-herring / context clues that do not uniquely identify the culprit.
        clues += [
            f"The lights flickered shortly before the {item} disappeared.",
            f"The back door was found unlocked, but there were no signs of forced entry."
        ]
        rng.shuffle(clues)
        cases.append({
            "id": i + 1, "title": f"The Case of the Missing {item.title()}",
            "place": place, "item": item, "victim": victim,
            "suspects": suspects, "culprit": culprit, "motive": motive,
            "clues": clues,
            "brief": f"The {item} vanished from {place}. The person who reported it missing was {victim}. Four visitors were nearby."
        })
    return cases

CASES = build_cases()

# ---------- Styling ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700;800&display=swap');
:root { --ink:#e9f1e9; --muted:#a9b9ad; --gold:#e7c77b; --green:#9fc6a8; }
.stApp {
  background:
    radial-gradient(circle at 12% 8%, rgba(75,120,91,.26), transparent 28%),
    radial-gradient(circle at 90% 18%, rgba(177,137,69,.13), transparent 25%),
    linear-gradient(135deg,#101b18 0%,#172720 52%,#101a17 100%);
  color:var(--ink); font-family:'DM Sans',sans-serif;
}
h1,h2,h3 { font-family:'Playfair Display',serif !important; color:#f2e8ce !important; }
p, label, .stMarkdown { color:var(--ink); }
.hero {
  padding:2rem 2.2rem; border:1px solid rgba(231,199,123,.35);
  border-radius:24px; background:linear-gradient(120deg,rgba(34,58,46,.92),rgba(25,39,33,.86));
  box-shadow:0 18px 55px rgba(0,0,0,.22); animation:fadeUp .8s ease both;
}
.kicker { color:var(--gold); letter-spacing:.22em; text-transform:uppercase; font-size:.72rem; font-weight:700; }
.hero h1 { font-size:clamp(2.2rem,5vw,4rem); margin:.25rem 0; }
.hero p { color:#c4d2c7; max-width:720px; }
.panel {
  background:rgba(31,49,40,.78); border:1px solid rgba(159,198,168,.22);
  border-radius:18px; padding:1.15rem 1.3rem; margin:.45rem 0;
  box-shadow:0 10px 30px rgba(0,0,0,.12); animation:fadeUp .55s ease both;
}
.clue {
  border-left:3px solid var(--gold); background:rgba(231,199,123,.08);
  padding:.85rem 1rem; border-radius:0 12px 12px 0; margin:.65rem 0;
  animation:slideIn .45s ease both;
}
.character {
  border:1px solid rgba(231,199,123,.25); border-radius:16px; padding:1rem;
  background:rgba(255,255,255,.035); text-align:center; min-height:130px;
}
.character .emoji { font-size:2.3rem; }
.muted { color:var(--muted); font-size:.92rem; }
.stButton>button {
  border-radius:12px; border:1px solid rgba(231,199,123,.5);
  background:linear-gradient(120deg,#d9b86f,#b9924e); color:#17221b;
  font-weight:700; transition:transform .2s ease, box-shadow .2s ease;
}
.stButton>button:hover { transform:translateY(-2px); box-shadow:0 8px 22px #0005; color:#101a14; border-color:#f2d99c; }
div[data-baseweb="select"] > div { background:#24382d; border-color:#587460; }
@keyframes fadeUp { from {opacity:0;transform:translateY(16px)} to {opacity:1;transform:translateY(0)} }
@keyframes slideIn { from {opacity:0;transform:translateX(-12px)} to {opacity:1;transform:translateX(0)} }
@keyframes pulse { 0%,100% {box-shadow:0 0 0 0 #e7c77b22} 50% {box-shadow:0 0 0 9px #e7c77b00} }
.stProgress > div > div > div > div { background:linear-gradient(90deg,#9fc6a8,#e7c77b); }
footer {visibility:hidden}
</style>
""", unsafe_allow_html=True)

# ---------- Session state ----------
if "character" not in st.session_state: st.session_state.character = None
if "case_id" not in st.session_state: st.session_state.case_id = 1
if "revealed" not in st.session_state: st.session_state.revealed = 0
if "solved" not in st.session_state: st.session_state.solved = {}
if "show_solution" not in st.session_state: st.session_state.show_solution = False

def reset_case(case_id):
    st.session_state.case_id = case_id
    st.session_state.revealed = 0
    st.session_state.show_solution = False
    st.session_state.pop("suspect_answer", None)
    st.session_state.pop("victim_answer", None)

# ---------- Header ----------
st.markdown("""
<div class="hero">
  <div class="kicker">A cosy mystery adventure · 200 case files</div>
  <h1>THE CURIOUS CASE FILES</h1>
  <p>Choose your animal detective, inspect the evidence, question the clues, and solve the mystery. Every case has a victim, four suspects, and one culprit.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🗂️ Case desk")
    st.caption("Your investigation headquarters")
    chosen = st.selectbox("Choose a case", options=list(range(1, 201)),
                          index=st.session_state.case_id - 1,
                          format_func=lambda x: f"Case {x:03d}")
    if chosen != st.session_state.case_id:
        reset_case(chosen)
    st.progress(len(st.session_state.solved) / 200)
    st.write(f"**Solved:** {len(st.session_state.solved)} / 200")
    st.write(f"**Detective:** {st.session_state.character[1] if st.session_state.character else 'Not selected'}")
    st.markdown("---")
    st.caption("Tip: the first clue is not always the whole story. Compare evidence before accusing anyone.")

# ---------- Character selection ----------
if st.session_state.character is None:
    st.subheader("Choose your detective")
    st.write("Every detective can solve every case. Pick the companion whose style you like best.")
    cols = st.columns(4)
    for idx, character in enumerate(CHARACTERS):
        emoji, name, bio, skill = character
        with cols[idx % 4]:
            st.markdown(f"""<div class="character"><div class="emoji">{emoji}</div>
            <b>{name}</b><div class="muted">{bio}</div><small>Specialty: {skill}</small></div>""", unsafe_allow_html=True)
            if st.button(f"Choose {name}", key=f"char_{idx}", use_container_width=True):
                st.session_state.character = character
                st.rerun()
else:
    emoji, name, bio, skill = st.session_state.character
    a, b = st.columns([4, 1])
    with a:
        st.markdown(f"### {emoji} Detective {name} <span class='muted'>· {skill}</span>", unsafe_allow_html=True)
    with b:
        if st.button("Change detective"):
            st.session_state.character = None
            st.rerun()

    case = CASES[st.session_state.case_id - 1]
    st.markdown(f"""<div class="panel"><div class="kicker">Case file #{case['id']:03d}</div>
    <h2>{html.escape(case['title'])}</h2><p>{html.escape(case['brief'])}</p>
    <p class="muted">📍 Location: {html.escape(case['place'])} &nbsp; · &nbsp; 🎒 Missing: {html.escape(case['item'])}</p>
    </div>""", unsafe_allow_html=True)

    left, right = st.columns([1.05, 1])
    with left:
        st.markdown("### 👤 The victim")
        st.markdown(f"<div class='panel'><h3>{html.escape(case['victim'])}</h3><p class='muted'>The person who reported the missing item.</p></div>", unsafe_allow_html=True)
        st.markdown("### 🐾 Suspects")
        for suspect in case["suspects"]:
            st.markdown(f"<div class='panel'><b>{html.escape(suspect['name'])}</b> · {html.escape(suspect['species'].title())}<br><span class='muted'>Says they were in {html.escape(suspect['alibi'])}.</span></div>", unsafe_allow_html=True)
    with right:
        st.markdown("### 🔎 Evidence board")
        st.write(f"Clues uncovered: **{st.session_state.revealed} / {len(case['clues'])}**")
        st.progress(st.session_state.revealed / len(case["clues"]))
        for i, clue in enumerate(case["clues"][:st.session_state.revealed]):
            st.markdown(f"<div class='clue'><b>Clue {i+1}</b><br>{html.escape(clue)}</div>", unsafe_allow_html=True)
        if st.session_state.revealed < len(case["clues"]):
            if st.button("🕯️ Reveal next clue", use_container_width=True):
                st.session_state.revealed += 1
                st.rerun()
        else:
            st.success("All evidence collected. Time to make your deduction!")

    st.markdown("---")
    st.markdown("### 🧠 Make your deduction")
    st.caption("Study the evidence, then identify the suspect you believe took the missing item.")
    suspect_names = [s["name"] for s in case["suspects"]]
    victim_options = [case["victim"], "A witness", "The museum staff"]
    with st.form("deduction_form"):
        suspect_answer = st.selectbox("Who is the criminal suspect?", suspect_names, key="suspect_answer")
        victim_answer = st.selectbox("Who is the victim?", victim_options, key="victim_answer")
        reasoning = st.text_area("What clue convinced you? (optional)", placeholder="Explain how the evidence connects...")
        submitted = st.form_submit_button("🔐 Submit my deduction")
    if submitted:
        culprit_correct = suspect_answer == case["culprit"]["name"]
        victim_correct = victim_answer == case["victim"]
        if culprit_correct and victim_correct:
            st.session_state.solved[case["id"]] = True
            st.balloons()
            st.success(f"Case solved, Detective {name}! The culprit was {case['culprit']['name']} the {case['culprit']['species']}.")
            st.info(f"Motive: {case['culprit']['name']} {case['motive']}.")
            st.session_state.show_solution = True
        else:
            if not victim_correct:
                st.error("The victim identification is not correct. Re-read the case briefing.")
            if not culprit_correct:
                st.warning("That suspect does not fit all the evidence yet. Revisit the clues and try again.")
    if st.session_state.show_solution:
        st.markdown(f"<div class='panel'><h3>🧾 Detective's report</h3><p><b>Criminal:</b> {html.escape(case['culprit']['name'])} the {html.escape(case['culprit']['species'])}</p><p><b>Motive:</b> {html.escape(case['motive'].capitalize())}.</p><p><b>Evidence:</b> The pawprint, witness statement and scarf thread point to the same suspect.</p></div>", unsafe_allow_html=True)
    n1, n2, n3 = st.columns([1, 1, 2])
    with n1:
        if st.button("↻ Restart clues"):
            st.session_state.revealed = 0
            st.session_state.show_solution = False
            st.rerun()
    with n2:
        if st.button("➡️ Next case", disabled=st.session_state.case_id == 200):
            reset_case(min(200, st.session_state.case_id + 1))
            st.rerun()
    with n3:
        st.caption("Cases are generated from a repeatable mystery engine, so your progress stays consistent during this session.")
