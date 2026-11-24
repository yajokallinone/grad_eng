import os
import subprocess
from pypdf import PdfWriter

def main():
    base_dir = r"d:\grad_eng"
    full_dir = os.path.join(base_dir, "page_prints")
    os.makedirs(full_dir, exist_ok=True)
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

    pages = [
        ("01_Home", "http://localhost:3000/"),
        ("02_Programs_Directory", "http://localhost:3000/programs"),
        ("03_Program_Detail_Civil", "http://localhost:3000/programs/M.Eng.(Civil%20Engineering)"),
        ("04_Research_Theses", "http://localhost:3000/research"),
        ("05_Scholarships", "http://localhost:3000/scholarships"),
        ("06_Virtual_Laboratory", "http://localhost:3000/laboratory"),
        ("07_Polar_AI_Chatbot", "http://localhost:3000/?openChatbot=true"),
    ]

    pdf_files = []
    for name, url in pages:
        pdf_path = os.path.join(full_dir, f"{name}.pdf")
        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            url
        ]
        print(f"Printing {name}...")
        try:
            res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=25)
            if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 0:
                print(f"Done {name}: {os.path.getsize(pdf_path):,} bytes")
                pdf_files.append(pdf_path)
            else:
                print(f"Failed {name}")
        except Exception as e:
            print(f"Error {name}: {e}")

    writer = PdfWriter()
    for p in pdf_files:
        writer.append(p)

    combined_path = os.path.join(base_dir, "CMU_Engineering_All_Pages_Full.pdf")
    writer.write(combined_path)
    writer.close()
    print(f"SUCCESS: Merged {len(pdf_files)} pages into: {combined_path} ({os.path.getsize(combined_path):,} bytes)")

if __name__ == "__main__":
    main()
