import gerenciador_produtos

# Criterios 6 a 10: Lógica de atendimento ao cliente.

def processar_compra_cliente(lista_produtos):
    """
    Processa a compra de um único cliente, registrando os itens.
    Retorna uma tupla com a lista de itens comprados e o total da compra.
    """
    itens_da_compra = []
    total_compra_cliente = 0.0

    while True:
        try:
            # Entrada do ID do produto
            id_input = input("Digite o ID do produto (ou 'F' para finalizar): ")
            if id_input.upper() == 'F':
                break
            id_produto = int(id_input)

            produto_encontrado = gerenciador_produtos.buscar_produto_por_id(lista_produtos, id_produto)
            
            # Criterio 8: Validação do produto
            if not produto_encontrado:
                print("Erro: produto não cadastrado.")
                continue

            # Entrada da quantidade
            qtd_input = input(f"Digite a quantidade para '{produto_encontrado[1]}': ")
            quantidade = int(qtd_input)

            # Criterio 9: Validação da quantidade
            if quantidade <= 0:
                print("Erro: quantidade deve ser maior que zero.")
                continue
            
            # Extração de dados do produto
            nome_produto = produto_encontrado[1]
            preco_unitario = produto_encontrado[3]
            
            # Criterio 7: Cálculo do preço total do item
            preco_total_item = preco_unitario * quantidade

            # Criterio 6: Armazenamento do item
            item = [id_produto, nome_produto, quantidade, preco_unitario, preco_total_item]
            itens_da_compra.append(item)
            
            total_compra_cliente += preco_total_item
            
            # Criterio 10: Baixa no estoque
            gerenciador_produtos.dar_baixa_estoque(produto_encontrado, quantidade)
            
            print(f"Item '{nome_produto}' adicionado com sucesso.")

        except ValueError:
            print("Erro: Entrada inválida. Por favor, digite um número.")
        except Exception as e:
            print(f"Ocorreu um erro inesperado: {e}")

    return itens_da_compra, total_compra_cliente