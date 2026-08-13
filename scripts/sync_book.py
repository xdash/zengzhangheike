#!/usr/bin/env python3
"""sync_book.py — 把《增长黑客》书 repo 的章节 md 同步为 VitePress 文档。

用法: python3 sync_book.py <书repo chapters 目录> <站点docs目录>
源目录: ../zengzhangheike-the-book/chapters（GitHub: xdash/zengzhangheike-the-book）。
章节文件名规范: NN-标题.md；images/ 目录整体复制（章节内相对引用）。
侧边栏标题取各章 md 的首个 H1，取不到则回退文件名。
"""
import json
import re
import shutil
import sys
from pathlib import Path

CHAPTER_RE = re.compile(r'^(\d+)-(.+)\.md$')
H1_RE = re.compile(r'^#\s+(.+)$', re.MULTILINE)
TAG_LIKE_RE = re.compile(r'<(?=[a-zA-Z/!])')
BOOK_REPO_URL = 'https://github.com/xdash/zengzhangheike-the-book'


def escape_inline_tags(text: str) -> str:
    """书稿正文里的裸标签（如 <activity>、<iframe>）会被 Vue 模板编译器误解析。
     fenced code block 内保持原样（markdown-it 会正确转义），块外转义 < 为 &lt;。"""
    out = []
    in_fence = False
    for line in text.split('\n'):
        if line.strip().startswith('```'):
            in_fence = not in_fence
        elif not in_fence:
            line = TAG_LIKE_RE.sub('&lt;', line)
        out.append(line)
    return '\n'.join(out)


def parse_chapter(filename: str):
    m = CHAPTER_RE.match(filename)
    if not m:
        return None
    return int(m.group(1)), m.group(2)


def extract_h1(text: str, fallback: str) -> str:
    m = H1_RE.search(text)
    return m.group(1).strip() if m else fallback


def inject_frontmatter(text: str, title: str) -> str:
    if text.startswith('---'):
        return text  # 已有 frontmatter，不覆写
    return f'---\ntitle: {title}\n---\n\n' + text


def write_book_index(book_dir: Path, chapters: list) -> None:
    lines = [
        '# 《增长黑客》开源版\n',
        f'> 范冰 著 · 电子工业出版社（2015 年 7 月）· 与 [GitHub 仓库]({BOOK_REPO_URL}) 同步\n',
        '作者本人免费开放全文，保留原书全部插图。'
        f'发现错漏欢迎到 [GitHub]({BOOK_REPO_URL}) 提 Issue 或 PR；'
        '转载请务必注明出处与作者，商业用途须获作者书面许可。\n',
        '## 目录\n',
    ]
    for c in chapters:
        lines.append(f"- [{c['title']}](/book/{c['file'][:-3]})")
    (book_dir / 'index.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')


def write_sidebar(dest_docs: Path, chapters: list) -> None:
    sidebar = [{'text': c['title'], 'link': f"/book/{c['file'][:-3]}"} for c in chapters]
    out = dest_docs / '.vitepress' / 'book-sidebar.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(sidebar, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def sync(src_dir, dest_docs) -> list:
    src_dir = Path(src_dir)
    dest_docs = Path(dest_docs)
    if not src_dir.is_dir():
        sys.exit(f'❌ 书稿源目录不存在: {src_dir}')
    book_dir = dest_docs / 'book'
    book_dir.mkdir(parents=True, exist_ok=True)

    # 清理旧章节（只清符合命名规范的文件，不碰 index.md 等其他内容）
    for old in book_dir.glob('*.md'):
        if CHAPTER_RE.match(old.name):
            old.unlink()

    chapters = []
    for f in sorted(src_dir.glob('*.md')):
        parsed = parse_chapter(f.name)
        if not parsed:
            print(f'⚠️ 跳过非章节文件: {f.name}')
            continue
        order, title = parsed
        text = f.read_text(encoding='utf-8')
        text = escape_inline_tags(text)
        title = extract_h1(text, title)
        dest = book_dir / f.name
        dest.write_text(inject_frontmatter(text, title), encoding='utf-8')
        chapters.append({'order': order, 'title': title, 'file': f.name})
        print(f'✅ 同步: {f.name}')

    if not chapters:
        sys.exit(f'❌ 源目录没有任何章节文件: {src_dir}')

    # 插图目录整体复制（章节内为 images/xxx 相对引用）
    src_images = src_dir / 'images'
    if src_images.is_dir():
        dest_images = book_dir / 'images'
        if dest_images.exists():
            shutil.rmtree(dest_images)
        shutil.copytree(src_images, dest_images)
        print(f'🖼 复制插图 {len(list(dest_images.iterdir()))} 张')

    write_book_index(book_dir, chapters)
    write_sidebar(dest_docs, chapters)
    print(f'📚 共同步 {len(chapters)} 章')
    return chapters


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('用法: python3 sync_book.py <书repo chapters 目录> <站点docs目录>')
    sync(sys.argv[1], sys.argv[2])
