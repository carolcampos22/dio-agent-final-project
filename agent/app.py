import hashlib
import hmac
import sqlite3


def verificar_senha(senha_digitada: str, hash_armazenado: str) -> bool:
    """
    Exemplo usando formato 'salt_hex:hash_hex' com PBKDF2-HMAC-SHA256.
    Em produção, prefira Argon2 ou bcrypt (ex.: argon2-cffi / bcrypt).
    """
    try:
        salt_hex, hash_hex = hash_armazenado.split(":", 1)
        salt = bytes.fromhex(salt_hex)
        esperado = bytes.fromhex(hash_hex)
    except ValueError:
        return False

    calculado = hashlib.pbkdf2_hmac(
        "sha256",
        senha_digitada.encode("utf-8"),
        salt,
        390_000,
    )
    return hmac.compare_digest(calculado, esperado)


def fazer_login(usuario: str, senha: str, db_path: str = "banco-de-dados.db") -> str:
    if not usuario or not senha:
        return "Usuário ou senha incorretos."

    query = "SELECT password_hash FROM usuarios WHERE username = ?"

    with sqlite3.connect(db_path) as conexao:
        cursor = conexao.cursor()
        cursor.execute(query, (usuario,))
        resultado = cursor.fetchone()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Login bem-sucedido!"

    return "Usuário ou senha incorretos."


"""
Versão vulnerável (não segura) do código de login, apenas para fins educacionais:

import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco-de-dados.db')
    cursor = conexao.cursor()

    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return 'Login bem-sucedido!'
    else:
        return 'Usuário ou senha incorretos.'
        
"""