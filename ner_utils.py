"""
Pure helper functions for turning NER pipeline output into display-ready data.

Kept separate from app.py so they can be tested without a Streamlit runtime.
Each function takes the raw output of a Hugging Face token-classification
pipeline (a list of dicts with 'word', 'entity_group', 'score', 'start', 'end').
"""

import html

import pandas as pd


def render_highlighted_text(text, entities, color):
    """Return an HTML string of `text` with each entity span highlighted.

    Walks the text left to right, wrapping each entity in a coloured <mark>
    that shows its type as a small superscript label. Overlapping spans are
    skipped so the output stays well-formed.
    """
    if not entities:
        return f"<div class='result-box'>{html.escape(text)}</div>"

    spans = sorted(entities, key=lambda e: e["start"])
    out = []
    cursor = 0
    for ent in spans:
        start, end = ent["start"], ent["end"]
        if start < cursor:  # skip any overlapping span
            continue
        out.append(html.escape(text[cursor:start]))
        label = html.escape(str(ent.get("entity_group", "ENTITY")))
        piece = html.escape(text[start:end])
        out.append(
            f"<mark style='background:{color};padding:2px 4px;border-radius:4px;'>"
            f"{piece}"
            f"<sup style='font-size:0.65em;opacity:0.8;margin-left:3px;'>{label}</sup>"
            f"</mark>"
        )
        cursor = end
    out.append(html.escape(text[cursor:]))
    return f"<div class='result-box'>{''.join(out)}</div>"


def redact_text(text, entities):
    """Replace every detected entity with [REDACTED-<TYPE>] (PII mode)."""
    if not entities:
        return text
    spans = sorted(entities, key=lambda e: e["start"])
    out = []
    cursor = 0
    for ent in spans:
        start, end = ent["start"], ent["end"]
        if start < cursor:
            continue
        out.append(text[cursor:start])
        label = str(ent.get("entity_group", "PII")).upper()
        out.append(f"[REDACTED-{label}]")
        cursor = end
    out.append(text[cursor:])
    return "".join(out)


def entities_to_dataframe(entities):
    """Turn pipeline output into a tidy table for display."""
    rows = [
        {
            "Entity": e["word"],
            "Type": e.get("entity_group", ""),
            "Confidence": round(float(e["score"]), 3),
            "Start": e["start"],
            "End": e["end"],
        }
        for e in entities
    ]
    return pd.DataFrame(rows, columns=["Entity", "Type", "Confidence", "Start", "End"])
