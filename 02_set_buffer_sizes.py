# 02_set_buffer_sizes.py
import socket

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 8082

def run_test_server():
    """Server lắng nghe và nhận dữ liệu."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((SERVER_HOST, SERVER_PORT))
        s.listen(1)
        print(f"--- [Server] Đang lắng nghe trên {SERVER_HOST}:{SERVER_PORT} ---")
        conn, addr = s.accept()
        with conn:
            print(f"[Server] Kết nối từ {addr}")
            data = conn.recv(1024) 
            print("[Server] Đã nhận dữ liệu.")

def create_client_with_custom_buffers():
    """Tạo client và tùy chỉnh kích thước bộ đệm."""
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        
        default_send_buf = client_socket.getsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF)
        default_recv_buf = client_socket.getsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF)
        print(f"[Client] Kích thước bộ đệm gửi mặc định: {default_send_buf} bytes")
        print(f"[Client] Kích thước bộ đệm nhận mặc định: {default_recv_buf} bytes")
        
      
        new_size = 262144
        client_socket.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, new_size)
        client_socket.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, new_size)

       
        final_send_buf = client_socket.getsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF)
        final_recv_buf = client_socket.getsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF)
        print(f"[Client] Kích thước bộ đệm gửi mới: {final_send_buf} bytes")
        print(f"[Client] Kích thước bộ đệm nhận mới: {final_recv_buf} bytes")
        
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        print("[Client] Đã kết nối. Đang gửi dữ liệu...")
        client_socket.sendall(b'X' * 1024) 
        
    except socket.error as e:
        print(f"[Client] Lỗi socket: {e}")
    finally:
        if 'client_socket' in locals():
            client_socket.close()
            print("[Client] Đã đóng kết nối.")

if __name__ == "__main__":
    import threading
    import time
    
    server_thread = threading.Thread(target=run_test_server)
    server_thread.daemon = True
    server_thread.start()
    time.sleep(1)
    
    create_client_with_custom_buffers()