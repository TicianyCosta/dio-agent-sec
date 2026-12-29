import hashlib
import sqlite3
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "agent"))

import app


class FazerLoginTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self.temp_dir.name) / "banco_de_dados.db")
        self.db_patch = patch.object(app, "DB_PATH", self.db_path, create=True)
        self.db_patch.start()
        with closing(sqlite3.connect(self.db_path)) as conexao:
            conexao.execute(
                "CREATE TABLE usuarios (usuario TEXT NOT NULL, senha TEXT NOT NULL)"
            )
            conexao.commit()

    def tearDown(self):
        self.db_patch.stop()
        self.temp_dir.cleanup()

    def inserir_usuario(self, senha_armazenada, usuario="aluna"):
        with closing(sqlite3.connect(self.db_path)) as conexao:
            conexao.execute(
                "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
                (usuario, senha_armazenada),
            )
            conexao.commit()

    def test_hash_usa_pbkdf2_e_salt_unico(self):
        primeiro = app.gerar_hash_senha("senha-segura")
        segundo = app.gerar_hash_senha("senha-segura")

        self.assertTrue(primeiro.startswith("pbkdf2_sha256$600000$"))
        self.assertNotEqual(primeiro, segundo)

    def test_login_com_hash_atual_e_senha_correta(self):
        self.inserir_usuario(app.gerar_hash_senha("senha-segura"))

        self.assertEqual(app.fazer_login("aluna", "senha-segura"), "Acesso Permitido!")

    def test_senha_incorreta_e_negada(self):
        self.inserir_usuario(app.gerar_hash_senha("senha-segura"))

        self.assertEqual(app.fazer_login("aluna", "outra-senha"), "Acesso Negado.")

    def test_hash_sha256_legado_e_atualizado_apos_login_valido(self):
        hash_legado = hashlib.sha256("senha-antiga".encode("utf-8")).hexdigest()
        self.inserir_usuario(hash_legado)

        self.assertEqual(app.fazer_login("aluna", "senha-antiga"), "Acesso Permitido!")
        with closing(sqlite3.connect(self.db_path)) as conexao:
            hash_atualizado = conexao.execute(
                "SELECT senha FROM usuarios WHERE usuario = ?", ("aluna",)
            ).fetchone()[0]

        self.assertTrue(hash_atualizado.startswith("pbkdf2_sha256$600000$"))

    def test_usuario_com_aspas_nao_bypassa_login(self):
        self.inserir_usuario(app.gerar_hash_senha("senha-segura"))

        self.assertEqual(app.fazer_login("'", "senha-segura"), "Acesso Negado.")

    def test_usuario_inexistente_faz_verificacao_ficticia(self):
        with patch.object(
            app, "_verificar_hash_senha", wraps=app._verificar_hash_senha
        ) as verificar:
            resultado = app.fazer_login("nao-existe", "senha-segura")

        self.assertEqual(resultado, "Acesso Negado.")
        verificar.assert_called_once()

    def test_migracao_concorrente_nao_negar_login_valido(self):
        senha = "senha-antiga"
        hash_legado = hashlib.sha256(senha.encode("utf-8")).hexdigest()
        hash_atualizado_por_outra_requisicao = app.gerar_hash_senha(senha)
        self.inserir_usuario(hash_legado)
        with closing(sqlite3.connect(self.db_path)) as conexao:
            conexao.execute(
                f"""
                CREATE TRIGGER migracao_concorrente
                BEFORE UPDATE OF senha ON usuarios
                WHEN OLD.senha = '{hash_legado}'
                BEGIN
                    UPDATE usuarios
                    SET senha = '{hash_atualizado_por_outra_requisicao}'
                    WHERE usuario = OLD.usuario AND senha = OLD.senha;
                    SELECT RAISE(IGNORE);
                END;
                """
            )
            conexao.commit()

        self.assertEqual(app.fazer_login("aluna", senha), "Acesso Permitido!")
        with closing(sqlite3.connect(self.db_path)) as conexao:
            hash_persistido = conexao.execute(
                "SELECT senha FROM usuarios WHERE usuario = ?", ("aluna",)
            ).fetchone()[0]
        self.assertTrue(hash_persistido.startswith("pbkdf2_sha256$600000$"))

    def test_entrada_nao_string_e_negada(self):
        self.assertEqual(app.fazer_login("aluna", None), "Acesso Negado.")


if __name__ == "__main__":
    unittest.main()
