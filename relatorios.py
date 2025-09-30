from tabulate import tabulate
from datetime import datetime

def exibir_nota_fiscal(numero_cliente, lista_itens, total_compra):
    """
    Exibe a nota fiscal de um cliente com os itens comprados e o total,
    seguindo o formato do exemplo da imagem.
    """
    data_hora_atual = datetime.now().strftime("%d/%m/%Y %H:%M")

    print(f"\nCliente {numero_cliente}")
    print(f"Data: {data_hora_atual}\n")
    
    cabecalho = ["Item", "Produto", "Quant.", "Preço", "Total"]
    itens_para_tabela = []
    
    contador_item = 1
    for item_compra in lista_itens:
        itens_para_tabela.append([
            contador_item,
            item_compra[1],
            item_compra[2],
            f"{item_compra[3]:.2f}",
            f"{item_compra[4]:.2f}"
        ])
        contador_item += 1

    print(tabulate(itens_para_tabela, headers=cabecalho, tablefmt="orgtbl", numalign="right", stralign="left"))
    
    print(f"\nItens: {len(lista_itens)}")
    print(f"Total: {total_compra:.2f}\n")

def exibir_resumo_caixa(clientes_atendidos):
    """
    Exibe o resumo de fechamento de caixa formatado conforme o exemplo.
    """
    data_hora_atual = datetime.now().strftime("%d/%m/%Y %H:%M")

    print("\nFechamento do caixa")
    print(f"Data: {data_hora_atual}\n")

    cabecalho = ["Cliente", "Total"]
    dados_para_tabela = []
    total_geral_vendas = 0

    for cliente in clientes_atendidos:
        # cliente: [numero_cliente, total_gasto]
        numero = cliente[0]
        total_gasto = cliente[1]
        
        total_geral_vendas += total_gasto

        # Prepara a linha para a tabela
        dados_para_tabela.append([
            f"Cliente {numero}",
            f"{total_gasto:.2f}"
        ])

    print(tabulate(dados_para_tabela, headers=cabecalho, tablefmt="orgtbl", stralign="left", numalign="right"))
    
    # Imprime o resumo final
    print(f"\nTotal de vendas: {total_geral_vendas:.2f}")


def exibir_produtos_sem_estoque(produtos_sem_estoque):
    """
    Exibe uma lista de produtos que atingiram estoque zero.
    """
    print("\n" + "-"*40)
    print()
    print("----- PRODUTOS SEM ESTOQUE -----")

    
    if not produtos_sem_estoque:
        print("Nenhum produto atingiu o estoque zero.")
    else:
        cabecalho = ["ID", "Nome do Produto"]
        lista_para_exibir = [[produto[0], produto[1]] for produto in produtos_sem_estoque]
        print(tabulate(lista_para_exibir, headers=cabecalho, tablefmt="orgtbl"))
    
    print()    
