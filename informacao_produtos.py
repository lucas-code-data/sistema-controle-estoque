from database import conectar
from time import sleep
from validacoes import validar_quantidade, buscar_ids_validos, cores, validar_estoque

def listar():
    if validar_estoque() == 0:
        return
    conexao = conectar()
    if conexao:
        with conexao.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT * FROM produtos")
            dados_produtos = cursor.fetchall()
            print(f"{cores["amarelo"]}Listando todos os produtos em estoque...{cores["reset"]}")
            sleep(0.7)
            print(f"{'CÓDIGO':<8} | {'NOME':<20} | {'CATEGORIA':<14} | {'MARCA':<12} | {'CUSTO':>10} | {'VENDA':>10} | {'QTD':>5}")
            sleep(0.5)
            print("-" * 97)
            for produto in dados_produtos:
                print(
                f"{produto['codigo']:<8} | "
                f"{produto['nome'][:20]:<20} | "
                f"{produto['categoria'][:14]:<14} | "
                f"{produto['marca'][:12]:<12} | "
                f"R$ {produto['preco_custo']:>7.2f} | "
                f"R$ {produto['preco_venda']:>7.2f} | "
                f"{produto['quantidade']:>5}"
                )
                sleep(0.5)
        conexao.close()

def buscar():
    if validar_estoque() == 0:
        return
    conexao = conectar()
    if conexao:
        with conexao.cursor(dictionary=True) as cursor:
            id_validos = buscar_ids_validos()
            while True:
                try:
                    id_busca = input(f"Selecione um id para buscar um produto cadastrado no estoque: [0 para voltar ao submenu] ")
                    id_busca = validar_quantidade(id_busca)
                    if id_busca == 0:
                        print(f"{cores["amarelo"]}Retornando ao submenu...{cores["reset"]}")
                        sleep(0.7)
                        conexao.close()
                        return
                    if id_busca not in id_validos:
                        raise ValueError(f"{cores["vermelho"]}>> Erro! ID inválido, tente novamente com um id válido em estoque.{cores["reset"]}")
                    break
                except ValueError as erro:
                    print(erro)
            codigo_sql = "SELECT * FROM produtos WHERE id = %s"
            cursor.execute(codigo_sql, (id_busca, ))
            dados_id_busca = cursor.fetchone()
            print(f"{cores["amarelo"]}Buscando produto no estoque...{cores["reset"]}")
            sleep(0.7)
            print(f"{'CÓDIGO':<8} | {'NOME':<20} | {'CATEGORIA':<14} | {'MARCA':<12} | {'CUSTO':>10} | {'VENDA':>10} | {'QTD':>5}")
            sleep(0.5)
            print("-" * 97)
            if dados_id_busca:
                print(
                f"{dados_id_busca['codigo']:<8} | "
                f"{dados_id_busca['nome'][:20]:<20} | "
                f"{dados_id_busca['categoria'][:14]:<14} | "
                f"{dados_id_busca['marca'][:12]:<12} | "
                f"R$ {dados_id_busca['preco_custo']:>7.2f} | "
                f"R$ {dados_id_busca['preco_venda']:>7.2f} | "
                f"{dados_id_busca['quantidade']:>5}"
                )
        conexao.close()

def baixo_estoque():
    if validar_estoque() == 0:
        return
    conexao = conectar()
    if conexao:
        with conexao.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT * FROM produtos WHERE quantidade <= estoque_min")
            produtos_baixo_estoque = cursor.fetchall()
            if produtos_baixo_estoque:
                print(f"{cores["amarelo"]}Listando todos os produtos com baixo estoque...{cores["reset"]}")
                sleep(0.7)
                print(f"{'CÓDIGO':<8} | {'NOME':<20} | {'CATEGORIA':<14} | {'MARCA':<12} | {'CUSTO':>10} | {'VENDA':>10} | {'QTD':>5}")
                sleep(0.5)
                print("-" * 97)
                for produto in produtos_baixo_estoque:
                    sleep(0.5)
                    print(
                    f"{produto['codigo']:<8} | "
                    f"{produto['nome'][:20]:<20} | "
                    f"{produto['categoria'][:14]:<14} | "
                    f"{produto['marca'][:12]:<12} | "
                    f"R$ {produto['preco_custo']:>7.2f} | "
                    f"R$ {produto['preco_venda']:>7.2f} | "
                    f"{produto['quantidade']:>5}"
                    )
                    sleep(0.5)
            else:
                print(f"{cores["amarelo"]}Nenhum produto com quantidade igual ou inferior a quantidade de estoque minímo.{cores["reset"]}")
        conexao.close()

