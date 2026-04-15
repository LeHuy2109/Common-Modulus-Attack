# RSA Common Modulus Attack Simulation

Repository mô phỏng lỗ hổng bảo mật khi dùng chung Modulo $N$ trong hệ mật RSA, dựa trên tài liệu "Bài giảng Mật mã học cơ sở".

##  Các thành phần

- `config.py`: Quản lý cấu hình hệ thống, sinh số nguyên tố 1024-bit và lưu trữ Modulo $N$ dùng chung vào `sys_config.json`.
- `user.py`: Mô phỏng người dùng đăng ký. Sinh cặp khóa $(e, d)$ và lưu khóa công khai vào `public_key.txt`.
- `sender.py`: Chương trình gửi thông điệp. Chuyển văn bản thành số, mã hóa và ghi lại bản mã vào `capture.txt`.
- `decryption.py`: Chương trình dành cho người nhận hợp lệ để giải mã thông điệp bằng khóa bí mật cá nhân.
- `prk_recovery.py`: **Tấn công 1** - Tìm khóa bí mật của người khác khi biết khóa của mình và khóa công khai của họ.
- `common_modulus.py`: **Tấn công 2** - Tìm lại bản rõ khi bắt được 2 bản mã của cùng một thông điệp gửi tới 2 người dùng khác nhau.

## Hướng dẫn sử dụng

### 1. Khởi tạo và Đăng ký người dùng
Chạy `user.py` một vài lần để tạo danh sách người dùng trong hệ thống. Mỗi lần chạy, một cặp khóa mới sẽ được sinh ra trên cùng một Modulo $N$.
```bash
python user.py
```
*Lưu ý: Khóa công khai sẽ được lưu vào `public_key.txt`, khóa bí mật sẽ hiển thị trên màn hình.*

### 2. Gửi thông điệp
Chạy `sender.py` để gửi thông điệp (mặc định là một văn bản trong code). Chương trình sẽ yêu cầu nhập khóa công khai của người nhận.
```bash
python sender.py
```
Sau khi chạy, bản mã $C$ sẽ được sinh ra và ghi vào `capture.txt`.

### 3. Giải mã (Người nhận hợp lệ)
Người nhận sử dụng `decryption.py` để đọc tin nhắn bằng khóa bí mật của mình.
```bash
python decryption.py
```

### 4. Thám mã (Kẻ tấn công)

#### Tấn công tìm khóa bí mật
Nếu ta có một cặp khóa của riêng mình trong hệ thống, ta có thể tìm khóa bí mật của bất kỳ ai khác bằng `prk_recovery.py`.
```bash
python prk_recovery.py
```

#### Tấn công tìm bản rõ
Nếu bắt được 2 bản mã của cùng một tin nhắn (sử dụng 2 khóa công khai khác nhau có $UCLN=1$), ta có thể dùng `common_modulus.py` để giải mã bản mã mà không cần bất kỳ khóa bí mật nào.
```bash
python common_modulus.py
```

##  Yêu cầu kỹ thuật
- Python 3.x
- Thư viện `pycryptodome` (để sinh số nguyên tố lớn): `pip install pycryptodome`

