from io import BytesIO
from docx import Document


def build_notes_doc(title: str, topic: str, notes: str) -> bytes:
    doc = Document()
    doc.add_heading(title, level=1)
    doc.add_paragraph(f"Topic: {topic}")
    doc.add_paragraph("\nNotes:\n")
    doc.add_paragraph(notes if notes.strip() else "(No notes entered)")

    out = BytesIO()
    doc.save(out)
    out.seek(0)
    return out.read()
