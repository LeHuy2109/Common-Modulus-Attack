# tấn công đạt được mục đích 2: Tấn công trong trường hợp hai 
# khóa công khai là các số nguyên tố cùng nhau

from config import N
from Crypto.Util.number import inverse, GCD

def number_to_text(number):
    byte_length = (number.bit_length() + 7) // 8
    text_bytes = number.to_bytes(byte_length, byteorder='big')
    return text_bytes.decode('utf-8')

def attack():
    try:
        with open("capture.txt", "r") as f:
            captures = []
            for line in f:
                if line.strip():
                    e_str, c_str = line.split("-")
                    captures.append((int(e_str.strip()), int(c_str.strip())))
    except FileNotFoundError as e:
        print(e)
        return

    # Lọc tìm cặp nguyên tố cùng nhau
    pair_found = False
    for i in range(len(captures)):
        for j in range(i+1, len(captures)):
            e1, c1 = captures[i]
            e2, c2 = captures[j]
            if GCD(e1, e2) == 1:
                pair_found = True
                break
        if pair_found:
            break
            
    if not pair_found:
        print("Không có 2 khóa e nào nguyên tố cùng nhau trong capture.txt.")
        return
        
    print("Cặp khóa nguyên tố cùng nhau:")
    print("e1 = " + str(e1))   
    print()
    print("e2 = " + str(e2))
    print()
    print("Bản mã tương ứng:")
    print("c1 = " + str(c1))
    print()
    print("c2 = " + str(c2))

    # Bước 1
    r1 = inverse(e1, e2)

    # Bước 2
    r2 = (r1 * e1 - 1) // e2

    # Bước 3
    term1 = pow(c1, r1, N)
    c2_pow_r2 = pow(c2, r2, N)
    term2 = inverse(c2_pow_r2, N)
    
    M = (term1 * term2) % N
    print("M = " + str(M))
    
    # Chuyển từ số sang văn bản
    try:
        plaintext = number_to_text(M)
        print("Plaintext: " + plaintext)
    except (UnicodeDecodeError, OverflowError):
        print("Error")

if __name__ == "__main__":
    attack()
