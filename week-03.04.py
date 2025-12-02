# Simple CRC-like Error Detection (concept demo)

def xor(a, b):
    return ''.join('0' if x == y else '1' for x, y in zip(a, b))

def simple_crc(data, key="1101"):
    n = len(key)
    appended = data + "0" * (n - 1)
    temp = appended

    for i in range(len(data)):
        if temp[i] == "1":
            temp = temp[:i] + xor(temp[i:i+n], key) + temp[i+n:]
    return temp[-(n-1):]

data = "110100111"
crc = simple_crc(data)

print("Data:", data)
print("CRC :", crc)
