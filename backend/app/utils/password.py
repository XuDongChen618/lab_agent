import bcrypt

def hash_password(password: str) -> str:
    """对密码进行哈希加密"""
    return bcrypt.hashpw(
        password.encode("utf-8"),  # 把密码字符串编码成字节串
        bcrypt.gensalt()  # 生成盐值
    ).decode("utf-8")  # 把字节串解码成字符串

def verify_password(password: str, hashed_password: str) -> bool:
    """验证密码是否正确"""
    return bcrypt.checkpw(
        password.encode("utf-8"),  # 把密码字符串编码成字节串
        hashed_password.encode("utf-8")  # 把哈希后的密码字符串编码成字节串
    )