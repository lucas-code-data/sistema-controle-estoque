from database import conectar
from time import sleep
from validacoes import validar_texto, validar_preco, validar_quantidade, buscar_ids_validos, validar_estoque, cores

def cadastrar():
    conexao = conectar()
    if conexao:
        with conexao.cursor(dictionary=True) as cursor:
            while True:
                while True:
                    try:
                        nome_prod = input("Nome do produto: ")
                        nome_prod = validar_texto(nome_prod, campo="Nome")
                        break
                    except ValueError as erro:
                        print(erro)
                while True:
                    try:
                        categ_prod = input("Categoria do produto: ")
                        categ_prod = validar_texto(categ_prod, campo="Categoria")
                        break
                    except ValueError as erro:
                        print(erro)
                while True:
                    try:
                        marca_prod = input("Marca do produto: ")
                        marca_prod = validar_texto(marca_prod, campo="Marca")
                        break
                    except ValueError as erro:
                        print(erro)
                while True:
                    try:
                        preco_compra = input("Preço em que o produto foi comprado: R$ ")
                        preco_compra = validar_preco(preco_compra)
                        break
                    except ValueError as erro:
                        print(erro)
                while True:
                    try:
                        preco_venda = input("Preço em que o produto está a venda: R$ ")
                        preco_venda = validar_preco(preco_venda, preco_compra)
                        break
                    except ValueError as erro:
                        print(erro)
                while True:
                    try:
                        quantidade_prod = input("Quantidade de produtos comprados: ")
                        quantidade_prod = validar_quantidade(quantidade_prod)
                        break
                    except ValueError as erro:
                        print(erro)
                while True:
                    try:
                        min_estoque = input("Minimo de produto para o estoque: [ MINÍMO DE 5 PRODUTOS ] ")
                        min_estoque = validar_quantidade(min_estoque, min=4)
                        break
                    except ValueError as erro:
                        print(erro)
                break
            codigo_sql = """INSERT INTO produtos (
            nome, categoria, marca, preco_custo, preco_venda, quantidade, estoque_min) VALUES(
            %s, %s, %s, %s, %s, %s, %s)"""
            dados_produtos = (nome_prod, categ_prod, marca_prod, preco_compra, preco_venda, quantidade_prod, min_estoque)
            cursor.execute(codigo_sql, dados_produtos)
            pegar_id = cursor.lastrowid
            codigo_prod = f"PROD{pegar_id}"
            codigo_sql = "UPDATE produtos SET codigo = %s WHERE id = %s"
            cursor.execute(codigo_sql, (codigo_prod, pegar_id))
            conexao.commit()
            print("Cadastrando...")
            sleep(0.8)
            print(f"{cores["verde"]}>> Produto cadastrado no estoque com sucesso! Retornando ao menu principal...{cores["reset"]}")
            sleep(0.7)
        conexao.close()

