import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import monitor_integridade
import simulador_auditoria


class SimuladorAuditoriaTests(unittest.TestCase):
    def test_registra_entrada_e_inspeciona_somente_arquivos_ficticios(self) -> None:
        with tempfile.TemporaryDirectory() as temporario:
            raiz = Path(temporario)
            laboratorio = raiz / "dados_ficticios"
            laboratorio.mkdir()
            arquivo_ficticio = laboratorio / "exemplo.txt"
            arquivo_ficticio.write_text("USUARIO_TESTE", encoding="utf-8")
            arquivo_externo = raiz / "fora.txt"
            arquivo_externo.write_text("CHAVE_FICTICIA", encoding="utf-8")
            log = raiz / "simulacao.log"

            resultado = simulador_auditoria.executar_simulacao(
                "texto de demonstração", laboratorio, log
            )

            self.assertEqual(resultado["entrada"], "texto de demonstração")
            self.assertEqual(
                resultado["marcadores_encontrados"],
                [{"arquivo": "exemplo.txt", "marcadores": ["USUARIO_TESTE"]}],
            )
            self.assertIn("ENTRADA_PROMPT: texto de demonstração", log.read_text(encoding="utf-8"))
            self.assertEqual(arquivo_ficticio.read_text(encoding="utf-8"), "USUARIO_TESTE")
            self.assertEqual(arquivo_externo.read_text(encoding="utf-8"), "CHAVE_FICTICIA")

    def test_cli_json_emite_json_sem_texto_adicional(self) -> None:
        with tempfile.TemporaryDirectory() as temporario:
            raiz = Path(temporario)
            laboratorio = raiz / "dados_ficticios"
            laboratorio.mkdir()
            saida = io.StringIO()
            with patch.object(simulador_auditoria, "DATA_DIR", laboratorio), patch.object(
                simulador_auditoria, "LOG_FILE", raiz / "simulacao.log"
            ), redirect_stdout(saida):
                simulador_auditoria.main(
                    ["--texto", "amostra", "--formato", "json"]
                )

            resultado = json.loads(saida.getvalue())
            self.assertEqual(resultado["entrada"], "amostra")
            self.assertTrue(resultado["pasta_laboratorio_encontrada"])
            self.assertEqual(resultado["marcadores_encontrados"], [])


class MonitorIntegridadeTests(unittest.TestCase):
    def test_detecta_arquivos_integros_modificados_novos_e_removidos(self) -> None:
        with tempfile.TemporaryDirectory() as temporario:
            laboratorio = Path(temporario)
            (laboratorio / "integro.txt").write_text("original", encoding="utf-8")
            (laboratorio / "alterado.txt").write_text("antes", encoding="utf-8")
            (laboratorio / "removido.txt").write_text("remover", encoding="utf-8")
            baseline = monitor_integridade.criar_baseline(laboratorio)

            self.assertTrue(baseline.is_file())
            self.assertNotIn(
                monitor_integridade.BASELINE_NAME,
                json.loads(baseline.read_text(encoding="utf-8")),
            )
            (laboratorio / "alterado.txt").write_text("depois", encoding="utf-8")
            (laboratorio / "novo.txt").write_text("novo", encoding="utf-8")
            (laboratorio / "removido.txt").unlink()

            resultado = monitor_integridade.verificar_integridade(laboratorio)

            self.assertEqual(resultado["integros"], ["integro.txt"])
            self.assertEqual(resultado["modificados"], ["alterado.txt"])
            self.assertEqual(resultado["novos"], ["novo.txt"])
            self.assertEqual(resultado["removidos"], ["removido.txt"])

    def test_rejeita_baseline_com_caminho_traversal(self) -> None:
        with tempfile.TemporaryDirectory() as temporario:
            laboratorio = Path(temporario)
            (laboratorio / monitor_integridade.BASELINE_NAME).write_text(
                '{"../fora.txt": "' + ("a" * 64) + '"}', encoding="utf-8"
            )

            with self.assertRaises(ValueError):
                monitor_integridade.verificar_integridade(laboratorio)


if __name__ == "__main__":
    unittest.main()
