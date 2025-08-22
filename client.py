import socket
import time
import pickle
import itertools

HOST = '127.0.0.1'
PORT = 65432
TIMEOUT = 0.5 
RETRY_LIMIT = 3 

all_messages = [f"Message_{i}" for i in range(10)]


PACKET_BATCH_SIZE = 3 

def create_batched_packets(messages, batch_size):
    """Chia danh sách message thành các lô (batch) để gửi."""
    packets = []
    seq_num_generator = itertools.count() 
    
    for i in range(0, len(messages), batch_size):
        batch = messages[i:i + batch_size]
        packet = (next(seq_num_generator), batch)
        packets.append(packet)
    return packets

# --- Client ---
def main():
    packets_to_send = create_batched_packets(all_messages, PACKET_BATCH_SIZE)
    print(f"✉️  Đã gộp {len(all_messages)} tin nhắn thành {len(packets_to_send)} gói tin.")
    
    unacked_packets = list(packets_to_send) 

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.settimeout(TIMEOUT)

        while unacked_packets:
            for seq_num, payload in unacked_packets:
                print(f"\n🚀 Đang gửi gói #{seq_num} chứa: {payload}")
                serialized_packet = pickle.dumps((seq_num, payload))
                s.sendto(serialized_packet, (HOST, PORT))


            start_time = time.time()
            while time.time() - start_time < TIMEOUT:
                try:
                    ack_data, _ = s.recvfrom(1024)
                    acked_seq_num = pickle.loads(ack_data)
                    print(f"🎉 Nhận được ACK cho gói #{acked_seq_num}!")

                    # Xóa gói đã được ACK khỏi danh sách cần gửi lại
                    unacked_packets = [p for p in unacked_packets if p[0] != acked_seq_num]

                except socket.timeout:
                    # Hết thời gian chờ, không có ACK nào nữa
                    break
                except Exception as e:
                    print(f"Lỗi khi nhận ACK: {e}")

            if unacked_packets:
                print("\n⚠️  Các gói sau chưa được ACK, chuẩn bị gửi lại:")
                for seq_num, _ in unacked_packets:
                    print(f"  - Gói #{seq_num}")
                time.sleep(1) # Chờ một chút trước khi gửi lại

        print("\n✨ Tất cả các gói đã được server xác nhận. Hoàn tất!")


if __name__ == "__main__":
    main()