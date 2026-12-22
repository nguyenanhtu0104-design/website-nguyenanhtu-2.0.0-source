#!/usr/bin/env python3
from pathlib import Path
import sys, json, shutil, tempfile, subprocess, zipfile
P=Path(__file__).resolve().parent
R=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path.cwd()
req=['PROJECT_RULES.md','data/articles.json','content/articles','scripts/build.mjs','scripts/check-dist.mjs']
for x in req:
    if not (R/x).exists():
        sys.exit(f'Thiếu {x} trong source đích.')
meta=json.loads((P/'payload/data/waterpoint-dot1-metadata.json').read_text())
articles_path=R/'data/articles.json'
articles=json.loads(articles_path.read_text())
slugs=list(meta.keys())
changed=['data/articles.json','CHANGELOG.md']+[f'content/articles/{s}.html' for s in slugs]
with tempfile.TemporaryDirectory() as tmp:
    backup=Path(tmp); existed=set()
    for rel in changed:
        f=R/rel
        if f.is_file():
            existed.add(rel)
            b=backup/rel; b.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(f,b)
    try:
        by_slug={a.get('slug'):a for a in articles}
        for slug,data in meta.items():
            if slug not in by_slug:
                raise SystemExit(f'Không tìm thấy slug: {slug}')
            by_slug[slug].update(data)
            src=(P/f'payload/content/articles/{slug}.html').read_text()
            (R/f'content/articles/{slug}.html').write_text(src)
        articles_path.write_text(json.dumps(articles,ensure_ascii=False,indent=1)+'
')
        changelog=R/'CHANGELOG.md'
        prefix='## Nội dung — 2026-12-22 · Waterpoint đợt 1

- Hoàn thiện nội dung 5 bài: Waterpoint tổng thể, Park Village, Rivera Nagomi, The Aqua, Solaria Rise.
- Tăng cường điều hướng về công cụ mặt bằng/bảng tính hiện có.

'
        if changelog.exists():
            changelog.write_text(prefix+changelog.read_text())
        else:
            changelog.write_text(prefix)
        subprocess.run(['node','scripts/build.mjs'],cwd=R,check=True)
        subprocess.run(['node','scripts/check-dist.mjs'],cwd=R,check=True)
        out=P/'update-waterpoint-dot1-2026-12-22.zip'
        with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
            for rel in sorted(set(changed)):
                f=R/rel
                if f.exists(): z.write(f,rel)
        print('ĐÃ TẠO',out)
    except BaseException:
        for rel in changed:
            f=R/rel
            if rel in existed:
                shutil.copy2(backup/rel,f)
            elif f.is_file():
                f.unlink()
        raise