def atualizar():
    if validar_estoque() == 0:
        return
    conexao = conectar()
    if conexao:
        with conexao.cursor(dictionary=True) as cursor:
            id_validos = buscar_ids_validos()
            while True:
                try:
                    id_produto = input("Selecione o ID do produto que deseja atualizar: [0 para voltar ao menu principal] ")
                    id_produto = validar_quantidade(id_produto)
                    if id_produto == 0:
                        print(f"{cores["amarelo"]}Retornando ao menu principal...{cores["reset"]}")
                        sleep(0.7)
                        conexao.close()
                        return
                    if id_produto not in id_validos:
                        raise ValueError(f"{cores["vermelho"]}>> Erro! ID inválido, tente novamente com um id válido em estoque.{cores["reset"]}")
                    break
                except ValueError as erro:
                    print(erro)
            print(f"""{cores["ciano"]}1.{cores["reset"]} Nome
{cores["ciano"]}2.{cores["reset"]} Categoria
{cores["ciano"]}3.{cores["reset"]} Marca
{cores["ciano"]}4.{cores["reset"]} Preço de custo
{cores["ciano"]}5.{cores["reset"]} Preço de venda
{cores["ciano"]}6.{cores["reset"]} Quantidade
{cores["ciano"]}7.{cores["reset"]} Estoque minímo""")
            while True:
                try:
                    escolha_usuario = input("Selecione o que deseja alterar no produto: [0 para voltar ao menu principal] ")
                    escolha_usuario = validar_quantidade(escolha_usuario, max=7)
                    if escolha_usuario == 0:
                        print(f"{cores["amarelo"]}Retornando ao menu principal...{cores["reset"]}")
                        sleep(0.7)
                        conexao.close()
                        return
                    break
                except ValueError as erro:
                    print(erro)
            codigo_sql = "SELECT preco_custo AS valor FROM produtos WHERE id = %s"
            cursor.execute(codigo_sql, (id_produto,))
            valor_custo_produto = cursor.fetchone()["valor"]
            opcoes_atualizacao = {
                1: ("nome", "Nome", "Nome", validar_texto),
                2: ("categoria", "Categoria", "Categoria", validar_texto),
                3: ("marca", "Marca", "Marca", validar_texto),
                4: ("preco_custo", "Preço de custo", None, validar_preco),
                5: ("preco_venda", "Preço de venda", valor_custo_produto, validar_preco),
                6: ("quantidade", "Quantidade", None, validar_quantidade),
                7: ("estoque_min", "Estoque minímo", 4,  validar_quantidade)
            }
            if escolha_usuario in opcoes_atualizacao:
                coluna_sql, coluna_py, valor_campo, funcao_validacao = opcoes_atualizacao[escolha_usuario]
                while True:
                    try:
                        novo_valor = input(f"Informe o novo valor para {coluna_py.upper()}: ")
                        if valor_campo == None:
                            novo_valor = funcao_validacao(novo_valor)
                            break
                        else:
                            novo_valor = funcao_validacao(novo_valor, valor_campo)
                            break
                    except ValueError as erro:
                        print(erro)
            codigo_sql = f"UPDATE produtos SET {coluna_sql} = %s WHERE id = %s LIMIT 1"
            cursor.execute(codigo_sql, (novo_valor, id_produto))
            conexao.commit()
            print(f"{cores["amarelo"]}Atualizando produto em sistema...{cores["reset"]}")
            sleep(0.7)
            print(f"{cores["verde"]}>> Produto atualizado no estoque com sucesso! Retornando ao menu principal...{cores["reset"]}")
            sleep(0.7)
            if escolha_usuario == 4:
                print(f"{cores["amarelo"]}ATENÇÃO!!! Não foi possível retornar ao menu principal.\nAo atualizar o preço de custo do produto, será necessário atualizar o preço de venda também!!!{cores["reset"]}")
                while True:
                    try:
                        novo_preco_custo = input("Informe o novo valor para PREÇO DE VENDA: ")
                        novo_preco_custo = validar_preco(novo_preco_custo, novo_valor)
                        break
                    except ValueError as erro:
                        print(erro)
                codigo_sql = f"UPDATE produtos SET preco_venda = %s WHERE id = %s LIMIT 1"
                cursor.execute(codigo_sql, (novo_preco_custo, id_produto))
                conexao.commit()
                print(f"{cores["amarelo"]}Atualizando produto em sistema...{cores["reset"]}")
                sleep(0.7)
                print(f"{cores["verde"]}>> Preço de venda atualizado no estoque com sucesso! Retornando ao menu principal...{cores["reset"]}")
                sleep(0.7)
        conexao.close()

