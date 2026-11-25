import argparse
from pathlib import Path

parser = argparse.ArgumentParser(
    prog="Organizador de Pastas",
    description="Organiza pastas de acordo com as categorias existentes (Imagens, Documentos, Músicas e Outros).",
    exit_on_error=False
)

parser.add_argument('caminho', nargs="?", default=".")
args = parser.parse_args()

# Receber diretório pelo terminal
caminho = Path(args.caminho)
CATEGORIAS = {
    # "Outros" deveria estar aqui, mas decidi deixar como regra no back por enquanto
    "Imagens": ["jpg", "jpeg", "png"],
    "Documentos": ["pdf", "txt"],
    "Musicas": "mp3",
}

def verifica_caminho(caminho: Path) -> bool:
    return caminho.exists()

def classificar_arquivo(arquivo: Path) -> str:
    categoria = 'Outros'
    tipo = arquivo.suffix[1:].lower()
    for chave, valor in CATEGORIAS.items():
        if tipo in valor:
            categoria = chave
            break
    return categoria

def lista_arquivos(caminho: Path) -> list:
    arquivos = []
    # melhorar com try except depois
    if verifica_caminho(caminho):
        for child in caminho.iterdir():
            if child.is_file():
                categoria_arquivo = classificar_arquivo(child)
                arquivos.append((child, categoria_arquivo))
    return arquivos

def cria_simulacao(arquivos: list) -> None:
    for arquivo in arquivos:
        print(caminho.joinpath(arquivo[1], arquivo[0].name))

cria_simulacao(lista_arquivos(caminho))
