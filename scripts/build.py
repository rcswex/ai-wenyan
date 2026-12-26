"""由 SKILL.md 生成 prompts/system.md，并核对各份的一致与字数。

python scripts/build.py          重新生成并核对
python scripts/build.py --check  只核对，不改文件
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMITS = {'prompts/compact.md': 5000, 'prompts/mini.md': 1500}
START, STOP = '<!-- 用法表起 -->\n', '<!-- 用法表止 -->'


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


def between(text):
    return text.split(START)[1].split(STOP)[0]


def rows(skill):
    lines = between(skill).strip().splitlines()[2:]
    return [[c.strip() for c in line.strip('|').split('|')] for line in lines]


def system(skill):
    body = skill.split('---\n', 2)[2].split('## 六、查考')[0]
    return body.replace(START, '').replace(STOP, '').strip() + '\n'


def compact(old, table):
    head = old.split('【用法表】')[0]
    return head + '【用法表】用语｜话例｜管到哪里\n' + '\n'.join('｜'.join(r) for r in table) + '\n'


def main():
    skill = read('SKILL.md')
    table = rows(skill)
    wanted = {
        'prompts/system.md': system(skill),
        'prompts/compact.md': compact(read('prompts/compact.md'), table),
    }
    bad = []
    for name, text in wanted.items():
        path = ROOT / name
        if path.exists() and read(name) == text:
            continue
        if '--check' in sys.argv:
            bad.append(f'{name} 与 SKILL.md 不一致')
        else:
            path.write_text(text, encoding='utf-8', newline='\n')
    name = re.search(r'^name: (.+)$', skill, re.M).group(1)
    description = re.search(r'^description: "(.+)"$', skill, re.M).group(1)
    if name != 'ai-wenyan':
        bad.append('name 应为 ai-wenyan')
    if len(description) > 1024:
        bad.append(f'description 有 {len(description)} 字，超过 1024')
    if len(table) != 80:
        bad.append(f'用法表有 {len(table)} 条，应为 80')
    for file, limit in LIMITS.items():
        count = len(read(file))
        print(f'{file}　{count} 字，限 {limit}')
        if count > limit:
            bad.append(f'{file} 超过 {limit} 字')
    for link in re.findall(r'\]\((references/[^)]+)\)', skill):
        if not (ROOT / link).exists():
            bad.append(f'缺 {link}')
    print('\n'.join(bad) or '核对通过')
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main())
