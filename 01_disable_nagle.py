# 01_disable_nagle.py
import socket


SERVER_HOST = '127.0.0.1'
SERVER_PORT = 8081

def run_test_server():
    """Một server đơn giản để lắng nghe kết nối."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((SERVER_HOST, SERVER_PORT))
        server_socket.listen(1)
        print(f"--- [Server] Đang lắng nghe trên {SERVER_HOST}:{SERVER_PORT} ---")
        conn, addr = server_socket.accept()
        with conn:
            print(f"[Server] Đã kết nối bởi {addr}")
            data = conn.recv(1024)
            print(f"[Server] Đã nhận: {data.decode()}")
            conn.sendall(b"Server received your message.")

def create_client_with_nagle_disabled():
    """Tạo một client và tắt thuật toán Nagle."""
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        print("[Client] Socket được tạo.")
        
       
        client_socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        
        nagle_status = client_socket.getsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY)
        print(f"[Client] Trạng thái TCP_NODELAY (1=Tắt Nagle): {nagle_status}")
        
        print(f"[Client] Đang kết nối đến {SERVER_HOST}:{SERVER_PORT}...")
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        
        message = b"Message from a low-latency client!"
        client_socket.sendall(message)
        print(f"[Client] Đã gửi: {message.decode()}")
        
        response = client_socket.recv(1024)
        print(f"[Client] Phản hồi từ server: {response.decode()}")
        
    except socket.error as e:
        print(f"[Client] Lỗi socket: {e}")
    finally:
        if 'client_socket' in locals():
            client_socket.close()
            print("[Client] Đã đóng kết nối.")

if __name__ == "__main__":
    import threading
    server_thread = threading.Thread(target=run_test_server)
    server_thread.daemon = True
    server_thread.start()
    
    import time
    time.sleep(1)
    
    # Chạy client
    create_client_with_nagle_disabled()