# 03_enable_keepalive.py
import socket

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 8083

def run_test_server():
    """Server chờ kết nối và giữ nó mở."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((SERVER_HOST, SERVER_PORT))
        s.listen(1)
        print(f"--- [Server] Đang lắng nghe trên {SERVER_HOST}:{SERVER_PORT} ---")
        conn, addr = s.accept()
        with conn:
            print(f"[Server] Kết nối từ {addr}. Giữ kết nối mở...")
            try:
                while True:
                    import time
                    time.sleep(10)
            except KeyboardInterrupt:
                print("[Server] Đang đóng.")
            except Exception:
                print("[Server] Kết nối đã bị đóng bởi client.")

def create_client_with_keepalive():
    """Tạo client và bật TCP Keep-Alive."""
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        client_socket.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
        print("[Client] Đã bật TCP Keep-Alive (SO_KEEPALIVE).")

        if hasattr(socket, 'TCP_KEEPIDLE') and hasattr(socket, 'TCP_KEEPINTVL') and hasattr(socket, 'TCP_KEEPCNT'):
            client_socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPIDLE, 30)
            print("[Client] Đặt TCP_KEEPIDLE thành 30 giây.")
            
            client_socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPINTVL, 10)
            print("[Client] Đặt TCP_KEEPINTVL thành 10 giây.")
            
            client_socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPCNT, 5)
            print("[Client] Đặt TCP_KEEPCNT thành 5 lần thử.")

        client_socket.connect((SERVER_HOST, SERVER_PORT))
        print("[Client] Đã kết nối. Giữ kết nối mở...")
        print("[Client] Bây giờ bạn có thể thử ngắt kết nối mạng hoặc tắt server để xem hiệu ứng của Keep-Alive.")
        
        # Giữ client chạy để quan sát
        while True:
             import time
             time.sleep(1)

    except socket.error as e:
        print(f"[Client] Lỗi socket: {e}. Kết nối có thể đã bị đóng.")
    except KeyboardInterrupt:
        print("\n[Client] Đang đóng client...")
    finally:
        if 'client_socket' in locals():
            client_socket.close()

if __name__ == "__main__":
    import threading
    import time
    
    server_thread = threading.Thread(target=run_test_server)
    server_thread.daemon = True
    server_thread.start()
    time.sleep(1)
    
    create_client_with_keepalive()