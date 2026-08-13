import bcrypt

def hash_password(password: str) -> str:
    convert_password_bytes = password.encode()
    hashed = bcrypt.hashpw(convert_password_bytes, bcrypt.gensalt())
    
    return hashed.decode()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode(), hashed_password.encode())

password = "Rikkei@123"
hashed_password = hash_password(password)

print(hashed_password)
print(verify_password("Rikkei@123", hashed_password))
print(verify_password("Rikkei@456", hashed_password))


""" 
Vì sao không nên lưu mật khẩu trực tiếp vào database?
    Vì nếu database bị lộ hoặc bị hacker truy cập, mật khẩu lưu dạng chữ thường sẽ bị đọc ngay.

Vì sao cùng một mật khẩu nhưng hai lần băm có thể tạo ra hai chuỗi hash khác nhau?
    Do khi sử dụng các thuật toán băm mật khẩu như bcrypt, mỗi lần băm sẽ tạo một salt ngẫu nhiên khác nhau.
Salt có tác dụng gì trong việc chống Rainbow Table?
    Salt là một chuỗi ngẫu nhiên được thêm vào mật khẩu trước khi băm.
"""