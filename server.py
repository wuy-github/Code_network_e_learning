import socket
import random
import pickle

HOST = '127.0.0.1'
PORT = 65432
MAX_BUFFER_SIZE = 1024

# --- Cấu hình mô phỏng ---
PACKET_LOSS_RATE = 0.3 

# --- Server ---
def main():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.bind((HOST, PORT))
        print(f"✅ Server đang lắng nghe tại {HOST}:{PORT}")

        received_messages = set() # Dùng set để lưu các message đã nhận, tránh trùng lặp

        while True:
            try:
                # Nhận dữ liệu từ client
                data, addr = s.recvfrom(MAX_BUFFER_SIZE)
                if not data:
                    continue

                # --- Mô phỏng mất gói ACK ---
                if random.random() < PACKET_LOSS_RATE:
                    print(f"💥 ACK cho client bị 'mất' (mô phỏng).")
                    continue # Không gửi ACK

                # Giải nén gói tin (sử dụng pickle để đơn giản hóa)
                # Gói tin có cấu trúc: (sequence_number, list_of_messages)
                seq_num, messages = pickle.loads(data)
                print(f"\n📬 Nhận được gói tin #{seq_num} từ {addr}")
                
                # Xử lý các thông điệp bên trong
                for msg in messages:
                    if msg not in received_messages:
                        print(f"  -> Đã xử lý thông điệp: '{msg}'")
                        received_messages.add(msg)
                    else:
                        print(f"  -> Thông điệp trùng lặp (do gửi lại): '{msg}'")

                # Gửi ACK (Acknowledgement) cho client
                # ACK chứa sequence number của gói tin đã nhận
                ack_packet = pickle.dumps(seq_num)
                s.sendto(ack_packet, addr)
                print(f"✔️ Đã gửi ACK cho gói #{seq_num}")

            except Exception as e:
                print(f"Lỗi: {e}")
                break

if __name__ == "__main__":
    main()