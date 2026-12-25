from pathlib import Path
from typing import Iterable

import pypdfium2 as pdfium
from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader


ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
CV_DIR = PUBLIC / "cv"
IMAGE_DIR = PUBLIC / "images" / "cv"
SOURCE_HEADSHOT = ROOT / "assets" / "cv" / "headshot-source.jpg"
HEADSHOT = IMAGE_DIR / "headshot.jpg"

PAGE_W, PAGE_H = A4
STRIPE_W = 26
MARGIN_L = 46
MARGIN_R = 46
RIGHT = PAGE_W - MARGIN_R
CONTENT_W = RIGHT - MARGIN_L

INK = HexColor("#202524")
MUTED = HexColor("#5A6561")
GREEN = HexColor("#275317")       # section headings (from the template)
GREEN_LINK = HexColor("#3A6B2E")  # email / links
STRIPE = HexColor("#E9F1E2")      # soft mint left band
TITLE_LT = HexColor("#B7BCB4")    # "LEBENSLAUF" light grey
TITLE_DK = HexColor("#6C716A")    # "ADARSH SARDA" grey
RULE = HexColor("#C4C9C2")
FRAME = HexColor("#D3D8D1")
PAPER = HexColor("#FBFAF6")

BODY = "Helvetica"
BOLD = "Helvetica-Bold"


ENGLISH = {
    "filename": "adarsh-sarda-cv-english.pdf",
    "preview": "english-preview.png",
    "title_word": "CURRICULUM VITAE",
    "name": "ADARSH SARDA",
    "contact": "Amberg, Germany   |   Phone: +49 1551 0438756",
    "email": "adarshsarda29@gmail.com",
    "born": "Born: 29 May 2000 in India",
    "sections": {
        "profile": "About me",
        "education": "Education",
        "experience": "Experience",
        "skills": "Skills",
        "interests": "Interests & Hobbies",
    },
    "profile": (
        "I study AI for industrial applications at OTH Amberg-Weiden. I’ve built models to classify patents and recognize emotions from speech and text. My current research focuses on language model security and red teaming."
    ),
    "education": [
        {
            "date": "03/2025\npresent",
            "title": "M.Sc. Artificial Intelligence for Industrial Applications",
            "meta": "OTH Amberg-Weiden, Amberg, Bavaria   ·   Current grade 1.9",
            "bullets": [
                "Developed ODSB, a backdoor in Qwen2.5-3B-Instruct that responds to the order of two requests. It activated in 140/140 tests in the target order and 0/140 in reverse.",
            ],
            "link": ("Project and results", "https://adarshsarda.github.io/projects/odsb-semantic-backdoors/"),
        },
        {
            "date": "08/2019\n06/2023",
            "title": "B.Tech in Information Technology",
            "meta": "Institute of Engineering and Management, Kolkata, India   ·   Grade 1.7 (8.6/10)",
            "bullets": [
                "Built an LSTM model that combined speech and text to recognize emotions. Coauthored a book chapter on the project published by Springer in 2023.",
            ],
            "link": ("Publication and DOI", "https://doi.org/10.1007/978-981-19-5191-6_2"),
        },
    ],
    "experience": [
        {
            "date": "01/2023\n07/2024",
            "title": "Research Analyst",
            "meta": "GreyB Research Pte., Chandigarh, India",
            "bullets": [
                "Built a machine learning model to classify large collections of patents by technology.",
                "Researched prior art, assessed potential patent infringement and identified emerging technologies for international clients in AI, blockchain and telecommunications (3GPP, IETF).",
            ],
        }
    ],
    "skills": [
        ("Tools", "Python, PyTorch, scikit-learn, Vertex AI (GCP)"),
        ("AI", "NLP, AI agents, adversarial ML, explainable AI, threat modeling, red teaming, prompt engineering"),
        ("Languages", "English (C1), German (B1), Hindi (native)"),
    ],
    "interests": [
        "Music (singing, synthesizer, ukulele, guitar)",
        "Cooking Asian dishes, especially Indian food",
    ],
    "updated": "Updated December 2026",
    "site": "adarshsarda.github.io",
}