def vender():
    if validar_estoque() == 0:
        return
    conexao = conectar()
    if conexao:
        with conexao.cursor(dictionary=True) as cursor:
            id_validos = buscar_ids_validos()
            while True:
                try:
                    id_produto = input("Selecione o ID do produto que deseja vender: [0 para voltar ao menu principal] ")
                    id_produto = validar_quantidade(id_produto)
                    if id_produto == 0:
                        print(f"{cores["amarelo"]}Retornando ao menu principal...{cores["reset"]}")
                        sleep(0.7)
                        conexao.close()
                        return
                    if id_produto not in id_validos:
                        raise ValueError(f"{cores["vermelho"]}>> Erro! ID inválido, tente novamente com um id válido em estoque.{cores["reset"]}")
                    break
                except ValueError as erro:
                    print(erro)
            codigo_sql = "SELECT nome, quantidade, preco_venda, estoque_min FROM produtos WHERE id = %s"
            cursor.execute(codigo_sql, (id_produto, ))
            informacoes_produto = cursor.fetchone()
            while True:
                try:
                    confirmacao_produto = input(f"Deseja vender o produto [{informacoes_produto["nome"]}]? [S/N] ").strip().upper()[0]
                    if confirmacao_produto not in ("S", "N"):
                        raise ValueError(f"{cores["vermelho"]}>> Erro! Digite apenas S para sim ou N para não.{cores["reset"]}")
                    break
                except ValueError as erro:
                    print(erro)
            if confirmacao_produto == "N":
                print(f"{cores["amarelo"]}Retornando ao menu principal...{cores["reset"]}")
                sleep(0.6)
                conexao.close()
                return
            if informacoes_produto["quantidade"] == 0:
                print(f"{cores["amarelo"]}0 produtos no estoque para venda! Retornando ao menu principal...{cores["reset"]}")
                sleep(0.7)
                conexao.close()
                return
            while True:
                try:
                    quantidade_venda = input(f"""<< Quantidade do produto em estoque {informacoes_produto["quantidade"]} unidades. >>
Informe a quantidade de produto que deseja vendar por favor: """)
                    quantidade_venda = validar_quantidade(quantidade_venda, min=0, max=informacoes_produto["quantidade"])
                    if quantidade_venda == informacoes_produto["quantidade"]:
                        while True:
                            try:   
                                confirmacao_venda_full = input("Tem certeza que deseja vender todo o estoque? [S/N] ").strip().upper()[0]
                                if confirmacao_venda_full not in ("S", "N"):
                                    raise ValueError(f"{cores["vermelho"]}>> Erro! Digite apenas S para sim ou N para não.{cores["reset"]}")
                                break
                            except ValueError as erro:
                                print(erro)
                        if confirmacao_venda_full == "S":
                            print(f"{cores["amarelo"]}Vendendo todo o estoque{cores["reset"]}")
                            sleep(0.7)
                            break
                        else:
                            print(f"{cores["amarelo"]}Por favor, informe novamente a quantidade de produto...{cores["reset"]}")
                    else:
                        print(f"{cores["amarelo"]}Vendendo produto{cores["reset"]}")
                        sleep(0.7)
                        break
                except ValueError as erro:
                    print(erro)
            codigo_sql = "UPDATE produtos SET quantidade = quantidade - %s WHERE id = %s"
            cursor.execute(codigo_sql, (quantidade_venda, id_produto))
            conexao.commit()
            print(f"{cores["verde"]}Venda realizada com sucesso! Retornando ao menu principal...{cores["reset"]}")
            sleep(0.7)
        conexao.close()

def excluir():
    if validar_estoque() == 0:
        return
    conexao = conectar()
    if conexao:
        with conexao.cursor(dictionary=True) as cursor:
            id_validos = buscar_ids_validos()
            while True:
                try:
                    pergunta_id = input("Informe o ID do produto que deseja excluir do estoque: [0 para voltar ao menu principal] ")
                    pergunta_id = validar_quantidade(pergunta_id)
                    if pergunta_id == 0:
                        print(f"{cores["amarelo"]}Retornando ao menu principal...{cores["reset"]}")
                        sleep(0.7)
                        conexao.close()
                        return
                    if pergunta_id not in id_validos:
                        raise ValueError(f"{cores["vermelho"]}>> Erro! ID inválido, tente novamente com um id válido em estoque.{cores["reset"]}")
                    break
                except ValueError as erro:
                    print(erro)
            codigo_sql = "SELECT id, nome, quantidade FROM produtos WHERE id = %s"
            cursor.execute(codigo_sql, (pergunta_id, ))
            informacoes_produto = cursor.fetchone()
            while True:
                try:
                    confirmar_exclusao1 = input(f"Deseja excluir o produto ID: {informacoes_produto["id"]} Nome: {informacoes_produto["nome"]} Quantidade: {informacoes_produto["quantidade"]}? [S/N] ").strip().upper()[0]
                    if confirmar_exclusao1 not in ("S", "N"):
                        raise ValueError(f"{cores["vermelho"]}>> Erro! Digite apenas S para sim ou N para não.{cores["reset"]}")
                    if confirmar_exclusao1 == "S":
                        while True:
                            try:
                                confirmar_exclusao2 = input("Digite 'EXCLUIR' para deletar o produto do estoque: ").strip().upper()
                                if confirmar_exclusao2 != "EXCLUIR":
                                    raise ValueError(f"{cores["vermelho"]}>> Erro! palavra inválida.{cores["reset"]}")
                                break
                            except ValueError as erro:
                                print(erro)
                        codigo_sql = "DELETE FROM produtos WHERE id = %s"
                        cursor.execute(codigo_sql, (pergunta_id, ))
                        conexao.commit()
                        print(f"{cores["amarelo"]}EXCLUINDO...{cores["reset"]}")
                        sleep(0.7)
                        print(f"{cores["verde"]}Produto excluido do estoque com sucesso! Retornando ao menu principal...{cores["reset"]}")
                        sleep(0.7)
                    else:
                        print(f"{cores["amarelo"]}Retornando ao menu principal...{cores["reset"]}")
                        sleep(0.7)
                    break
                except ValueError as erro:
                    print(erro)
        conexao.close()
