import os
import sys

try:
    from pptx import Presentation
except ImportError:
    print("python-pptx library not found. Attempting to install it first.")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-pptx"])
    from pptx import Presentation

def extract_pptx_info(filepath, output_txt):
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return
        
    prs = Presentation(filepath)
    print(f"Total slides: {len(prs.slides)}")
    
    with open(output_txt, 'w', encoding='utf-8') as f:
        for idx, slide in enumerate(prs.slides):
            f.write(f"=== Slide {idx + 1} ===\n")
            
            # Extract slide title if available
            title = ""
            if slide.shapes.title:
                title = slide.shapes.title.text
            f.write(f"Title: {title}\n")
            
            # Extract all text in slide shapes
            f.write("Slide Text:\n")
            for shape in slide.shapes:
                if hasattr(shape, "text") and shape.text:
                    # Clean double newlines and indent
                    text_clean = shape.text.replace('\n', ' | ')
                    f.write(f"  - {text_clean}\n")
            
            # Extract notes if available
            f.write("Notes:\n")
            if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
                notes = slide.notes_slide.notes_text_frame.text
                f.write(notes + "\n")
            else:
                f.write("[No Notes]\n")
            f.write("\n" + "="*40 + "\n\n")
    print(f"Extracted info written to {output_txt}")

if __name__ == "__main__":
    filepath = r"c:\Users\검은토끼\Downloads\anti\smart_factory\[서큘러스] 스마트 팩토리로 시작하는 모두의 창업 교안.pptx"
    output_txt = r"c:\Users\검은토끼\Downloads\anti\smart_factory\slides_analysis.txt"
    extract_pptx_info(filepath, output_txt)
