# 04_set_congestion_control.py
import socket
import sys

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 8084

def run_test_server():
    """Server để nhận kết nối."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((SERVER_HOST, SERVER_PORT))
        s.listen(1)
        print(f"--- [Server] Đang lắng nghe trên {SERVER_HOST}:{SERVER_PORT} ---")
        conn, addr = s.accept()
        with conn:
            print(f"[Server] Kết nối từ {addr}")
            conn.recv(1024)

def set_congestion_control_algorithm(algo='bbr'):
    """Tạo client và thay đổi thuật toán kiểm soát tắc nghẽn."""
    
    if not hasattr(socket, 'TCP_CONGESTION'):
        print("Lỗi: Tùy chọn socket.TCP_CONGESTION không được hỗ trợ trên hệ điều hành này.")
        sys.exit(1)
        
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        default_algo = client_socket.getsockopt(socket.IPPROTO_TCP, socket.TCP_CONGESTION, 16).decode()
        print(f"[Client] Thuật toán kiểm soát tắc nghẽn mặc định: {default_algo.strip()}")
        
        try:
            client_socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_CONGESTION, algo.encode())
            new_algo = client_socket.getsockopt(socket.IPPROTO_TCP, socket.TCP_CONGESTION, 16).decode()
            print(f"[Client] Đã đặt thành công thuật toán thành: {new_algo.strip()}")
        except socket.error as e:
            print(f"[Client] Lỗi khi đặt thuật toán: {e}")
            print("[Client] Hãy chắc chắn bạn đang chạy với quyền root (sudo) và kernel hỗ trợ thuật toán này.")
            return

        # Kết nối đến server
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        print("[Client] Đã kết nối đến server.")
        client_socket.send(b"Test message")
        
    except PermissionError:
        print("[Client] Lỗi quyền. Vui lòng chạy script này với 'sudo python3 ...'")
    except socket.error as e:
        print(f"[Client] Lỗi socket: {e}")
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
    
    set_congestion_control_algorithm('bbr')