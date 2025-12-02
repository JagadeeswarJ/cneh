def character_count_framing(data_list):
    frames = []
    for d in data_list:
        frames.append(str(len(d)) + d)
    return frames




def character_stuffing(data_list, flag='F', esc='E'):
    frames = []
    for d in data_list:
        stuffed = d.replace(esc, esc + esc).replace(flag , esc  + flag)
        frames.append(flag + stuffed + flag)
    return frames

def bit_stuffing(data_list, flag='01111110'):
    frames = []
    for d in data_list:
        stuffed = ''
        count = 0
        for bit in d:
            stuffed += bit
            if bit == '1':
                count += 1
                if count == 5:
                    stuffed += '0'
                    count = 0
            else:
                count = 0
        frames.append(flag + stuffed + flag)
    return frames

# Example usage:
data = ['HELLO', 'WORLFD','HI']
bit_data = ['011111101111110', '1111101111']

# character cnt framing
print("Character Count Framing:")
print(character_count_framing(data))
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
print("\nCharacter Stuffing:")
print(character_stuffing(data))

# character cnt framing
print("\nBit Stuffing:")
print(bit_stuffing(bit_data))
