from pathlib import Path
from pypdf import PdfReader

pdf_path = Path(__file__).parent / "退换货.pdf"
reader = PdfReader(pdf_path)

chunks = []
for page_num, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""
    section = ""
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line[0] in "一二三四五六七八九十":
            section = line
            continue
        if section:
            chunks.append({"page": page_num, "section": section, "text": line,"full": f"{section} : {line}"})

if __name__ == "__main__":
    print(f"一共切出 {len(chunks)} 段：\n")
    for i, c in enumerate(chunks, start=1):
        print(f"[{i}] 第{c['page']}页 | {c['section']} | {c['full']}")