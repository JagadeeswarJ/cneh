# Sliding Window Flow Control

packets = ["P1", "P2", "P3", "P4", "P5"]
window_size = 3

for i in range(0, len(packets), window_size):
    window = packets[i:i + window_size]
    print(f"Sender Window → {window}")
    print("Receiver: ACK for all packets in window\n")
