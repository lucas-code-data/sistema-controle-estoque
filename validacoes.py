from database import conectar

def validar_texto(texto, campo):
    texto = texto.strip().title()
    if len(texto) <= 1:
        raise ValueError(f"{cores["vermelho"]}>> Erro! {campo} inválido, digite mais que 1 caracter.{cores["reset"]}")
    if not texto[0:2].isalpha():
        raise ValueError(f"{cores["vermelho"]}>> Erro! {campo} inválido, digite letras nos 2 primeiros dígitos.{cores["reset"]}")
    return texto

def validar_preco(valor, valor_minimo=0):
    valor = valor.strip()
    valor = valor.replace(",", ".")
    try:
        valor = float(valor)
    except ValueError:
        raise ValueError(f"{cores["vermelho"]}>> Erro! Digite apenas números válidos.{cores["reset"]}")
    if valor <= 0:
        raise ValueError(f"{cores["vermelho"]}>> Erro! Valor do produto tem que ser maior que 0.{cores["reset"]}")
    if valor < valor_minimo:
        raise ValueError(f"{cores["vermelho"]}>> Erro! O preço de venda não pode ser menor que o de compra!{cores["reset"]}")
    return round(valor, 2)

def validar_quantidade(quantidade, min=-1, max=None):
    if not quantidade:
        raise ValueError(f"{cores["vermelho"]}>> Erro! Espaço não pode ficar vázio.{cores["reset"]}")
    try:
        quantidade = int(quantidade.strip())
    except ValueError:
        raise ValueError(f"{cores["vermelho"]}>> Erro! Digite apenas números válidos.{cores["reset"]}")
    if quantidade <= min:
        raise ValueError(f"{cores["vermelho"]}>> Erro! Quantidade miníma inválida.{cores["reset"]}")
    if max is not None and quantidade > max:
        raise ValueError(f"{cores["vermelho"]}>> Erro! Quantidade máxima inválida.{cores["reset"]}")
    return quantidade

def buscar_ids_validos():
    conexao = conectar()
    if conexao:
        with conexao.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT id FROM produtos ORDER BY id")
            id_disponiveis = cursor.fetchall()
            id_validos = []
            for chave in id_disponiveis:
                id_validos.append(chave["id"])
        conexao.close()
    return id_validos

def validar_estoque():
    conexao = conectar()
    if conexao:
        with conexao.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT COUNT(id) AS quantidade FROM produtos")
            quantidade_id = cursor.fetchone()
            if quantidade_id["quantidade"] < 1:
                print(f"{cores["vermelho"]}>> Erro! Nenhum produto cadastrado em estoque até o momento.{cores["reset"]}")
                conexao.close()
                return 0
        conexao.close()

cores = {
    "fundo_branco": "\033[30;47m",
    "negrito": "\033[1m",
    "ciano": "\033[36m",
    "verde": "\033[32m",
    "amarelo": "\033[33m",
    "vermelho": "\033[31m",
    "reset": "\033[0m"
}
