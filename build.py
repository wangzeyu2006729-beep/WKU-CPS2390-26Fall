"""Build the CPS2390 practice site from extracted, instructor-supplied TestBank text."""
from collections import Counter
from html import unescape
from pathlib import Path
import hashlib
import json
import re
from practice_ui import prepare_ui
from reviewed_answers import apply_review, REVISION
from reference_answers import add_reference_answers

ROOT = Path(__file__).resolve().parent
SOURCES = ROOT / 'sources'
CHAPTERS = [
    ('计算机系统概览', 'Welcome Aboard'),
    ('数据与运算', 'Bits, Data Types, and Operations'),
    ('数字逻辑', 'Digital Logic Structures'),
    ('冯诺依曼模型', 'The von Neumann Model'),
    ('LC-3 指令集', 'The LC-3'),
    ('程序设计与调试', 'Programming'),
    ('LC-3 汇编语言', 'Assembly Language'),
    ('子程序与数据结构', 'Data Structures'),
    ('输入与输出', 'I/O'),
]
LEGACY_TESTBANK_COUNT = 314
TYPES = {'tf': '判断题', 'mc': '选择题', 'fill': '填空题'}
CODES = {'tf': 'TF', 'mc': 'MC', 'fill': 'FB'}

CHAPTER_9_TAGS = {
    'tf': {9: (8, 9), 10: (8,), 12: (8,), 13: (8,), 14: (8, 9)},
    'mc': {4: (8,), 6: (8, 9), 9: (8,), 10: (8,), 11: (8,), 12: (8,), 13: (8,)},
    'fill': {1: (8,), 5: (7,), 6: (7,), 7: (7,), 8: (8,), 10: (7,), 11: (8,),
             12: (8,), 14: (8,), 15: (8,), 16: (8,), 18: (8,), 19: (8,)},
}
SOURCE_NOTES = {
    'C9-MC13': '原题库键为 A。JSR 的 PCoffset11 是 11 位有符号偏移，以递增后的 PC 为基准，最大正偏移为 1023 字。',
    'C9-FB11': '原题库填 31。LC-3 的 JSRR 使用 BaseR 指定的寄存器值作为跳转地址，指令没有 6 位索引字段。',
}


def clean(text):
    return re.sub(r'[ \t]+', ' ', text).strip()


