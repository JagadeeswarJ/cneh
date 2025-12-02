def fletcher_checksum(data):
    sum1 = 0
    sum2 = 0

    for byte in data:
        sum1 = (sum1 + byte) % 255
        sum2 = (sum2 + sum1) % 255

    checksum = (sum1 << 8) | sum2

    return checksum 

data_to_send = [0x01, 0x02, 0x03, 0x04, 0x05]
checksum_to_send = fletcher_checksum(data_to_send)
print("Original Data:", data_to_send)
print("Checksum:", checksum_to_send)

data_received = data_to_send.copy()
data_received[2] = 0x0A
print("Received Data (with error):", data_received)

received_checksum = fletcher_checksum(data_received)
print("Received Checksum:", received_checksum)

if received_checksum == checksum_to_send:
    print("Data integrity verified.")
else:
    print("Data integrity compromised.")
