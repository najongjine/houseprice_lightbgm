import kagglehub
import shutil
import os

# 1. 다운로드 (자동으로 캐시 폴더에 저장됨)
dataset_slug = "anassarfraz13/housing-dataset-info-about-houses"
download_path = kagglehub.dataset_download(dataset_slug)

# 2. 원하는 목표 경로 설정
# 현재 스크립트가 실행되는 폴더의 하위 폴더 'dataset'에 저장합니다.
destination_dir = os.path.join(os.getcwd(), "dataset") 
# 또는 그냥 "./dataset"으로 지정해도 됩니다.

# 3. 목표 폴더가 없으면 생성
os.makedirs(destination_dir, exist_ok=True) 

# 4. 파일을 목표 경로로 이동
# shutil.move(원본, 목적지)
# 주의: kagglehub는 데이터셋 이름으로 된 폴더 통째로 다운로드합니다.
# 다운로드 폴더 안의 내용물을 목표 폴더로 복사합니다.

# 다운로드된 폴더 내의 모든 파일 목록을 가져옵니다.
for filename in os.listdir(download_path):
    source = os.path.join(download_path, filename)
    destination = os.path.join(destination_dir, filename)
    
    # 파일을 이동(또는 복사 후 삭제)합니다.
    shutil.move(source, destination)

print(f"데이터셋 파일이 다음 위치로 이동되었습니다: {destination_dir}")

# 이제 download_path가 비어 있으므로, 원본 캐시 폴더를 삭제할 수도 있습니다.
# os.rmdir(download_path)