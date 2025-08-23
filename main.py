# main.py

import asyncio
import httpx
from bs4 import BeautifulSoup
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Async Web Scraper")
templates = Jinja2Templates(directory="templates")

# Hàm cào chi tiết 1 bài báo (giữ nguyên, không đổi)
async def scrape_vnexpress_article(client: httpx.AsyncClient, url: str):
    try:
        response = await client.get(url, timeout=10.0, follow_redirects=True)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        title = soup.select_one("h1.title-detail")
        content_body = soup.select_one("article.fck_detail")
        if content_body:
            for unwanted_tag in content_body.select("div.video-player, div.adv-micro, table, aside"):
                unwanted_tag.decompose()
            for img_tag in content_body.select('img[data-src]'):
                img_tag['src'] = img_tag['data-src']
                del img_tag['data-src']
                if 'srcset' in img_tag.attrs:
                    del img_tag['srcset']
        return {
            "title": title.get_text(strip=True) if title else "Không có tiêu đề",
            "link": url,
            "content": str(content_body) if content_body else "<p>Không thể tải nội dung.</p>",
            "source": "VnExpress"
        }
    except Exception as e:
        print(f"Lỗi khi cào chi tiết {url}: {e}")
        return None

# THAY ĐỔI: Hàm scrape_vnexpress giờ sẽ nhận tham số 'page'
async def scrape_vnexpress(client: httpx.AsyncClient, page: int):
    """Lấy link từ trang chính theo số trang, sau đó cào chi tiết."""
    
    # THAY ĐỔI: Xây dựng URL dựa trên số trang
    if page == 1:
        list_url = "https://vnexpress.net/tin-tuc-24h"
    else:
        list_url = f"https://vnexpress.net/tin-tuc-24h-p{page}"
    
    print(f"Đang cào trang: {list_url}")
    try:
        response = await client.get(list_url, timeout=10.0)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Lấy link của các bài báo trên trang hiện tại
        article_links = [
            item['href'] for item in soup.select("h3.title-news a")[:10] 
        ]
        
        tasks = [scrape_vnexpress_article(client, link) for link in article_links]
        results = await asyncio.gather(*tasks)
        return [res for res in results if res]
    except Exception as e:
        print(f"Lỗi khi cào danh sách VnExpress trang {page}: {e}")
        return []

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# THAY ĐỔI: API /scrape giờ sẽ nhận một query parameter 'page'
@app.get("/scrape", response_class=JSONResponse)
async def scrape_articles(page: int = 1): # Mặc định là trang 1
    """Cào dữ liệu từ nhiều trang theo số trang được cung cấp."""
    async with httpx.AsyncClient() as client:
        # Chỉ chạy VnExpress để demo
        results = await scrape_vnexpress(client, page)

    return {"articles": results}