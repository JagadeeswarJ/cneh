# Parity Bit Error Detection

def add_parity(data):
    ones = data.count("1")
    parity = "0" if ones % 2 == 0 else "1"
    return data + parity

def check_parity(received):
    data = received[:-1]
    parity = received[-1]
    expected = "0" if data.count("1") % 2 == 0 else "1"
    return parity == expected

msg = "10101"
encoded = add_parity(msg)
print("Encoded:", encoded)

print("Is received correct?", check_parity(encoded))
