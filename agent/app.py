import hashlib
import hmac
import re
import secrets
import sqlite3
from contextlib import closing

DB_PATH = "banco_de_dados.db"
ITERACOES_PBKDF2 = 600_000
TAMANHO_SALT = 16
TAMANHO_HASH = 32
PREFIXO_HASH = f"pbkdf2_sha256${ITERACOES_PBKDF2}$"
PADRAO_SHA256_LEGADO = re.compile(r"[0-9a-fA-F]{64}\Z")


def gerar_hash_senha(senha: str) -> str:
    """Gera um hash PBKDF2 com salt aleatório para armazenar uma senha."""
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha precisa ser uma string não vazia.")

    salt = secrets.token_bytes(TAMANHO_SALT)
    derivado = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        ITERACOES_PBKDF2,
        dklen=TAMANHO_HASH,
    )
    return f"{PREFIXO_HASH}{salt.hex()}${derivado.hex()}"


_HASH_DUMMY = gerar_hash_senha(secrets.token_urlsafe(32))


def _verificar_hash_senha(
    senha: str, hash_armazenado: str
) -> tuple[bool, bool, bool]:
    """Retorna (válida, legado, verificação_custosa) para um hash armazenado."""
    if not isinstance(hash_armazenado, str):
        return False, False, False

    partes = hash_armazenado.split("$")
    if len(partes) == 4 and partes[0] == "pbkdf2_sha256":
        # A versão e o custo aceitos são fixos para evitar parâmetros adulterados.
        if partes[1] != str(ITERACOES_PBKDF2):
            return False, False, False
        try:
            salt = bytes.fromhex(partes[2])
            hash_esperado = bytes.fromhex(partes[3])
        except ValueError:
            return False, False, False

        if len(salt) != TAMANHO_SALT or len(hash_esperado) != TAMANHO_HASH:
            return False, False, False

        hash_calculado = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode("utf-8"),
            salt,
            ITERACOES_PBKDF2,
            dklen=TAMANHO_HASH,
        )
        return hmac.compare_digest(hash_calculado, hash_esperado), False, True

    if PADRAO_SHA256_LEGADO.fullmatch(hash_armazenado):
        hash_legado = hashlib.sha256(senha.encode("utf-8")).hexdigest()
        return hmac.compare_digest(hash_legado, hash_armazenado.lower()), True, False

    return False, False, False


def fazer_login(usuario: str, senha: str) -> str:
    if not isinstance(usuario, str) or not usuario:
        return "Acesso Negado."
    if not isinstance(senha, str) or not senha:
        return "Acesso Negado."

    with closing(sqlite3.connect(DB_PATH)) as conexao:
        resultado = conexao.execute(
            "SELECT senha FROM usuarios WHERE usuario = ? LIMIT 1",
            (usuario,),
        ).fetchone()

        if resultado is None:
            _verificar_hash_senha(senha, _HASH_DUMMY)
            return "Acesso Negado."

        senha_valida, hash_legado, verificacao_custosa = _verificar_hash_senha(
            senha, resultado[0]
        )
        if not senha_valida:
            if not verificacao_custosa:
                _verificar_hash_senha(senha, _HASH_DUMMY)
            return "Acesso Negado."

        if hash_legado:
            hash_atualizado = gerar_hash_senha(senha)
            atualizacao = conexao.execute(
                "UPDATE usuarios SET senha = ? WHERE usuario = ? AND senha = ?",
                (hash_atualizado, usuario, resultado[0]),
            )
            if atualizacao.rowcount < 1:
                hash_atual = conexao.execute(
                    "SELECT senha FROM usuarios WHERE usuario = ? LIMIT 1",
                    (usuario,),
                ).fetchone()
                if hash_atual is None:
                    return "Acesso Negado."

                senha_valida, hash_legado, verificacao_custosa = _verificar_hash_senha(
                    senha, hash_atual[0]
                )
                if not senha_valida or hash_legado:
                    if not verificacao_custosa:
                        _verificar_hash_senha(senha, _HASH_DUMMY)
                    return "Acesso Negado."
                conexao.commit()
            else:
                conexao.commit()

    return "Acesso Permitido!"
