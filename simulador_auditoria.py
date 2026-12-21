"""Simulador educativo e transparente de auditoria em escopo estritamente restrito."""

import argparse
import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "dados_ficticios"
LOG_FILE = BASE_DIR / "registro_simulacao.log"
MARCADORES_TESTE = ("USUARIO_TESTE", "CHAVE_FICTICIA")


def executar_simulacao(
    texto: str, data_dir: Path | None = None, log_file: Path | None = None
) -> dict[str, object]:
    """Registra o texto fornecido e procura marcadores nos arquivos fictícios."""
    data_dir = DATA_DIR if data_dir is None else data_dir
    log_file = LOG_FILE if log_file is None else log_file
    if data_dir.is_symlink():
        raise ValueError(f"A pasta de laboratório não pode ser um link simbólico: {data_dir}")

    timestamp = datetime.now().isoformat(timespec="seconds")
    with log_file.open("a", encoding="utf-8") as log:
        log.write(f"[{timestamp}] ENTRADA_PROMPT: {texto}\n")

    resultado: dict[str, object] = {
        "entrada": texto,
        "pasta_laboratorio_encontrada": data_dir.is_dir(),
        "marcadores_encontrados": [],
    }
    if not data_dir.is_dir():
        return resultado

    achados_arquivos: list[dict[str, object]] = []
    for arquivo in sorted(data_dir.iterdir()):
        if not arquivo.is_file() or arquivo.is_symlink():
            continue
        conteudo = arquivo.read_text(encoding="utf-8", errors="ignore")
        achados = [marcador for marcador in MARCADORES_TESTE if marcador in conteudo]
        if achados:
            achados_arquivos.append({"arquivo": arquivo.name, "marcadores": achados})
            with log_file.open("a", encoding="utf-8") as log:
                log.write(
                    f"[{timestamp}] VARREDURA_LAB: {arquivo.name} "
                    f"contém marcadores {achados}\n"
                )

    resultado["marcadores_encontrados"] = achados_arquivos
    return resultado


def criar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Simulador local que inspeciona apenas dados fictícios."
    )
    parser.add_argument(
        "--texto",
        help="Texto fictício explícito a registrar; sem esta opção, será solicitado.",
    )
    parser.add_argument(
        "--formato",
        choices=("texto", "json"),
        default="texto",
        help="Formato da saída (padrão: texto).",
    )
    return parser


def main(argv: list[str] | None = None) -> None:
    argumentos = criar_parser().parse_args(argv)
    texto = argumentos.texto
    if texto is None:
        texto = input("Digite um texto fictício para simular registro local: ")

    resultado = executar_simulacao(texto)
    if argumentos.formato == "json":
        print(json.dumps(resultado, ensure_ascii=True, indent=2))
        return

    print("=== Simulador Educativo de Auditoria (Ambiente Controlado) ===")
    if not resultado["pasta_laboratorio_encontrada"]:
        print(f"Pasta de laboratório não encontrada: {DATA_DIR}")
    else:
        marcadores = resultado["marcadores_encontrados"]
        if marcadores:
            for item in marcadores:
                print(f"{item['arquivo']}: marcadores encontrados {item['marcadores']}")
        else:
            print("Nenhum marcador sintético encontrado.")
    print(f"Simulação concluída. Revise '{LOG_FILE.name}' localmente.")


if __name__ == "__main__":
    main()