def financeiro():
    if validar_estoque() == 0:
        return
    conexao = conectar()
    if conexao:
        with conexao.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT COUNT(id) AS total, SUM(quantidade) as soma FROM produtos")
            total_produtos = cursor.fetchone()
            print(f"Quantidade de produtos: {total_produtos["total"]}.")
            sleep(0.5)
            print(f"Soma de todos os produtos em estoque: {total_produtos["soma"]}.")
            sleep(0.5)
            cursor.execute("SELECT SUM(preco_custo * quantidade) AS total FROM produtos")
            valor_investido = cursor.fetchone()
            print(f"Valor total investido no estoque: R$ {valor_investido["total"]:.2f}")
            sleep(0.5)
            cursor.execute("SELECT SUM(preco_venda * quantidade) AS total FROM produtos")
            potencial_lucro = cursor.fetchone()
            print(f"Potencial de faturamento caso tudo do estoque fosse vendido: R$ {potencial_lucro["total"]:.2f}")
            sleep(0.5)
            cursor.execute("SELECT SUM(preco_venda * quantidade) - SUM(preco_custo * quantidade) AS lucro, SUM(preco_venda - preco_custo) AS lucro_produto FROM produtos")
            valores_margem = cursor.fetchone()
            print(f"Lucro bruto estimado: R$ {valores_margem["lucro"]:.2f}")
            sleep(0.5)
            print(f"Margem de lucro por produto: R$ {valores_margem["lucro_produto"]}")
            sleep(0.5)
            print("-" * 50)
            sleep(0.5)
            print(f"""TOP 5 produtos com:
{cores["ciano"]}1.{cores["reset"]} Maiores custos de compra
{cores["ciano"]}2.{cores["reset"]} Maiores custos de venda
{cores["ciano"]}3.{cores["reset"]} Mais quantidades""")
            opcoes_ranking = {
                1: "preco_custo",
                2: "preco_venda",
                3: "quantidade"
            }
            while True:
                try:
                    opcao_usuario = input("Sua opção: [0 para voltar ao submenu] ")
                    opcao_usuario = validar_quantidade(opcao_usuario, max = 3)
                    if opcao_usuario == 0:
                        print(f"{cores["amarelo"]}Retornando ao submenu...{cores["reset"]}")
                        sleep(0.7)
                        conexao.close()
                        return
                    break
                except ValueError:
                    print(f"{cores["vermelho"]}>> Opção inválida! Por favor, tente novamente.{cores["reset"]}")
            cursor.execute(f"SELECT * FROM produtos ORDER BY {opcoes_ranking[opcao_usuario]} DESC LIMIT 5")
            resultado_ranking = cursor.fetchall()
            print(f"{cores["amarelo"]}Listando todos os produtos...{cores["reset"]}")
            sleep(0.7)
            print(f"{'CÓDIGO':<8} | {'NOME':<20} | {'CATEGORIA':<14} | {'MARCA':<12} | {'CUSTO':>10} | {'VENDA':>10} | {'QTD':>5}")
            sleep(0.5)
            print("-" * 97)
            for produto in resultado_ranking:
                print(
                f"{produto['codigo']:<8} | "
                f"{produto['nome'][:20]:<20} | "
                f"{produto['categoria'][:14]:<14} | "
                f"{produto['marca'][:12]:<12} | "
                f"R$ {produto['preco_custo']:>7.2f} | "
                f"R$ {produto['preco_venda']:>7.2f} | "
                f"{produto['quantidade']:>5}"
                )
                sleep(0.5)  
        conexao.close()
