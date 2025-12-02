def hamming_code_encoding(data):
    p1 = data[0] ^ data[1] ^ data[3]
    p2 = data[0] ^ data[2] ^ data[3]
    p4 = data[1] ^ data[2] ^ data[3]

    codeword = [p1, p2, data[0], p4, data[1], data[2], data[3]]

    return codeword

def hamming_code_decoding(received_codeword):
    p1 = received_codeword[0]
    p2 = received_codeword[1]
    p4 = received_codeword[3]

    s1 = received_codeword[0] ^ received_codeword[2] ^ received_codeword[4] ^ received_codeword[6]
    s2 = received_codeword[1] ^ received_codeword[2] ^ received_codeword[5] ^ received_codeword[6]
    s4 = received_codeword[3] ^ received_codeword[4] ^ received_codeword[5] ^ received_codeword[6]

    error_position = s1 + s2 * 2 + s4 * 4

    if error_position != 0:
        received_codeword[error_position - 1] ^= 1

    corrected_data = [received_codeword[2], received_codeword[4], received_codeword[5], received_codeword[6]]

    return corrected_data 


data_to_send = [1, 0, 1, 1]
codeword_to_send = hamming_code_encoding(data_to_send)
print("Original Codeword:", codeword_to_send)

codeword_received = codeword_to_send.copy()
codeword_received[2] ^= 1
print("Received Codeword:", codeword_received)

corrected_data = hamming_code_decoding(codeword_received)
print("Corrected Data:", corrected_data)
