"""Minimal DOCX support for text-only demo documents."""
from zipfile import ZipFile, ZIP_DEFLATED
from xml.etree import ElementTree as ET

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

def write_docx(path, content):
    document = ET.Element(f"{{{W}}}document")
    body = ET.SubElement(document, f"{{{W}}}body")
    for line in content.splitlines():
        p = ET.SubElement(body, f"{{{W}}}p")
        r = ET.SubElement(p, f"{{{W}}}r")
        ET.SubElement(r, f"{{{W}}}t").text = line
    with ZipFile(path, "x", compression=ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>')
        z.writestr("_rels/.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
        z.writestr("word/document.xml", ET.tostring(document, encoding="utf-8", xml_declaration=True))

def read_docx(path):
    with ZipFile(path) as z:
        info = z.getinfo("word/document.xml")
        if info.file_size > 5_000_000:
            raise ValueError("Document XML exceeds size limit")
        root = ET.fromstring(z.read(info))
    return "\n".join("".join(t.text or "" for t in p.iter(f"{{{W}}}t")) for p in root.iter(f"{{{W}}}p"))[:3000]
