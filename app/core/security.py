from passlib.context import CryptContext # 创建一个密码上下文对象，用于处理密码的哈希和验证。这里使用 bcrypt 算法进行密码哈希。

from datetime import datetime, timedelta, timezone
import jwt
from app.core.config import settings


password_context = CryptContext(
    schemes=["bcrypt"], # 指定使用 bcrypt 算法进行密码哈希。
    deprecated="auto" # 设置过时的哈希算法为自动处理，确保使用 最新的安全算法。
)

def get_password_hash(password: str) -> str: # 定义一个函数，用于生成密码的哈希值。
    return password_context.hash(password) # 使用密码上下文对象对密码进行哈希，并返回哈希值。


def verify_password(plain_password: str, hashed_password: str) -> bool: # 定义一个函数，用于验证明文密码是否与哈希密码匹配。
    return password_context.verify(plain_password, hashed_password) # 使用密码上下文对象验证明文密码和哈希密码是否匹配，返回布尔值。


def create_access_token(subject: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expire_minutes
    )

    payload = {
        "sub": subject,
        "exp": expire,
    }

    return jwt.encode(
        payload,
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )