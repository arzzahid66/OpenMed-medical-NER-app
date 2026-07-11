"""
OpenMed Demo — Medical NER & PII de-identification, running locally on CPU.

Flow (matches the demo brief):
  1. Pick a model from the sidebar (each with a plain-language "when to use it").
  2. Click one of the ready-made example questions, or type your own clinical text.
  3. Click "Analyze" to see the detected entities highlighted + a results table.
     For the PII model you also get a "de-identified" version of the text.

The models are small OpenMed token-classification models from Hugging Face. The
first time you pick a model it downloads (needs internet once); after that it is
cached and runs fully offline. Only one model is kept in memory at a time so the
app stays within Streamlit Community Cloud's ~1 GB RAM limit.
"""

import streamlit as st
from transformers import pipeline

from model_catalog import MODEL_LABELS, get_model
from ner_utils import (
    entities_to_dataframe,
    redact_text,
    render_highlighted_text,
)

st.set_page_config(page_title="OpenMed Demo", page_icon="🩺", layout="wide")


# --------------------------------------------------------------------------- #
# Model loading                                                               #
# --------------------------------------------------------------------------- #
# max_entries=1 -> only ONE model stays in RAM. When the user switches models
# the previous one is evicted, which keeps memory low enough for the free cloud
# tier. The cache also means re-running the app does not re-download the model.
@st.cache_resource(max_entries=1, show_spinner=False)
def load_pipeline(model_id):
    """Load an OpenMed token-classification pipeline on CPU.

    Uses exactly OpenMed's documented call so results match their own examples.
    device=-1 forces CPU (works on machines with no GPU and on the cloud).
    """
    return pipeline(
        task="token-classification",
        model=model_id,
        aggregation_strategy="simple",
        device=-1,
    )


# --------------------------------------------------------------------------- #
# Sidebar — model picker                                                      #
# --------------------------------------------------------------------------- #
st.sidebar.title("🩺 OpenMed Demo")
st.sidebar.caption("Local medical AI · no cloud LLM · runs on CPU")

selected_label = st.sidebar.selectbox(
    "1. Choose a model",
    MODEL_LABELS,
    help="Each model is trained for a different kind of medical entity.",
)
model = get_model(selected_label)

st.sidebar.markdown("### About this model")
st.sidebar.markdown(f"**When to use it:** {model['use_case']}")
st.sidebar.caption(f"Model: `{model['model_id']}`")
st.sidebar.divider()
st.sidebar.caption(
    "First use downloads the model (needs internet once), then it works offline."
)


# --------------------------------------------------------------------------- #
# Main area                                                                   #
# --------------------------------------------------------------------------- #
st.title("Medical Entity & Privacy Detector")
st.markdown(
    "Pick a model on the left, choose one of the example questions **or** type your "
    "own clinical text, then click **Analyze**."
)

# Keep the text box contents in session state so example buttons can fill it.
if "input_text" not in st.session_state:
    st.session_state.input_text = model["example_questions"][0]

# --- Example questions (so non-technical users know what to try) ----------- #
st.markdown(f"#### 💡 Try one of these ({model['domain']})")
cols = st.columns(2)
for i, example in enumerate(model["example_questions"]):
    if cols[i % 2].button(example, key=f"ex_{model['key']}_{i}", use_container_width=True):
        st.session_state.input_text = example

# --- Editable text box ----------------------------------------------------- #
text = st.text_area(
    "Clinical text to analyze",
    key="input_text",
    height=140,
)

analyze = st.button("🔍 Analyze", type="primary")

# --------------------------------------------------------------------------- #
# Run inference + show results                                                #
# --------------------------------------------------------------------------- #
if analyze:
    if not text.strip():
        st.warning("Please enter or pick some text first.")
        st.stop()

    with st.spinner(
        "Loading model and analyzing… (the first run for a model may take a "
        "minute while it downloads)"
    ):
        ner = load_pipeline(model["model_id"])
        entities = ner(text)

    st.markdown("### Highlighted result")
    st.markdown(
        render_highlighted_text(text, entities, model["color"]),
        unsafe_allow_html=True,
    )

    # PII models additionally show the anonymised text.
    if model["is_pii"]:
        st.markdown("### 🔒 De-identified text (privacy)")
        st.code(redact_text(text, entities), language=None)

    st.markdown("### Detected entities")
    if entities:
        st.dataframe(
            entities_to_dataframe(entities),
            use_container_width=True,
            hide_index=True,
        )
        st.caption(f"Found {len(entities)} entit{'y' if len(entities) == 1 else 'ies'}.")
    else:
        st.info("No entities found. Try one of the example questions above.")


# --------------------------------------------------------------------------- #
# Small style touch for the highlighted result box                           #
# --------------------------------------------------------------------------- #
st.markdown(
    """
    <style>
    .result-box {
        line-height: 2.1;
        font-size: 1.05rem;
        padding: 16px;
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)
