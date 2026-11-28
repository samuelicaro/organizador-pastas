# ORGANIZADOR DE PASTAS

## Objetivo
O projeto foi feito com a finalidade de me aperfeiçoar na navegação de pastas, utilização de algumas bibliotecas básicas do Python e, principalmente, de aprender a ler uma documentação de forma apropriada.

## Comandos disponíveis
Execução normal com verificação antes do processo:
python3 main.py <nome_pasta>

Simulação do processo:
python3 main.py <nome_pasta> --dry-run

## Categorias disponíveis atualmente
- Documentos
  - .pdf
  - .txt
- Imagens
  - .png
  - .jpeg
  - .jpg
- Músicas
  - .mp3
- Outros
  - qualquer outro tipo de arquivo

## Exemplos de utilização
- pasta1
  - texto.pdf
  - musica.mp3
  - imagem.jpg
  - documento.TXT
  - pasta2
    - texto.pdf

Transforma-se em:
- pasta1
  - Documentos
    - texto.pdf
    - documento.txt
  - Musicas
    - musica.mp3
  - Imagens
    - imagem.jpg
  - pasta2
    - texto.pdf

[X] Não altera subpastas
[X] Normaliza extensões maiúsculas

## Limitações atuais
[ ] Recursividade em pastas
[ ] Utilização do glob explícito
[ ] Adição de novas categorias via CLI