GERMAN = {
    "filename": "adarsh-sarda-lebenslauf-deutsch.pdf",
    "preview": "german-preview.png",
    "title_word": "LEBENSLAUF",
    "name": "ADARSH SARDA",
    "contact": "Amberg, Deutschland   |   Tel.: +49 1551 0438756",
    "email": "adarshsarda29@gmail.com",
    "born": "Geboren: 29. Mai 2000 in Indien",
    "sections": {
        "profile": "Über mich",
        "education": "Bildungsweg",
        "experience": "Berufserfahrung",
        "skills": "Kenntnisse",
        "interests": "Interessen & Hobbys",
    },
    "profile": (
        "Ich studiere KI für industrielle Anwendungen an der OTH Amberg-Weiden. Ich habe Modelle zur Patentklassifikation und zur Emotionserkennung aus Sprache und Text entwickelt. Aktuell untersuche ich die Sicherheit von Sprachmodellen mit Red Teaming."
    ),
    "education": [
        {
            "date": "03/2025\nHeute",
            "title": "M.Sc. Künstliche Intelligenz für industrielle Anwendungen",
            "meta": "OTH Amberg-Weiden, Amberg, Bayern   ·   Aktuelle Note 1,9",
            "bullets": [
                "Entwickelte ODSB, eine Backdoor in Qwen2.5-3B-Instruct. Bei zwei Anfragen in der festgelegten Reihenfolge löste sie in 140 von 140 Tests aus, in umgekehrter Reihenfolge in 0 von 140.",
            ],
            "link": ("Projekt und Ergebnisse", "https://adarshsarda.github.io/de/projects/odsb-semantic-backdoors/"),
        },
        {
            "date": "08/2019\n06/2023",
            "title": "B.Tech in Information Technology",
            "meta": "Institute of Engineering and Management, Kalkutta, Indien   ·   Note 1,7 (8,6/10)",
            "bullets": [
                "Entwickelte ein LSTM-Modell, das Emotionen anhand von Sprache und Text erkennt. Veröffentlichte die Ergebnisse 2023 als Mitautor eines Buchkapitels bei Springer.",
            ],
            "link": ("Publikation und DOI", "https://doi.org/10.1007/978-981-19-5191-6_2"),
        },
    ],
    "experience": [
        {
            "date": "01/2023\n07/2024",
            "title": "Research Analyst",
            "meta": "GreyB Research Pte., Chandigarh, Indien",
            "bullets": [
                "Entwickelte ein Modell, das große Patentbestände automatisch nach Technologiegebiet klassifiziert.",
                "Recherchierte für internationale Kunden den Stand der Technik, prüfte mögliche Patentverletzungen und identifizierte neue Technologien in den Bereichen KI, Blockchain und Telekommunikation (3GPP, IETF).",
            ],
        }
    ],
    "skills": [
        ("Tools", "Python, PyTorch, scikit-learn, Vertex AI (GCP)"),
        ("KI", "NLP, KI-Agenten, Adversarial ML, erklärbare KI, Bedrohungsmodellierung, Red Teaming, Prompt Engineering"),
        ("Sprachen", "Englisch (C1), Deutsch (B1), Hindi (Muttersprache)"),
    ],
    "interests": [
        "Musik (Gesang, Synthesizer, Ukulele, Gitarre)",
        "Asiatisch kochen, besonders indische Gerichte",
    ],
    "updated": "Aktualisiert im Dezember 2026",
    "site": "adarshsarda.github.io",
}


