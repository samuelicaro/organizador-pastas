import argparse
from pathlib import Path
import sys

parser = argparse.ArgumentParser(
    prog="Organizador de Pastas",
    description="Organiza pastas de acordo com as categorias existentes (Imagens, Documentos, Músicas e Outros).",
    exit_on_error=False
)

parser.add_argument('caminho', nargs="?", default=".")
parser.add_argument('-d', '--dry-run', action="store_true")

args = parser.parse_args()

# Receber diretório pelo terminal
caminho = Path(args.caminho)
CATEGORIAS = {
    # "Outros" deveria estar aqui, mas decidi deixar como regra no back por enquanto
    "Imagens": ["jpg", "jpeg", "png"],
    "Documentos": ["pdf", "txt"],
    "Musicas": ["mp3"],
}

def verifica_caminho(caminho: Path) -> bool:
    return caminho.exists() and caminho.is_dir()

def verifica_se_existe(caminho: Path, valor: int = 1) -> int:
    if '_' in caminho.name.split('_')[-1] and not caminho.exists():
        valor_splitado = int(caminho.name.split('_')[-1])
        print(valor_splitado)
        return valor_splitado
    return verifica_se_existe(caminho, valor + 1)

def move_arquivo(caminho_atual: Path, caminho_futuro: Path) -> str:
    status = 'movido'
    valor_splitado = 1
    if not caminho_atual.exists():
        status = 'erro'
        return status
    if not caminho_futuro.parent.exists():
        caminho_futuro.parent.mkdir(parents=True)
    if caminho_futuro.exists():
        status = 'duplicado'
        print(caminho_futuro)
        valor_splitado = verifica_se_existe(caminho)
        print(valor_splitado)
    else:
        arquivo_novo = caminho_futuro.stem + "_" + str(valor_splitado) + caminho_futuro.suffix
        caminho_atual.replace(caminho_futuro.parent.joinpath(arquivo_novo))
    caminho_atual.replace(caminho_futuro)
    return status

def classificar_arquivo(arquivo: Path) -> str:
    categoria = 'Outros'
    tipo = arquivo.suffix[1:].lower()
    if not tipo or tipo == '':
        return categoria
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

def cria_simulacao(arquivos: list) -> list:
    caminhos = []
    for arquivo in arquivos:
        caminho_atual = arquivo[0]
        caminho_futuro = caminho.joinpath(arquivo[1], arquivo[0].name)
        print(f"Caminho atual: {caminho_atual} | Caminho futuro: {caminho_futuro}")
        caminhos.append((caminho_atual, caminho_futuro))
    return caminhos

if args.dry_run:
    arquivos = cria_simulacao(lista_arquivos(caminho))
    sys.exit()
else:
    arquivos = cria_simulacao(lista_arquivos(caminho))
    decisao = input("Confirmar mudanças? (y/n)\n")
    if decisao == 'y':
        movidos = 0
        ignorados = 0
        erros = 0
        for arquivo in arquivos:
            movimento = move_arquivo(arquivo[0], arquivo[1])
            if movimento == 'movido':
                movidos += 1
                print(f"Movido - {arquivo}")
            elif movimento == 'duplicado':
                ignorados += 1
                print(f"Ignorado - {arquivo}")
            elif movimento == 'erro':
                erros += 1
                print(f"Erro - {arquivo}")
            else:
                print('Erro ao mover os arquivos.')
                sys.exit()
        print(f"Movidos: {movidos} | Ignorados: {ignorados} | Com erro: {erros}")
    elif decisao == 'n':
        print("Operação cancelada.")
        sys.exit()
    else:
        print("Resposta inválida. Tente novamente.")
        sys.exit()
