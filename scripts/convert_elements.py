import re
from pathlib import Path

BASE = Path('templates/elements')

pattern_title = re.compile(r'<title>(.*?)</title>', re.IGNORECASE)
pattern_meta = re.compile(r'<meta\s+name="(keywords|description)"\s+content="(.*?)"', re.IGNORECASE)

for file in BASE.glob('*.html'):
    text = file.read_text(encoding='utf-8')
    # extract title
    title_match = pattern_title.search(text)
    title = title_match.group(1) if title_match else 'Molla'
    # extract meta
    keywords = ''
    description = ''
    for m in pattern_meta.finditer(text):
        if m.group(1).lower() == 'keywords':
            keywords = m.group(2)
        elif m.group(1).lower() == 'description':
            description = m.group(2)
    # extract main content
    main_match = re.search(r'(<main class="main".*?</main>)', text, re.DOTALL)
    content = main_match.group(1) if main_match else ''
    # build new template text
    parts = []
    parts.append("{% extends 'layout/base.html' %}")
    parts.append("{% load static %}\n")
    parts.append("{% block page_title %}<title>" + title + "</title>{% endblock %}")
    parts.append("{% block meta_keywords %}<meta name=\"keywords\" content=\"" + keywords + "\">{% endblock %}")
    parts.append("{% block meta_description %}<meta name=\"description\" content=\"" + description + "\">{% endblock %}\n")
    parts.append("{% block content %}")
    parts.append(content)
    parts.append("{% endblock %}\n")
    file.write_text("\n".join(parts), encoding='utf-8')
    print(f"Rewrote {file.name}")
