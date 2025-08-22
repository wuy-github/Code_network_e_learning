# 05_enable_fast_open.py


import socket
import sys

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 8085
TFO_QUEUE_LEN = 5 

def run_tfo_server():
    """Server được cấu hình để hỗ trợ TCP Fast Open."""
    if not hasattr(socket, 'TCP_FASTOPEN'):
        print("[Server] TCP_FASTOPEN không được hỗ trợ trên hệ điều hành này.")
        return

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_TCP, socket.TCP_FASTOPEN, TFO_QUEUE_LEN)
        s.bind((SERVER_HOST, SERVER_PORT))
        s.listen(1)
        print(f"--- [Server] TFO đã bật. Đang lắng nghe trên {SERVER_HOST}:{SERVER_PORT} ---")
        
        conn, addr = s.accept()
        with conn:
            print(f"[Server] Kết nối từ {addr}")
            data = conn.recv(1024)
            print(f"[Server] Đã nhận dữ liệu TFO: {data.decode()}")

def client_with_fast_open():
    """Client sử dụng TFO để gửi dữ liệu trong lần bắt tay đầu tiên."""
    if not hasattr(socket, 'MSG_FASTOPEN'):
        print("[Client] MSG_FASTOPEN không được hỗ trợ trên hệ điều hành này.")
        return

    try:
        # Tạo socket
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Dữ liệu cần gửi
        message = b'Hello via TFO!'
        

        print("[Client] Đang gửi dữ liệu bằng TCP Fast Open...")
        try:
            client_socket.sendto(message, (socket.MSG_FASTOPEN), (SERVER_HOST, SERVER_PORT))
            print("[Client] Dữ liệu TFO đã được gửi.")
        except socket.error as e:
          
            print(f"[Client] Không thể TFO (có thể là lần kết nối đầu tiên): {e}")
            print("[Client] Thử kết nối thông thường...")
            client_socket.connect((SERVER_HOST, SERVER_PORT))
            client_socket.sendall(message)
        
    except socket.error as e:
        print(f"[Client] Lỗi socket: {e}")
    finally:
        if 'client_socket' in locals():
            client_socket.close()
            print("[Client] Đã đóng kết nối.")

if __name__ == "__main__":
    import threading
    import time

    server_thread = threading.Thread(target=run_tfo_server)
    server_thread.daemon = True
    server_thread.start()
    time.sleep(1)

    client_with_fast_open()