def parse():
    questions = []
    reports = []
    legacy_written = json.loads((SOURCES / 'chapter-6-7-written.json').read_text())
    for chapter in range(1, len(CHAPTERS) + 1):
        path = SOURCES / f'chap{chapter:02d}tq.txt'
        text = path.read_text()
        sections = list(re.finditer(r'^(True/False|TRUE-FALSE|Multiple Choice|Fill in (?:the )?Blanks)\.?[ \t]*$', text, re.M | re.I))
        assert len(sections) == 3, path
        counts = Counter()
        seen = Counter()
        numbers = {'tf': [], 'mc': [], 'fill': []}
        for i, section in enumerate(sections):
            heading = section.group(1).lower()
            kind = 'mc' if heading.startswith('multiple') else 'fill' if heading.startswith('fill') else 'tf'
            body = text[section.end():sections[i+1].start() if i+1 < len(sections) else len(text)]
            starts = list(re.finditer(r'^\s*#?(\d+)\.\s*', body, re.M))
            for j, start in enumerate(starts):
                number = int(start.group(1))
                source = body[start.end():starts[j+1].start() if j+1 < len(starts) else len(body)].strip()
                seen[kind, number] += 1
                occurrence = seen[kind, number]
                suffix = chr(96 + occurrence) if occurrence > 1 else ''
                label = f'C{chapter}-{CODES[kind]}{number:02d}{suffix}'
                note = ''
                if occurrence > 1:
                    note += ' 原文此题号重复；标签末尾 b 表示同号的第二条，题目未合并或删除。'
                id_ = len(questions) + 1
                if chapter >= 8:
                    # Stored progress keys 315–331 already belong to written questions.
                    id_ += len(legacy_written)
                q = dict(id=id_, chapter=chapter-1, bank=kind, type=kind,
                         label=label, source_file=f'chap{chapter:02d}tq.doc', source_number=number,
                         source_occurrence=occurrence, source_text=source,
                         note=note.strip(), explanation='')
                if kind == 'tf':
                    match = re.search(r'\(\s*([TF])\s*\)\s*\.?\s*$', source, re.I)
                    assert match, (label, source)
                    q.update(text=source[:match.start()].strip(), options=['True', 'False'],
                             answer='A' if match[1].upper() == 'T' else 'B', source_answer=match[1].upper())
                elif kind == 'mc':
                    key = re.search(r'^\s*Answer\s*:\s*([a-g])\.?\s*$', source, re.M | re.I)
                    assert key, (label, source)
                    content = source[:key.start()].rstrip()
                    options = list(re.finditer(r'^\s*([a-g])\s*[.,]\s*', content, re.M))
                    assert 3 <= len(options) <= 7, (label, options)
                    hint = ''
                    items = []
                    for oi, option in enumerate(options):
                        assert option[1].lower() == 'abcdefg'[oi], label
                        value = content[option.end():options[oi+1].start() if oi+1 < len(options) else len(content)].strip()
                        if '(Hint:' in value:
                            value, hint = value.split('(Hint:', 1)
                            hint = '(Hint:' + hint
                        items.append(clean(value))
                    stem = content[:options[0].start()].strip()
                    if hint:
                        stem += '\n\n' + hint
                    q.update(text=stem, options=items, answer=key[1].upper(), source_answer=key[1].upper())
                    assert ord(q['answer'])-ord('A') < len(items), label
                else:
                    answers = []
                    def blank(match):
                        value = match[1].strip()
                        if value == 'n' and source[match.start()-1:match.start()] == 'a':
                            return match[0]  # Preserve a(n), a grammatical parenthesis.
                        if value.startswith('by generalizing '):
                            return match[0]  # Preserve the explanatory parenthesis in C3-FB01.
                        if label == 'C7-FB05' and value in {'s', 'Hint: how many'}:
                            return match[0]  # The plural suffix and hint are part of the stem.
                        answers.append(value)
                        return f'____[{len(answers)}]'
                    stem = re.sub(r'\(([^()]*)\)', blank, source)
                    assert answers, label
                    q.update(text=stem, options=[], answer=None, answers=answers, source_answer=answers)
                if chapter >= 8:
                    q['chapters'] = CHAPTER_9_TAGS[kind].get(number, (9,)) if chapter == 9 else (9,)
                if label in SOURCE_NOTES:
                    q['note'] = SOURCE_NOTES[label]
                questions.append(q)
                counts[kind] += 1
                numbers[kind].append(number)
        reports.append(dict(file=path.name, extracted_text_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                            questions=sum(counts.values()), types=dict(counts), source_numbers=numbers))
    assert sum(report['questions'] for report in reports[:7]) == LEGACY_TESTBANK_COUNT
    chapters = [dict(name=name, english=english) for name, english in CHAPTERS]
    apply_review([q for q in questions if q['chapter'] < 5])
    for q in questions:
        q.setdefault('answer_basis', 'source')
    data = dict(course=dict(code='CPS2390', school='Wenzhou-Kean University', instructor='Qixia Zhang',
                            term='26Fall', storage_key='cps2390-testbank-v1', review_revision=REVISION,
                            answer_basis='source'), chapters=chapters, questions=questions)
    additional_written = json.loads((SOURCES / 'additional-written.json').read_text())
    midterm = json.loads((SOURCES / 'midterm-review.json').read_text())
    for i, q in enumerate(legacy_written, LEGACY_TESTBANK_COUNT + 1):
        q['id'] = i
    for i, q in enumerate(additional_written + midterm, len(questions) + len(legacy_written) + 1):
        q['id'] = i
    written = legacy_written + additional_written + midterm
    for q in written:
        q.setdefault('source_unit', int(re.search(r'\d+', q['label'])[0]))
        q.update(chapter=q['chapters'][0] - 1, type='written', bank='written',
                 text=unescape(re.sub(r'<[^>]+>', ' ', q['prompt'])), options=[])
    written.sort(key=lambda q: (q['source_unit'] == 'midterm', q['source'], q['source_unit'], q['source_number']))
    data['written_questions'] = written
    all_questions = questions + written
    assert len({q['label'] for q in all_questions}) == len(all_questions)
    assert sorted(q['id'] for q in all_questions) == list(range(1, len(all_questions)+1))
    manifest = json.loads((SOURCES / 'manifest.json').read_text())
    for file in manifest['written_files']:
        group = [q for q in written if q['source'] == file['source'] and q['source_unit'] == file['unit']]
        assert [q['source_number'] for q in group] == list(range(1, file['questions']+1)), file
    data['coverage'] = {'testbank': {i: report['questions'] for i, report in enumerate(reports, 1)}}
    for file in manifest['written_files']:
        data['coverage'].setdefault(file['source'], {})[file['unit']] = file['questions']
    data['coverage']['assignment']['midterm'] = len(midterm)
    templates = json.loads((SOURCES / 'lc3-templates.json').read_text())
    questions_by_label = {q['label']: q for q in all_questions}
    for key, template in templates.items():
        labels = template.pop('questions').split()
        assert len(labels) == len(set(labels)), key
        for label in labels:
            questions_by_label[label].setdefault('lc3_templates', []).append(key)
    data['lc3_templates'] = templates
    add_reference_answers(SOURCES / 'reference-answers.md', all_questions)
    prepare_ui(ROOT, data)
    (ROOT / 'questions.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')
    (ROOT / 'source-audit.json').write_text(json.dumps(
        dict(total=len(all_questions), testbank_total=len(questions), files=reports,
             written_files=manifest['written_files'],
             midterm=[dict(label=q['label'], category=q['source'], file=q['source_file']) for q in midterm]),
        ensure_ascii=False, indent=2)+'\n')
    return data


def build():
    data = parse()
    template = (ROOT / 'template.html').read_text()
    for marker, value in prepare_ui(ROOT, data).items():
        template = template.replace(marker, value)
    all_questions = data['questions'] + data['written_questions']
    counts = Counter(q['type'] for q in all_questions)
    for kind, count in {**counts, 'total': len(all_questions)}.items():
        template = template.replace(f'__COUNT_{kind.upper()}__', str(count))
    (ROOT / 'index.html').write_text(template.replace('__QUIZ_DATA__', json.dumps(data, ensure_ascii=False).replace('</', '<\\/')))
    print(json.dumps({'questions':len(all_questions), 'types':dict(counts), 'coverage':data['coverage']}, ensure_ascii=False))


if __name__ == '__main__':
    build()
