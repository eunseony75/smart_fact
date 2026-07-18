import os
import sys
from pptx import Presentation

filepath = r"c:\Users\검은토끼\Downloads\anti\smart_factory\[서큘러스] 스마트 팩토리로 시작하는 모두의 창업 교안.pptx"
prs = Presentation(filepath)

output_txt = r"c:\Users\검은토끼\Downloads\anti\smart_factory\slide_titles.txt"

with open(output_txt, 'w', encoding='utf-8') as f:
    f.write(f"Total slides: {len(prs.slides)}\n")
    for idx, slide in enumerate(prs.slides):
        title = ""
        if slide.shapes.title:
            title = slide.shapes.title.text
        else:
            # Try to find first text shape as title
            for shape in slide.shapes:
                if hasattr(shape, "text") and shape.text and len(shape.text.strip()) > 0:
                    title = shape.text.strip().replace('\n', ' ')[:50]
                    break
        f.write(f"Slide {idx + 1:3d}: {title}\n")

print(f"Titles written to {output_txt}")
