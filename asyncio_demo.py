import time
import requests
import asyncio
import aiohttp

def tai_trang_dong_bo(url):
    print(f"Bắt đầu tải trang đồng bộ: {url}")
    start_time = time.time()
    response = requests.get(url)
    end_time = time.time()
    print(f"Đã tải xong trang {url}. Thời gian: {end_time - start_time:.2f} giây")
    return response.content

def main_dong_bo():
    urls = ["https://httpbin.org/delay/2", "https://httpbin.org/delay/3", "https://httpbin.org/delay/1"]
    start_all = time.time()
    for url in urls:
        tai_trang_dong_bo(url)
    end_all = time.time()
    print(f"\nTổng thời gian hoàn thành (Đồng bộ): {end_all - start_all:.2f} giây")
    
async def tai_trang_bat_dong_bo(session, url):
    print(f"Bắt đầu tải trang bất đồng bộ: {url}")
    start_time = time.time()
    async with session.get(url) as response:
        content = await response.text()
    end_time = time.time()
    print(f"Đã tải xong trang {url}. Thời gian: {end_time - start_time:.2f} giây")
    return content

async def main_bat_dong_bo():
    urls = ["https://httpbin.org/delay/2", "https://httpbin.org/delay/3", "https://httpbin.org/delay/1"]
    start_all = time.time()
    
    async with aiohttp.ClientSession() as session:
        tasks = []
        for url in urls:
            task = asyncio.create_task(tai_trang_bat_dong_bo(session, url))
            tasks.append(task)
        
        await asyncio.gather(*tasks)

    end_all = time.time()
    print(f"\nTổng thời gian hoàn thành (Bất đồng bộ): {end_all - start_all:.2f} giây")



# Chạy mô phỏng đồng bộ
if __name__ == "__main__":
    print(f'-------------Đặng Quốc Huy - 2251120156-------------- ')
    main_dong_bo()
    asyncio.run(main_bat_dong_bo())
    

