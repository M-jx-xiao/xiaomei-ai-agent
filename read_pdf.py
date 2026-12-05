from pathlib import Path
from pypdf import PdfReader

pdf_path = Path(__file__).parent / "退换货.pdf"
reader = PdfReader(pdf_path)

print(f"页数：{len(reader.pages)}")
for i, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""
    print(f"\n===== 第 {i} 页 =====\n")
    print(text)