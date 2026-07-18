import os
import shutil

original_file = r"c:\Users\검은토끼\Downloads\anti\smart_factory\[서큘러스] 스마트 팩토리로 시작하는 모두의 창업 교안.pptx"
backup_file = r"c:\Users\검은토끼\Downloads\anti\smart_factory\[서큘러스] 스마트 팩토리로 시작하는 모두의 창업 교안_Backup.pptx"

if os.path.exists(backup_file):
    shutil.copy2(backup_file, original_file)
    print("Successfully restored the original presentation file from backup.")
else:
    print("Backup file not found. Please verify the path.")
