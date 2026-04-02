import os
import json
from datetime import datetime
from docx import Document


def create_application_folder(title: str):
    base_path = "applications"

    if not os.path.exists(base_path):
        os.makedirs(base_path)

    safe_title = "".join(c for c in title if c.isalnum() or c in " _-")[:50]
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")

    folder_name = f"{timestamp}_{safe_title}"
    path = os.path.join(base_path, folder_name)

    os.makedirs(path)

    return path


def save_json(path, filename, data):
    file_path = os.path.join(path, filename)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def save_txt(path, filename, content):
    file_path = os.path.join(path, filename)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)


def save_docx(path, filename, content):
    file_path = os.path.join(path, filename)

    doc = Document()

    for line in content.split("\n"):
        doc.add_paragraph(line)

    doc.save(file_path)


def fill_template(template_path, output_path, replacements):
    doc = Document(template_path)

    for paragraph in doc.paragraphs:
        for key, value in replacements.items():
            if key in paragraph.text:
                paragraph.text = paragraph.text.replace(key, value)

    doc.save(output_path)