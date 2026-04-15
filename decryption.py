from config import N

def number_to_text(number):
    byte_length = (number.bit_length() + 7) // 8
    text_bytes = number.to_bytes(byte_length, byteorder='big')
    return text_bytes.decode('utf-8')

def decrypt():
    try:
        C = int(input("Ciphertext: "))
        d = int(input("private key: "))
    except ValueError:
        print("Error")
        return

    M = pow(C, d, N)
    print("Decrypt: M = C^d mod N = " + str(M))
    
    try:
        plaintext = number_to_text(M)
        print("Plaintext: " + plaintext)
    except (UnicodeDecodeError, OverflowError):
        print("Plaintext (num): " + str(M))

if __name__ == "__main__":
    decrypt()
