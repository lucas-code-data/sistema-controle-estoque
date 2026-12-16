from time import sleep
from cadastro_produtos import cadastrar, atualizar, vender, excluir
from informacao_produtos import listar, financeiro, baixo_estoque, buscar
from validacoes import cores

def linha():
    print("-" * 97)
 
print(f"{cores["ciano"]}===== ESTOQUE DE PRODUTOS ====={cores["reset"]}")

while True:
    print(f"""{cores["ciano"]}1.{cores["reset"]} Cadastrar novo produto
{cores["ciano"]}2.{cores["reset"]} Atualizar produto em estoque
{cores["ciano"]}3.{cores["reset"]} Informações do estoque
{cores["ciano"]}4.{cores["reset"]} Vender produtos em estoque
{cores["ciano"]}5.{cores["reset"]} Excluir Produto
{cores["ciano"]}6.{cores["reset"]} Encerrar o sistema""")
    linha()
    try:
        opcao_usuario = int(input("Sua opção: "))
        linha()
        if opcao_usuario not in range(1, 7):
            raise ValueError
    except ValueError:
        print(f"{cores["vermelho"]}>> Opção inválida! Por favor, tente novamente.{cores["reset"]}")
        linha()
        continue
    if opcao_usuario == 1:
        cadastrar()
        linha()
    elif opcao_usuario == 2:
        atualizar()
        linha()
    elif opcao_usuario == 3:
        while True:
            print(f"""{cores["amarelo"]}>> SUBMENU INFORMAÇÕES.{cores["reset"]}
{cores["ciano"]}1.{cores["reset"]} Listar todos os produtos
{cores["ciano"]}2.{cores["reset"]} Produtos com estoque baixo/zerados
{cores["ciano"]}3.{cores["reset"]} Buscar produto por ID
{cores["ciano"]}4.{cores["reset"]} Resumo financeiro e quantidade total em estoque
{cores["ciano"]}5.{cores["reset"]} Voltar ao menu principal""")
            while True:
                try:
                    opcao_submenu = int(input("Sua opção: "))
                    if opcao_submenu not in range(1, 6):
                        raise ValueError
                    linha()
                    break
                except ValueError:
                    print(f"{cores["vermelho"]}>> Opção inválida! Por favor, tente novamente.{cores["reset"]}")
                    linha()
            if opcao_submenu == 1:
                listar()
                linha()
            elif opcao_submenu == 2:
                baixo_estoque()
                linha()
            elif opcao_submenu == 3:
                buscar()
                linha()
            elif opcao_submenu == 4:
                financeiro()
                linha()
            elif opcao_submenu == 5:
                print(f"{cores["amarelo"]}Retornando ao menu principal...{cores["reset"]}")
                linha()
                sleep(0.5)
                break
    elif opcao_usuario == 4:
        vender()
        linha()
    elif opcao_usuario == 5:
        excluir()
        linha()
    elif opcao_usuario == 6:
        print(f"{cores["amarelo"]}>> Encerrando o sistema...{cores["reset"]}")
        sleep(1)
        print(f"{cores["verde"]}Sistema encerrado com sucesso!!!{cores['reset']}")
        break
