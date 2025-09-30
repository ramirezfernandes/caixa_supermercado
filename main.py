import os
import gerenciador_produtos
import gerenciador_vendas
import relatorios

# Criterio 1: Criação do diretório e definição de caminhos.
NOME_DIRETORIO = "estoque_supermercado"
NOME_ARQUIVO_PRODUTOS = "produtos.csv"

def configurar_ambiente():
    """
    Garante que o diretório do projeto exista.
    Retorna o caminho completo para o arquivo de produtos.
    """
    if not os.path.exists(NOME_DIRETORIO):
        os.makedirs(NOME_DIRETORIO)
        print(f"Diretório '{NOME_DIRETORIO}' criado.")
    
    return os.path.join(NOME_DIRETORIO, NOME_ARQUIVO_PRODUTOS)

def menu_principal():
    """Exibe o menu principal e retorna a escolha do usuário."""
    print("\n--- MENU PRINCIPAL ---")
    print("1. Iniciar atendimento")
    print("2. Fechar caixa")
    escolha = input("Escolha uma opção: ")
    return escolha

def main():
    """Função principal que orquestra a execução do programa."""
    caminho_arquivo_produtos = configurar_ambiente()
    
    # Criterio 2: Abre o caixa e carrega os produtos
    lista_de_produtos = gerenciador_produtos.carregar_produtos(caminho_arquivo_produtos)
    
    if not lista_de_produtos:
        print("Não foi possível iniciar o caixa. Verifique o arquivo de produtos.")
        return

    print("Caixa aberto. Produtos carregados.")
    
    clientes_atendidos = []
    numero_cliente_atual = 0

    # Criterio 4: Loop de atendimento
    while True:
        escolha = menu_principal()
        
        if escolha == '1':
            # Criterio 5: Incrementa o número do cliente
            numero_cliente_atual += 1
            print(f"\n--- INICIANDO ATENDIMENTO: Cliente #{numero_cliente_atual} ---")
            
            itens_comprados, total_da_compra = gerenciador_vendas.processar_compra_cliente(lista_de_produtos)
            
            # Criterio 4: Finaliza o atendimento
            if itens_comprados:
                # Armazena os dados do cliente para o resumo final
                clientes_atendidos.append([numero_cliente_atual, total_da_compra])
                
                # Criterio 11: Exibe a nota fiscal
                relatorios.exibir_nota_fiscal(numero_cliente_atual, itens_comprados, total_da_compra)
            else:
                print(f"Nenhum item comprado pelo Cliente #{numero_cliente_atual}.")
                # Se nenhum item foi comprado, não consideramos este como um cliente atendido.
                numero_cliente_atual -= 1

            input("Pressione Enter para continuar...")

        elif escolha == '2':
            print("\n--- FECHANDO O CAIXA ---")
            
            # Criterio 12: Exibe o resumo de vendas
            if clientes_atendidos:
                relatorios.exibir_resumo_caixa(clientes_atendidos)
            else:
                print("Nenhuma venda realizada hoje.")
                
            # Criterio 13: Exibe produtos sem estoque
            produtos_esgotados = gerenciador_produtos.listar_produtos_sem_estoque(lista_de_produtos)
            relatorios.exibir_produtos_sem_estoque(produtos_esgotados)
            
            # Criterio 3 e 14: Salva o arquivo de produtos atualizado
            gerenciador_produtos.salvar_produtos(caminho_arquivo_produtos, lista_de_produtos)
            
            print("Caixa fechado. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()