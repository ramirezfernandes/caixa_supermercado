import csv
import os

# Criterio 2 e 14: Funções para ler e gravar o arquivo de produtos.

def carregar_produtos(caminho_arquivo):
    """
    Lê o arquivo CSV de produtos e o carrega em uma lista de listas.
    Converte os tipos de dados para int e float conforme necessário.
    """
    if not os.path.exists(caminho_arquivo):
        print(f"Erro: Arquivo '{caminho_arquivo}' não encontrado.")
        return []

    produtos = []
    try:
        with open(caminho_arquivo, mode='r', newline='', encoding='utf-8') as arquivo_csv:
            leitor_csv = csv.reader(arquivo_csv)
            for linha in leitor_csv:
                # Converte os campos para os tipos corretos
                id_produto = int(linha[0])
                nome = linha[1]
                estoque = int(linha[2])
                preco = float(linha[3])
                produtos.append([id_produto, nome, estoque, preco])
    except (ValueError, IndexError) as e:
        print(f"Erro ao processar o arquivo de produtos: {e}")
        return []
    return produtos

def salvar_produtos(caminho_arquivo, lista_produtos):
    """
    Salva a lista de produtos de volta no arquivo CSV, sobrescrevendo o conteúdo.
    """
    try:
        with open(caminho_arquivo, mode='w', newline='', encoding='utf-8') as arquivo_csv:
            escritor_csv = csv.writer(arquivo_csv)
            escritor_csv.writerows(lista_produtos)
        print("Dados dos produtos atualizados e salvos com sucesso.")
    except IOError as e:
        print(f"Erro ao salvar o arquivo de produtos: {e}")

def buscar_produto_por_id(lista_produtos, id_produto):
    """
    Busca um produto na lista pelo seu ID.
    Retorna a lista do produto se encontrado, caso contrário, retorna None.
    """
    for produto in lista_produtos:
        if produto[0] == id_produto:
            return produto
    return None

def dar_baixa_estoque(produto, quantidade_comprada):
    """
    Subtrai a quantidade comprada do estoque do produto.
    A lista do produto é modificada diretamente (por referência).
    """
    # produto[2] é a posição do estoque na lista [id, nome, estoque, preco]
    produto[2] -= quantidade_comprada

def listar_produtos_sem_estoque(lista_produtos):
    """
    Cria e retorna uma lista de produtos cujo estoque é igual a zero.
    """
    produtos_sem_estoque = []
    for produto in lista_produtos:
        if produto[2] <= 0:
            produtos_sem_estoque.append(produto)
    return produtos_sem_estoque