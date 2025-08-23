## Giới thiệu dự án

Thư mục này chứa dự án **simple-scraper** - một ứng dụng web dùng để cào dữ liệu bài viết từ hai trang báo lớn là **Tuổi Trẻ** và **VNExpress**. Dữ liệu được hiển thị trên giao diện web với cơ chế **lazy loading** (sử dụng LazyColumn) giúp tải dữ liệu hiệu quả, tránh quá tải và crash ứng dụng.

## Hướng dẫn cài đặt

1. Cài đặt các thư viện cần thiết từ file `requirements.txt`:
   ```
   pip install -r requirements.txt
   ```
2. Khởi chạy ứng dụng bằng lệnh:
   ```
   python -m uvicorn main:app --reload
   ```

## Tính năng chính

- Cào dữ liệu bài viết từ Tuổi Trẻ và VNExpress.
- Hiển thị dữ liệu dạng danh sách với lazy loading.
- Giao diện đơn giản, dễ sử dụng.

## Công nghệ sử dụng

- Python
- FastAPI
- Uvicorn
- Các thư viện hỗ trợ scraping và hiển thị

## Cách hoạt động

- Khi người dùng truy cập giao diện web, ứng dụng sẽ gửi yêu cầu đến các trang báo để lấy dữ liệu bài viết.
- Dữ liệu được xử lý và trả về dưới dạng danh sách.
- Giao diện sử dụng **LazyColumn** để hiển thị danh sách bài viết, giúp tải dữ liệu từng phần, tránh quá tải và crash ứng dụng khi có quá nhiều dữ liệu.
