# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os, json

desktop = 'C:/Users/lenovo/Desktop/1/'
files = sorted([f for f in os.listdir(desktop) if f.endswith('.docx')])

result = {}
for f in files:
    doc = Document(os.path.join(desktop, f))
    info = {
        'paragraphs': len(doc.paragraphs),
        'tables': len(doc.tables),
        'sections': [],
        'styles_used': set(),
        'content_preview': [],
    }

    for i, p in enumerate(doc.paragraphs):
        style_name = p.style.name if p.style else 'None'
        info['styles_used'].add(style_name)
        text = p.text.strip()

        # Collect section-like paragraphs (heading styles or bold/large text)
        is_heading = False
        for r in p.runs:
            if r.font.bold and r.font.size and r.font.size >= Pt(14):
                is_heading = True
            if r.font.size and r.font.size >= Pt(16):
                is_heading = True

        if style_name.startswith('Heading') or is_heading:
            info['sections'].append({'index': i, 'style': style_name, 'text': text[:80]})

        if text and i < 20:
            run_details = []
            for r in p.runs[:5]:
                rd = {
                    'text': r.text[:50],
                    'bold': r.font.bold,
                    'size': str(r.font.size) if r.font.size else None,
                    'font_name': r.font.name,
                }
                run_details.append(rd)
            info['content_preview'].append({
                'index': i,
                'style': style_name,
                'text': text[:80],
                'alignment': str(p.alignment),
                'runs': run_details,
            })

    info['styles_used'] = list(info['styles_used'])
    result[f] = info

# Write result to file
with open('docs_info.json', 'w', encoding='utf-8') as fp:
    json.dump(result, fp, ensure_ascii=False, indent=2)

print('Done - wrote docs_info.json')
