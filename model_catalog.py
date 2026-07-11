"""
Model catalog for the OpenMed demo app.

This is the single source of truth the UI reads from. Each entry describes one
OpenMed model: which Hugging Face model to load, what it is good for ("when to
use it"), a highlight colour for its entities, and a few ready-made example
sentences so a non-technical user never has to guess what to type.

All model IDs below were confirmed to exist on https://huggingface.co/OpenMed.
They are small (~108-110M) token-classification models that run on CPU and
download automatically the first time they are selected, then work offline.
"""

# Each model is a dict. `is_pii=True` switches the app into de-identification
# mode (it also shows a redacted version of the text).
MODELS = [
    {
        "key": "disease",
        "domain": "Diseases & conditions",
        "model_id": "OpenMed/OpenMed-NER-DiseaseDetect-BioClinical-108M",
        "is_pii": False,
        "color": "#e57373",  # red
        "use_case": (
            "Pull diagnoses and medical conditions out of clinical notes "
            "(e.g. 'type 2 diabetes', 'pneumonia'). Use this when you want to "
            "know **what illnesses** a note is talking about."
        ),
        "example_questions": [
            "The patient was diagnosed with type 2 diabetes and chronic kidney disease.",
            "He presented with acute myocardial infarction and a history of hypertension.",
            "MRI findings were consistent with multiple sclerosis and mild cerebral atrophy.",
            "Symptoms suggested pneumonia complicated by sepsis.",
        ],
    },
    {
        "key": "pharma",
        "domain": "Drugs & chemicals",
        "model_id": "OpenMed/OpenMed-NER-PharmaDetect-BioClinical-108M",
        "is_pii": False,
        "color": "#64b5f6",  # blue
        "use_case": (
            "Find medications and chemical compounds ('metformin', 'aspirin'). "
            "Use this to build **drug lists**, or for pharmacovigilance / "
            "checking which medicines are mentioned."
        ),
        "example_questions": [
            "Administration of metformin and aspirin reduced her symptoms.",
            "The patient was prescribed 500 mg of amoxicillin three times daily.",
            "Warfarin dosage was adjusted after checking the INR levels.",
            "Ibuprofen and acetaminophen were given for pain relief.",
        ],
    },
    {
        "key": "oncology",
        "domain": "Oncology / cancer",
        "model_id": "OpenMed/OpenMed-NER-OncologyDetect-BioClinical-108M",
        "is_pii": False,
        "color": "#ba68c8",  # purple
        "use_case": (
            "Extract cancer-specific entities from oncology and pathology "
            "reports. Use this for **tumour / cancer** focused documents."
        ),
        "example_questions": [
            "Biopsy confirmed invasive ductal carcinoma of the left breast.",
            "The patient is undergoing chemotherapy for stage III non-small cell lung cancer.",
            "Metastatic melanoma was detected in the regional lymph nodes.",
            "Pathology showed adenocarcinoma with lymphovascular invasion.",
        ],
    },
    {
        "key": "protein",
        "domain": "Genes & proteins",
        "model_id": "OpenMed/OpenMed-NER-ProteinDetect-BioClinical-108M",
        "is_pii": False,
        "color": "#4db6ac",  # teal
        "use_case": (
            "Tag proteins and genes in biomedical / research text "
            "(e.g. 'HER2', 'BRCA1'). Use this for **lab and research** papers."
        ),
        "example_questions": [
            "Overexpression of the HER2 protein was observed in tumor cells.",
            "Mutations in the BRCA1 and TP53 genes were identified.",
            "The assay measured elevated levels of C-reactive protein.",
            "EGFR signaling was upregulated in the biopsy sample.",
        ],
    },
    {
        "key": "species",
        "domain": "Species / organisms",
        "model_id": "OpenMed/OpenMed-NER-SpeciesDetect-BioClinical-108M",
        "is_pii": False,
        "color": "#81c784",  # green
        "use_case": (
            "Identify organisms and pathogens ('E. coli', 'SARS-CoV-2'). "
            "Use this for **microbiology / infection** text."
        ),
        "example_questions": [
            "Cultures grew Escherichia coli and tested positive for SARS-CoV-2.",
            "The sample was contaminated with Staphylococcus aureus.",
            "Infection was traced to Plasmodium falciparum in the blood smear.",
            "Testing confirmed Mycobacterium tuberculosis.",
        ],
    },
    {
        "key": "anatomy",
        "domain": "Anatomy",
        "model_id": "OpenMed/OpenMed-NER-AnatomyDetect-BioClinical-108M",
        "is_pii": False,
        "color": "#ffb74d",  # orange
        "use_case": (
            "Locate anatomical structures and body parts in reports "
            "(e.g. 'right lung', 'femur'). Use this to know **where** in the "
            "body a finding is."
        ),
        "example_questions": [
            "The tumor was located in the upper lobe of the right lung.",
            "Inflammation was observed in the mucosa of the small intestine.",
            "The fracture involved the distal end of the femur.",
            "Lesions were found on the frontal cortex of the brain.",
        ],
    },
    {
        "key": "genome",
        "domain": "Genome / DNA",
        "model_id": "OpenMed/OpenMed-NER-GenomeDetect-BioClinical-108M",
        "is_pii": False,
        "color": "#a1887f",  # brown
        "use_case": (
            "Detect DNA / genome entities in genomics text (e.g. 'exon 4', "
            "'promoter region'). Use this for **genetics / sequencing** notes."
        ),
        "example_questions": [
            "The DNA sequence contained a promoter region upstream of the gene.",
            "A single nucleotide polymorphism was detected in exon 4.",
            "The chromosome showed a deletion in the p arm.",
            "Analysis revealed a mutation in the coding region of the genome.",
        ],
    },
    {
        "key": "pii",
        "domain": "PII de-identification (privacy)",
        "model_id": "OpenMed/OpenMed-PII-BioClinicalBERT-Base-110M-v1",
        "is_pii": True,
        "color": "#f06292",  # pink
        "use_case": (
            "Find and **redact private patient info** — names, IDs, dates, "
            "addresses, phone numbers. This is the headline privacy feature: "
            "use it to anonymise clinical text (HIPAA / GDPR style) before "
            "sharing it."
        ),
        "example_questions": [
            "John Smith, DOB 04/12/1975, MRN 55231, was admitted on March 3rd.",
            "Contact Mary Johnson at 555-203-1198 or mary.j@email.com for follow-up.",
            "Patient Robert Lee, age 62, lives at 42 Oak Street, Boston.",
            "Dr. Emily Carter saw the patient on 07/15/2024 at City Hospital.",
        ],
    },
]

# Convenient lookups used by the UI.
MODELS_BY_LABEL = {f"{m['domain']}": m for m in MODELS}
MODEL_LABELS = [m["domain"] for m in MODELS]


def get_model(label):
    """Return the model dict for a given domain label shown in the dropdown."""
    return MODELS_BY_LABEL[label]
