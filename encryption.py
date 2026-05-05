from config import N

def text_to_number(text):
    text_bytes = text.encode('utf-8')
    return int.from_bytes(text_bytes, byteorder='big')

PLAINTEXT = "Confidential: We have just discovered a 15% surge in internal asset value just 10 minutes before an emergency board meeting."

def encrypt_session():
    M = text_to_number(PLAINTEXT)
    
    while True:
        # Nhập khóa công khai e
        user_input = input("public key: ").strip()
        e = int(user_input)

        # Thực hiện mã hóa: C = M^e mod N
        C = pow(M, e, N)
        
        # Ghi kết quả vào file capture.txt để giả lập việc bắt gói tin
        with open("capture.txt", "a") as f:
            f.write(f"{e} - {C}\n")        
        print("Ciphertext: " + str(C))
        
if __name__ == "__main__":
    encrypt_session()