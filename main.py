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
CAMINHO_ARG = Path(args.caminho)
CATEGORIAS = {
    # "Outros" deveria estar aqui, mas decidi deixar como regra no back por enquanto
    "Imagens": ["jpg", "jpeg", "png"],
    "Documentos": ["pdf", "txt"],
    "Musicas": ["mp3"],
}

def verifica_dir_vazio(caminho: Path) -> bool:
    return len([i for i in caminho.iterdir()]) <= 0

def verifica_caminho(caminho: Path) -> bool:
    return caminho.exists() and caminho.is_dir()

def verifica_se_existe(caminho_daqui: Path, valor: int = 1) -> int:
    print(caminho_daqui)
    nome_splitado = caminho_daqui.stem.split('_')[-1]
    # TODO: ajeitar a lógica de criar novos nomes a partir do original
    # problema que está acontecendo: foto.jpg -> foto_2_2.jpg
    print("NOME SPLITADO: ", nome_splitado)
    print("VALOR: ", valor)
    if '_' in caminho_daqui.name and nome_splitado.isdigit():
        valor_splitado = int(nome_splitado)
        return valor_splitado
    return valor

def move_arquivo(caminho_atual: Path, caminho_futuro: Path) -> str:
    status = 'movido'
    valor_splitado = 1
    caminho_alvo = caminho_futuro
    if not caminho_atual.exists():
        # verifica se a origem existe, se nao existir ele retorna um status de erro
        status = 'erro'
        return status
    if not caminho_futuro.parent.exists():
        # se a pasta "pai" nao existe, ele é criada
        caminho_futuro.parent.mkdir(parents=True)

    # contador = 1
    # while caminho_alvo.exists():
    #     print("PRIMEIRO CAMINHO_ALVO: ", caminho_alvo)
    #     if contador == 1:
    #         caminho_alvo = caminho_futuro.parent.joinpath(Path(caminho_alvo.stem + "_" + str(valor_splitado) + caminho_futuro.suffix.lower()))
    #         print("CAMINHO ALVO QUANDO CONTADOR 1: ", caminho_alvo)
    #     # se o destino já existe, ele retorna um status de duplicado
    #     status = 'duplicado'
    #     # aqui chega o caminho destino pra tentar duplicar o arquivo atraves de _numero, ou seja, se tiver _1 -> _2.
    #     valor_splitado = verifica_se_existe(caminho_alvo, valor_splitado + 1)
    #     caminho_alvo = caminho_futuro.parent.joinpath(Path(''.join(caminho_alvo.name.split('_')[0])))
    #     print("CAMINHO ALVO DEPOIS DA JUNCAO: ", caminho_alvo)
    #     contador += 1

    contador = 1
    while caminho_alvo.exists():
        status = 'duplicado'
        print("PRIMEIRO CAMINHO_ALVO: ", caminho_alvo)
        if contador == 1:
            caminho_alvo = caminho_futuro.parent.joinpath(Path(caminho_alvo.stem + '_' + str(valor_splitado) + caminho_alvo.suffix.lower()))
            print("CAMINHO ALVO QUANDO CONTADOR 1: ", caminho_alvo)
        else:
            nome_splitado = int(caminho_alvo.stem.split("_")[-1]) + 1
            print("NOME SPLITADO: ", nome_splitado)
            nomes_fora_num = '_'.join([x for ind, x in enumerate(caminho_alvo.stem.split('_')) if ind != len(caminho_alvo.stem.split('_')) - 1])
            print("NOMES FORA NUM: ", nomes_fora_num)
            caminho_alvo = caminho_futuro.parent.joinpath(Path(nomes_fora_num + '_' + str(nome_splitado) + caminho_alvo.suffix.lower()))
            print("CAMINHO ALVO DEPOIS DA JUNCAO: ", caminho_alvo)
        contador += 1

    if not caminho_futuro.exists():
        caminho_alvo = Path(caminho_futuro.stem + caminho_futuro.suffix.lower())
    caminho_alvo = caminho_alvo.name
    caminho_futuro = caminho_futuro.parent.joinpath(caminho_alvo)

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
        caminho_futuro = CAMINHO_ARG.joinpath(arquivo[1], arquivo[0].name)
        print(f"Caminho atual: {caminho_atual} | Caminho futuro: {caminho_futuro}")
        caminhos.append((caminho_atual, caminho_futuro))
    return caminhos

if args.dry_run:
    arquivos = cria_simulacao(lista_arquivos(CAMINHO_ARG))
    sys.exit()
else:
    if verifica_dir_vazio(CAMINHO_ARG):
        print("Diretório vazio. Tente novamente")
        sys.exit()
    arquivos = cria_simulacao(lista_arquivos(CAMINHO_ARG))
    decisao = input("Confirmar mudanças? (y/n)\n")
    if decisao == 'y':
        movidos = 0
        duplicados = 0
        erros = 0
        for arquivo in arquivos:
            movimento = move_arquivo(arquivo[0], arquivo[1])
            if movimento == 'movido':
                movidos += 1
                print(f"Movido - {arquivo}")
            elif movimento == 'duplicado':
                duplicados += 1
                print(f"Duplicado - {arquivo}")
            elif movimento == 'erro':
                erros += 1
                print(f"Erro - {arquivo}")
            else:
                print('Erro ao mover os arquivos.')
                sys.exit()
        print(f"Movidos: {movidos} | Duplicados: {duplicados} | Com erro: {erros}")
    elif decisao == 'n':
        print("Operação cancelada.")
        sys.exit()
    else:
        print("Resposta inválida. Tente novamente.")
        sys.exit()
