from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

def hash_password(raw_psw: str) -> str:
    hashed_password = password_hash.hash(raw_psw)
    return hashed_password

def verify_password(raw_password: str, hashed_password: str) -> bool:
    return password_hash.verify(raw_password, hashed_password)
