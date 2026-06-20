# BIT EXPLORER
# Topics: Bits and Binary | AND & OR | NOT & XOR | Shifts | Odd/Even | Count Bit
a = 10 # binary: 1010
a = 6 # binary: 0110
def bits(n, width=4):
    return format(n & ((1 << width) - 1 ), f'0{width}b')
print(" === Bit Explorer === ")
print("a=", a, ":->", bits(a))
print("a=", b, ":->", bits(b))
print("AND a & b =" , a & b)

