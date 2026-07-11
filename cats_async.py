import asyncio
import time
from pathlib import Path

import requests
import aiohttp

CAT_API_URL = "https://cataas.com/cat"  # URL для скачивания случайного изображения кота

async def download_cat(index: int, folder: Path, session: aiohttp.ClientSession):
    async with session.get(CAT_API_URL) as response:
        if response.status == 200:
            filename = folder / f"cat_{index}.jpg"

            data = await response.read()
            with open(filename, "wb") as f:
                f.write(data)
            print(f" cat_{index}.jpg сохранен")
        else:
            print(f"Ошибка при скачивании {index}")

async def main():
    folder = Path("cats_async")
    folder.mkdir(exist_ok=True)

    total = 20

    start = time.time()

    async with aiohttp.ClientSession() as session:
        tasks = [download_cat(i, folder, session) for i in range(1, total + 1)]
        await asyncio.gather(*tasks)

    for i in range(1, total + 1):
        download_cat(i, folder)
        

    elapsed = time.time() - start
    print(f"Скачивание завершено за {elapsed:.2f} секунд")


if __name__ == "__main__":
    asyncio.run(main())