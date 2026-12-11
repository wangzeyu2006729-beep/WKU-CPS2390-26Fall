"""Render the checked-in answer sheets into offline practice cards."""
from html import escape
from itertools import groupby
import re


TABLE_KINDS = {'机器码解码': 'decode', '执行追踪': 'trace'}


def render_answer(text):
    html = []
    kinds = set()
    table_kind = None
    blocks = text.split('```')
    assert len(blocks) % 2 == 1, 'Unclosed code block'
    for index, block in enumerate(blocks):
        if index % 2:
            html.append(f'<pre class="code-block"><code>{escape(block.strip())}</code></pre>')
            continue
        for is_table, group in groupby(block.splitlines(), lambda line: line.startswith('|')):
            if not is_table:
                for line in group:
                    if line.startswith('### '):
                        title = line.removeprefix('### ')
                        html.append(f'<h3>{escape(title)}</h3>')
                        table_kind = TABLE_KINDS.get(title)
                    elif line.strip():
                        html.append(f'<p>{escape(line)}</p>')
                continue
            rows = [[cell.strip() for cell in line.strip('|').split('|')] for line in group]
            header, divider, *body = rows
            assert body and all(len(row) == len(header) for row in rows), rows
            assert all(re.fullmatch('-{3,}', cell) for cell in divider), divider
            attrs = f' data-solution-format="{table_kind}"' if table_kind else ''
            label = next((title for title, kind in TABLE_KINDS.items() if kind == table_kind), '参考答案')
            html.append(f'<div class="table-wrap" tabindex="0" role="region" aria-label="{label}表格">'
                        f'<table{attrs}><thead><tr>')
            html.extend(f'<th scope="col">{escape(cell)}</th>' for cell in header)
            html.append('</tr></thead><tbody>')
            for row in body:
                html.append('<tr>')
                html.extend(f'<td>{escape(cell)}</td>' for cell in row)
                html.append('</tr>')
            html.append('</tbody></table></div>')
            if table_kind:
                kinds.add(table_kind)
    return ''.join(html), kinds


def add_reference_answers(path, questions):
    text = path.read_text()
    sections = re.split(r'^## ([A-Z0-9-]+)\s*$', text, flags=re.M)
    assert not sections[0].strip()
    written = zip(sections[1::2], sections[2::2])
    by_label = {q['label']: q for q in questions}
    for label, text in written:
        question = by_label[label]
        assert 'worked_reference' not in question, label
        html, kinds = render_answer(text)
        expected = set(question.get('lc3_templates', [])) & set(TABLE_KINDS.values())
        assert html and kinds == expected, (label, kinds, expected)
        question['worked_reference'] = html
    for question in questions:
        has_source = question.get('reference')
        if question.get('lc3_templates') or (question['type'] == 'written' and not has_source):
            assert question.get('worked_reference'), question['label']
