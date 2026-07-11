from pathlib import Path
import requests, time


CAT_API_URL = "https://cataas.com/cat"  # URL для скачивания случайного изображения кота

def download_cat(index: int, folder: Path):
    response = requests.get(CAT_API_URL)
    if response.status_code == 200:
        filename = folder / f"cat_{index}.jpg"
        with open(filename, "wb") as f:
            f.write(response.content)
    else:
        print(f"Ошибка при скачивании {index}")
        return

response = requests.get(CAT_API_URL)

folder = Path("cats_sync")
folder.mkdir(exist_ok=True)

total = 20

start = time.time()

for i in range(1, total + 1):
    download_cat(i, folder)
    print(f"Скачано {i}/{total} котиков")

elapsed = time.time() - start
print(f"Скачивание завершено за {elapsed:.2f} секунд")