def crop_headshot() -> None:
    image = Image.open(SOURCE_HEADSHOT).convert("RGB")
    w, h = image.size
    target = 4 / 5
    cw = min(w, int(h * target))
    ch = int(cw / target)
    left = max(0, (w - cw) // 2)
    top = max(0, int(h * 0.02))
    image.crop((left, top, left + cw, min(h, top + ch))).resize(
        (440, 550), Image.Resampling.LANCZOS
    ).save(HEADSHOT, quality=92, optimize=True)


def wrap_lines(text: str, font: str, size: float, max_width: float) -> list[str]:
    lines: list[str] = []
    for raw in text.split("\n"):
        words = raw.split()
        current = ""
        for word in words:
            candidate = f"{current} {word}".strip()
            if current and stringWidth(candidate, font, size) > max_width:
                lines.append(current)
                current = word
            else:
                current = candidate
        lines.append(current)
    return lines


def draw_wrapped(pdf, text, x, y, width, *, font=BODY, size=9.3, color=INK, leading=12.0) -> float:
    pdf.setFont(font, size)
    pdf.setFillColor(color)
    for line in wrap_lines(text, font, size, width):
        pdf.drawString(x, y, line)
        y -= leading
    return y


def draw_heading(pdf, label, x, y, width) -> float:
    pdf.setFillColor(GREEN)
    pdf.setFont(BOLD, 12.5)
    pdf.drawString(x, y, label)
    pdf.setStrokeColor(GREEN)
    pdf.setLineWidth(1.1)
    pdf.line(x, y - 6, x + width, y - 6)
    return y - 23


def draw_bullets(pdf, items: Iterable[str], x, y, width) -> float:
    for item in items:
        pdf.setFillColor(GREEN)
        pdf.setFont(BOLD, 9)
        pdf.drawString(x, y, "-")
        y = draw_wrapped(pdf, item, x + 9, y, width - 9, size=10.4, leading=14)
        y -= 3.5
    return y


DATE_W = 70


def draw_entry(pdf, entry, x, y, width, *, spacing=9.0) -> float:
    tx = x + DATE_W
    tw = width - DATE_W
    if entry.get("date"):
        pdf.setFont(BOLD, 9.4)
        pdf.setFillColor(INK)
        dy = y
        for line in entry["date"].split("\n"):
            pdf.drawString(x, dy, line)
            dy -= 11
    yy = draw_wrapped(pdf, entry["title"], tx, y, tw, font=BOLD, size=11, leading=14)
    if entry.get("meta"):
        yy = draw_wrapped(pdf, entry["meta"], tx, yy, tw, size=9.6, color=MUTED, leading=13)
    if entry.get("bullets"):
        yy = draw_bullets(pdf, entry["bullets"], tx, yy - 3, tw)
    if entry.get("link"):
        label, url = entry["link"]
        pdf.setFont(BODY, 9.6)
        pdf.setFillColor(GREEN_LINK)
        pdf.drawString(tx + 9, yy, label)
        pdf.linkURL(url, (tx + 9, yy - 2, tx + 9 + stringWidth(label, BODY, 9.6), yy + 9), relative=0)
        yy -= 12
    return yy - spacing


def draw_skills(pdf, groups, x, y, width) -> float:
    for label, value in groups:
        pdf.setFont(BOLD, 10.2)
        pdf.setFillColor(GREEN)
        pdf.drawString(x, y, "-")
        pdf.setFillColor(INK)
        pdf.drawString(x + 9, y, f"{label}:")
        offset = 9 + stringWidth(f"{label}:  ", BOLD, 10.2)
        y = draw_wrapped(pdf, value, x + offset, y, width - offset, size=10.2, leading=13.8)
        y -= 4
    return y


def create_pdf(content: dict) -> Path:
    output = CV_DIR / content["filename"]
    pdf = canvas.Canvas(str(output), pagesize=A4, pageCompression=1)
    pdf.setTitle(f"{content['title_word'].title()}: Adarsh Sarda")
    pdf.setAuthor("Adarsh Sarda")
    pdf.setSubject("Curriculum vitae")

    # Background, mint stripe, page frame.
    pdf.setFillColor(PAPER)
    pdf.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    pdf.setFillColor(STRIPE)
    pdf.rect(0, 0, STRIPE_W, PAGE_H, fill=1, stroke=0)
    pdf.setStrokeColor(FRAME)
    pdf.setLineWidth(0.8)
    pdf.rect(10, 10, PAGE_W - 20, PAGE_H - 20, fill=0, stroke=1)

    # Photo, top-left.
    pw, ph = 92, 115
    px, py = MARGIN_L, PAGE_H - 40 - ph
    pdf.drawImage(ImageReader(str(HEADSHOT)), px, py, width=pw, height=ph,
                  preserveAspectRatio=True, mask="auto")
    pdf.setStrokeColor(MUTED)
    pdf.setLineWidth(0.9)
    pdf.rect(px, py, pw, ph, fill=0, stroke=1)

    # Title, right of photo (two-tone).
    ty = PAGE_H - 66
    pdf.setFont(BOLD, 21)
    name_w = stringWidth(content["name"], BOLD, 21)
    lead = content["title_word"] + "  "
    lead_w = stringWidth(lead, BOLD, 21)
    nx = RIGHT - name_w
    pdf.setFillColor(TITLE_LT)
    pdf.drawString(nx - lead_w, ty, lead)
    pdf.setFillColor(TITLE_DK)
    pdf.drawString(nx, ty, content["name"])

    # Contact block, centred in the region right of the photo.
    region_l = px + pw + 18
    cx = (region_l + RIGHT) / 2
    pdf.setFont(BODY, 9.5)
    pdf.setFillColor(MUTED)
    pdf.drawCentredString(cx, PAGE_H - 96, content["contact"])
    mail_label = "Mail: "
    mail_w = stringWidth(mail_label, BODY, 9.5) + stringWidth(content["email"], BODY, 9.5)
    mx = cx - mail_w / 2
    pdf.drawString(mx, PAGE_H - 108, mail_label)
    pdf.setFillColor(GREEN_LINK)
    pdf.drawString(mx + stringWidth(mail_label, BODY, 9.5), PAGE_H - 108, content["email"])
    pdf.linkURL("mailto:" + content["email"], (mx, PAGE_H - 110, mx + mail_w, PAGE_H - 100), relative=0)
    pdf.setFillColor(MUTED)
    pdf.drawCentredString(cx, PAGE_H - 120, content["born"])

    # Sections.
    y = min(py - 22, PAGE_H - 150)
    s = content["sections"]

    y = draw_heading(pdf, s["profile"], MARGIN_L, y, CONTENT_W)
    y = draw_wrapped(pdf, content["profile"], MARGIN_L, y, CONTENT_W, size=10.6, leading=14.5)

    y = draw_heading(pdf, s["education"], MARGIN_L, y - 13, CONTENT_W)
    for entry in content["education"]:
        y = draw_entry(pdf, entry, MARGIN_L, y, CONTENT_W)

    y = draw_heading(pdf, s["experience"], MARGIN_L, y - 5, CONTENT_W)
    for entry in content["experience"]:
        y = draw_entry(pdf, entry, MARGIN_L, y, CONTENT_W, spacing=10)

    y = draw_heading(pdf, s["skills"], MARGIN_L, y - 5, CONTENT_W)
    y = draw_skills(pdf, content["skills"], MARGIN_L, y, CONTENT_W)

    y = draw_heading(pdf, s["interests"], MARGIN_L, y - 6, CONTENT_W)
    y = draw_bullets(pdf, content["interests"], MARGIN_L, y, CONTENT_W)

    # Footer.
    pdf.setFont(BODY, 7.3)
    pdf.setFillColor(MUTED)
    pdf.drawString(MARGIN_L, 26, content["updated"])
    pdf.drawRightString(RIGHT, 26, content["site"])

    pdf.linkURL("https://" + content["site"] + "/", (RIGHT - stringWidth(content["site"], BODY, 7.3), 24, RIGHT, 34), relative=0)
    if y < 36:
        raise ValueError("CV content overlaps footer")
    pdf.save()
    return output


def render_preview(pdf_path: Path, filename: str) -> None:
    document = pdfium.PdfDocument(str(pdf_path))
    page = document[0]
    image = page.render(scale=1.65).to_pil().convert("RGB")
    image.save(IMAGE_DIR / filename, optimize=True)


def main() -> None:
    CV_DIR.mkdir(parents=True, exist_ok=True)
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    if not HEADSHOT.exists():
        crop_headshot()
    for content in (ENGLISH, GERMAN):
        pdf_path = create_pdf(content)
        render_preview(pdf_path, content["preview"])
        print("wrote", pdf_path.name)


if __name__ == "__main__":
    main()
