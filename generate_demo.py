from pathlib import Path
import json
import fitz
from docx import Document

def generate(root: Path):
    root.mkdir(exist_ok=False)
    expected = {}
    categories = {
        "Finance": ("Invoice", "Payment due: USD 250. Invoice number"),
        "Meetings": ("Meeting minutes", "Attendees: Alex and Sam. Action items"),
        "Projects": ("Project proposal", "Scope: migrate the internal dashboard. Milestone"),
        "Learning": ("Study notes", "Topic: neural networks. Exercise"),
        "Personal": ("Travel itinerary", "Hotel reservation and departure date"),
    }
    for i, (category, (title, body)) in enumerate(categories.items()):
        for j in range(12):
            n = i * 12 + j
            ext = [".txt", ".pdf", ".docx"][j % 3]
            name = f"download_{(n * 17) % 61:02d}{ext}"
            content = f"{title}\n{body} {j+1}. Date: 202{4+j%3}-11-12."
            path = root / name
            if ext == ".txt":
                path.write_text(content, encoding="utf-8")
            elif ext == ".pdf":
                with fitz.open() as doc:
                    doc.new_page().insert_text((72,72), content)
                    doc.save(path)
            else:
                doc = Document()
                doc.add_paragraph(content)
                doc.save(path)
            expected[name] = category
    root.with_name(root.name + "_expected.json").write_text(json.dumps(expected, indent=2), encoding="utf-8")

if __name__ == "__main__":
    generate(Path("demo_downloads"))
    print("Created 60 synthetic files.")
