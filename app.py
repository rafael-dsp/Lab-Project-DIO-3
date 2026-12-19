import hashlib
import hmac
import os
import sqlite3
from contextlib import closing

# A coluna 'password' deve guardar hashes gerados por _hash_senha,
# no formato pbkdf2_sha256$iteracoes$sal_hex$hash_hex.
# Nunca armazene a senha em texto puro.

ITERATIONS = 600_000
TAM_SAL = 16
MAX_USUARIO = 150
MAX_SENHA = 1024
ALGORITMO = "pbkdf2_sha256"


def _hash_senha(senha, sal=None):
    if sal is None:
        sal = os.urandom(TAM_SAL)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        sal,
        ITERATIONS,
    )
    return f"{ALGORITMO}${ITERATIONS}${sal.hex()}${digest.hex()}"


def _verificar_senha(senha, armazenada):
    try:
        algoritmo, iteracoes, sal_hex, digest_hex = armazenada.split("$")
        if algoritmo != ALGORITMO:
            return False

        iteracoes = int(iteracoes)
        # Evita que um valor manipulado no banco cause um custo enorme de CPU.
        if iteracoes < 100_000 or iteracoes > 2_000_000:
            return False

        sal = bytes.fromhex(sal_hex)
        digest = bytes.fromhex(digest_hex)
        if len(sal) != TAM_SAL or len(digest) != 32:
            return False

        calculado = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode("utf-8"),
            sal,
            iteracoes,
        )
        return hmac.compare_digest(calculado, digest)
    except (AttributeError, TypeError, ValueError):
        return False


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."
    if not usuario or not senha:
        return "Acesso Negado."
    if len(usuario) > MAX_USUARIO or len(senha) > MAX_SENHA:
        return "Acesso Negado."

    try:
        with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
            cursor = conexao.cursor()
            cursor.execute(
                "SELECT password FROM usuarios WHERE username = ?",
                (usuario,),
            )
            resultado = cursor.fetchone()
    except sqlite3.Error:
        return "Acesso Negado."

    if resultado is None:
        # Executa um hash fictício para reduzir a diferença de tempo
        # entre usuário inexistente e senha incorreta.
        _hash_senha(senha)
        return "Acesso Negado."

    if _verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."