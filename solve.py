import struct

with open('gacha_vm', 'rb') as f:
    data = f.read()

bytecode = data[0x3060:]
xor_key = 999999 % 256  # = 63

flag_chars = []
i = 0
while True:
    off = i * 12
    op, a1, a2 = struct.unpack_from('<iii', bytecode, off)
    if op == 0x63: break
    if op == 0x40:
        flag_chars.append(chr(a1 ^ xor_key))
    i += 1

print(''.join(flag_chars))
