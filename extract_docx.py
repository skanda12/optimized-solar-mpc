
import zipfile
import os
import shutil
import re
import xml.etree.ElementTree as ET

docx_path = r"c:\Users\skand\OneDrive\Desktop\env-el-main\optimized-solar-mpc\3.Env EL Report - III Semester.docx"
output_dir = r"c:\Users\skand\OneDrive\Desktop\env-el-main\optimized-solar-mpc\report_assets"

if os.path.exists(output_dir):
    shutil.rmtree(output_dir)
os.makedirs(output_dir)

print(f"Processing {docx_path}...")

try:
    with zipfile.ZipFile(docx_path, 'r') as zip_ref:
        # 1. Extract Images
        media_files = [f for f in zip_ref.namelist() if f.startswith('word/media/')]
        print(f"Found {len(media_files)} images.")
        for file in media_files:
            zip_ref.extract(file, output_dir)
            # Move out of nested folder
            src = os.path.join(output_dir, file)
            dst = os.path.join(output_dir, os.path.basename(file))
            if not os.path.exists(dst): # Avoid overwrite if logic is weird, but usually unique names
                shutil.move(src, dst)
        
        # Cleanup empty/nested dirs
        if os.path.exists(os.path.join(output_dir, 'word')):
            shutil.rmtree(os.path.join(output_dir, 'word'))

        # 2. Extract Text (Basic)
        if 'word/document.xml' in zip_ref.namelist():
            xml_content = zip_ref.read('word/document.xml')
            root = ET.fromstring(xml_content)
            
            # XML namespace for Word
            ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
            
            text_content = []
            for p in root.findall('.//w:p', ns):
                texts = [node.text for node in p.findall('.//w:t', ns) if node.text]
                if texts:
                    text_content.append(''.join(texts))
            
            with open(os.path.join(output_dir, 'extracted_text.txt'), 'w', encoding='utf-8') as f:
                f.write('\n'.join(text_content))
            print("Extracted text to extracted_text.txt")
            
    print("Done.")

except Exception as e:
    print(f"Error: {e}")
