"""Monitor defensivo de integridade para a pasta local de dados fictícios."""

import argparse
import hashlib
import json
import re
from pathlib import Path, PurePosixPath

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "dados_ficticios"
BASELINE_NAME = "baseline_hashes.json"
HASH_PATTERN = re.compile(r"^[0-9a-f]{64}$")


def _validar_pasta(pasta: Path) -> Path:
    if pasta.is_symlink():
        raise ValueError(f"A pasta de laboratório não pode ser um link simbólico: {pasta}")
    raiz = pasta.resolve()
    if not raiz.is_dir():
        raise FileNotFoundError(f"Pasta de laboratório não encontrada: {pasta}")
    return raiz


def _caminho_relativo_valido(caminho: str) -> bool:
    relativo = PurePosixPath(caminho)
    return (
        not relativo.is_absolute()
        and bool(relativo.parts)
        and all(parte not in ("", ".", "..") for parte in relativo.parts)
        and "\\" not in caminho
        and caminho != BASELINE_NAME
    )


def _calcular_hashes(pasta: Path) -> dict[str, str]:
    hashes: dict[str, str] = {}
    for arquivo in sorted(pasta.rglob("*")):
        if arquivo.is_symlink() or not arquivo.is_file():
            continue
        relativo = arquivo.relative_to(pasta).as_posix()
        if relativo == BASELINE_NAME:
            continue
        digest = hashlib.sha256(arquivo.read_bytes()).hexdigest()
        hashes[relativo] = digest
    return hashes


def criar_baseline(pasta: Path = DATA_DIR) -> Path:
    """Salva os hashes atuais dos arquivos regulares da pasta de laboratório."""
    raiz = _validar_pasta(pasta)
    baseline = raiz / BASELINE_NAME
    if baseline.is_symlink():
        raise ValueError(f"O baseline não pode ser um link simbólico: {baseline}")
    conteudo = json.dumps(_calcular_hashes(raiz), ensure_ascii=False, indent=2) + "\n"
    baseline.write_text(conteudo, encoding="utf-8")
    return baseline


def _ler_baseline(arquivo: Path) -> dict[str, str]:
    if arquivo.is_symlink():
        raise ValueError(f"O baseline não pode ser um link simbólico: {arquivo}")
    if not arquivo.is_file():
        raise FileNotFoundError(
            f"Baseline não encontrado: {arquivo}. Execute primeiro o subcomando baseline."
        )
    dados = json.loads(arquivo.read_text(encoding="utf-8"))
    if not isinstance(dados, dict):
        raise ValueError("Formato inválido: o baseline deve ser um objeto JSON.")
    for caminho, digest in dados.items():
        if (
            not isinstance(caminho, str)
            or not _caminho_relativo_valido(caminho)
            or not isinstance(digest, str)
            or HASH_PATTERN.fullmatch(digest) is None
        ):
            raise ValueError("Formato inválido: o baseline contém uma entrada inválida.")
    return dados


def verificar_integridade(pasta: Path = DATA_DIR) -> dict[str, list[str]]:
    """Compara os arquivos atuais com o baseline e classifica as diferenças."""
    raiz = _validar_pasta(pasta)
    baseline = _ler_baseline(raiz / BASELINE_NAME)
    atuais = _calcular_hashes(raiz)
    caminhos_baseline = set(baseline)
    caminhos_atuais = set(atuais)
    return {
        "integros": sorted(
            caminho
            for caminho in caminhos_baseline & caminhos_atuais
            if baseline[caminho] == atuais[caminho]
        ),
        "modificados": sorted(
            caminho
            for caminho in caminhos_baseline & caminhos_atuais
            if baseline[caminho] != atuais[caminho]
        ),
        "novos": sorted(caminhos_atuais - caminhos_baseline),
        "removidos": sorted(caminhos_baseline - caminhos_atuais),
    }


def criar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Monitora hashes SHA-256 apenas em dados_ficticios/."
    )
    subcomandos = parser.add_subparsers(dest="comando", required=True)
    subcomandos.add_parser("baseline", help="Criar ou atualizar o baseline local.")
    subcomandos.add_parser("check", help="Comparar arquivos com o baseline existente.")
    return parser


def main(argv: list[str] | None = None) -> None:
    parser = criar_parser()
    argumentos = parser.parse_args(argv)
    try:
        if argumentos.comando == "baseline":
            arquivo = criar_baseline()
            print(f"Baseline criado: {arquivo.name}")
        else:
            resultado = verificar_integridade()
            for categoria, arquivos in resultado.items():
                print(f"{categoria.capitalize()}:")
                if arquivos:
                    for arquivo in arquivos:
                        print(f"  - {arquivo}")
                else:
                    print("  (nenhum)")
    except (OSError, ValueError) as erro:
        parser.error(str(erro))


if __name__ == "__main__":
    main()
