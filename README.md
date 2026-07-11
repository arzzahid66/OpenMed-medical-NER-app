# 🩺 OpenMed Demo — Medical Entity & Privacy Detector

A simple **Streamlit** app that demos [OpenMed](https://huggingface.co/OpenMed)'s
medical AI models. It reads clinical text and:

- **Finds medical entities** — diseases, drugs, cancers, genes/proteins, species,
  anatomy, genome/DNA.
- **De-identifies private info (PII)** — names, IDs, dates, addresses, phone numbers,
  in HIPAA / GDPR style.

Everything runs **locally on CPU** with small (~108–110M) models — **no big LLM, no
cloud API**. Models download from Hugging Face the first time you pick them, then work
offline.

## How to use it
1. **Pick a model** in the sidebar — each one has a plain-language *"when to use it"*.
2. **Click an example question** (or type your own clinical text).
3. Click **Analyze** to see highlighted entities + a results table. For the PII model
   you also get a fully **de-identified** version of the text.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
The first analysis with each model downloads it (needs internet once). After that the
model is cached and runs offline.

> Tip: models are cached under your Hugging Face cache (`~/.cache/huggingface`, or wherever
> `HF_HOME` points). Downloads **resume** — if one is interrupted, just run again.

### Downloads slow or timing out?
Unauthenticated Hugging Face downloads are rate-limited and can stall on a slow connection
(`read operation timed out` / `peer closed connection`). To fix:
- **Use a free token** (fastest): create one at <https://huggingface.co/settings/tokens>, then
  `huggingface-cli login` (or set `HF_TOKEN=...`). This raises rate limits a lot.
- Or set a longer timeout and retry: `HF_HUB_DOWNLOAD_TIMEOUT=180` (downloads resume where they left off).
- Streamlit Community Cloud's fast networking downloads these models without any of this.

## Deploy on Streamlit Community Cloud
1. Push this folder to a **public GitHub repo**.
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. **New app** → pick your repo/branch → set **Main file path** to `app.py` → **Deploy**.
4. No secrets are needed — all OpenMed models used here are public.

**Memory note:** the free tier has ~1 GB RAM, so the app keeps **only one model in
memory at a time** (`@st.cache_resource(max_entries=1)`) and uses the smallest practical
model sizes. If a model ever runs out of memory on the cloud, swap it in
[`model_catalog.py`](model_catalog.py) for a smaller variant (e.g. `...-ElectraMed-33M`).

## Project layout
| File | What it does |
|------|--------------|
| [`app.py`](app.py) | The Streamlit UI and inference logic. |
| [`model_catalog.py`](model_catalog.py) | The list of models: IDs, use cases, colors, example questions. Edit this to add/remove models. |
| [`requirements.txt`](requirements.txt) | Dependencies (CPU-only PyTorch). |
| `.streamlit/config.toml` | Theme + server settings. |

## The models used
| Domain | Model |
|--------|-------|
| Diseases & conditions | `OpenMed/OpenMed-NER-DiseaseDetect-BioClinical-108M` |
| Drugs & chemicals | `OpenMed/OpenMed-NER-PharmaDetect-BioClinical-108M` |
| Oncology / cancer | `OpenMed/OpenMed-NER-OncologyDetect-BioClinical-108M` |
| Genes & proteins | `OpenMed/OpenMed-NER-ProteinDetect-BioClinical-108M` |
| Species / organisms | `OpenMed/OpenMed-NER-SpeciesDetect-BioClinical-108M` |
| Anatomy | `OpenMed/OpenMed-NER-AnatomyDetect-BioClinical-108M` |
| Genome / DNA | `OpenMed/OpenMed-NER-GenomeDetect-BioClinical-108M` |
| PII de-identification | `OpenMed/OpenMed-PII-BioClinicalBERT-Base-110M-v1` |

Models by [OpenMed](https://huggingface.co/OpenMed) (Maziyar Panahi). This app is an
independent demo wrapper.
