Lập trình bất đồng bộ (asynchronous programming) là một mô hình lập trình cho phép các tác vụ chạy song song mà không cần chờ tác vụ trước đó hoàn thành. Thay vì phải đợi một tác vụ chậm (ví dụ: truy cập cơ sở dữ liệu, gọi API, đọc/ghi file) hoàn thành rồi mới thực hiện tác vụ tiếp theo, chương trình có thể bắt đầu các tác vụ khác và quay lại xử lý kết quả của tác vụ chậm sau.

Mô hình này giúp cải thiện hiệu suất, giảm thời gian phản hồi, và tận dụng tối đa tài nguyên hệ thống, đặc biệt là khi xử lý nhiều tác vụ I/O (input/output) cùng lúc.

Chạy chương trình bằng cách:
B1 pip install requirements.txt
B2 python asyncio_demo.py 

Demo kết quả ở hình ảnh kèm trong founder này