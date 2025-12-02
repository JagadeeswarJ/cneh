def crc12(data):
    poly = "1100000001111"
    data = data + '0' * (len(poly) - 1)
    data = list(data)
    poly = list(poly)
    for i in range(len(data) - len(poly) + 1):
        if data[i] == '1':
            for j in range(len(poly)):
                data[i + j] = str(int(data[i + j] != poly[j]))
    remainder = ''.join(data[-(len(poly) - 1):])
    return remainder

data = "1101011011"
print("CRC-12 remainder:", crc12(data))



def crc16(data):
    poly = "11000000000000101"
    data = data + '0' * (len(poly) - 1)
    data = list(data)
    poly = list(poly)
    for i in range(len(data) - len(poly) + 1):
        if data[i] == '1':
            for j in range(len(poly)):
                data[i + j] = str(int(data[i + j] != poly[j]))
    remainder = ''.join(data[-(len(poly) - 1):])
    return remainder

data = "1101011011"
print("CRC-16 remainder:", crc16(data))



def crc_ccitt(data):
    poly = "10001000000100001"
    data = data + '0' * (len(poly) - 1)
    data = list(data)
    poly = list(poly)
    for i in range(len(data) - len(poly) + 1):
        if data[i] == '1':
            for j in range(len(poly)):
                data[i + j] = str(int(data[i + j] != poly[j]))
    remainder = ''.join(data[-(len(poly) - 1):])
    return remainder

data = "1101011011"
print("CRC-CCITT remainder:", crc_ccitt(data))


def testcrc12(data):
    poly = "1100000001111"
    data = data + '0'*(len(poly) - 1)
    data = list(data)
    poly = list(poly)
    for i in range(len(data) - len(poly) +1 ):
        if data[i] == '1':
            for j in range(len(poly)):
                data[i+j] = str(int(data[i+j]!=poly[j]))
    return ''.join(data[-len(poly)-1:])    
    # return ''.join(data)    
    
    
data = "1101011011"
print("CRC-12 remainder:", testcrc12(data))



def crc12Test(data):
    poly = '1100000001111'
    data = data + '0'*(len(poly)-1)
    data = list(data)
    poly = list(poly)
    for i in range(len(data) - len(poly) +1):
        if(data[i]=='1'):
            for j in range(len(poly)):
                data[i+j] = str(int(data[i+j]!=poly[j]))
    remindmer = ''.join(data[(-(len(poly)-1)):])
    return remindmer

print(crc12Test("1101011011"))
# crc12 12,11,3,2,1,0 - one in bit positions
# crc16 16,15,2,0
# crc-itt 16,12,5,0