# Sistema de Controle de Estoque

Aplicação de linha de comando desenvolvida em **Python** e **MySQL** para administrar os produtos de uma loja. O sistema reúne operações de cadastro, consulta, atualização, venda e exclusão, além de consultas para acompanhar o nível e o valor do estoque.

## Funcionalidades

### Produtos

- Cadastrar produtos com geração automática de código (`PROD1`, `PROD2` e assim por diante).
- Listar os produtos cadastrados.
- Buscar um produto pelo ID.
- Atualizar informações do produto.
- Excluir produtos com confirmação.

### Estoque e vendas

- Registrar vendas e atualizar a quantidade disponível.
- Validar a quantidade solicitada antes de concluir uma venda.
- Definir uma quantidade mínima para cada produto.
- Consultar produtos com estoque igual ou inferior ao mínimo definido, incluindo produtos sem unidades disponíveis.

### Indicadores

- Consultar a quantidade de produtos cadastrados e o total de unidades em estoque.
- Calcular o valor de custo do estoque atual.
- Estimar o faturamento caso todas as unidades disponíveis sejam vendidas pelo preço cadastrado.
- Calcular o lucro bruto estimado considerando a quantidade atual de cada produto.
- Consultar um ranking dos cinco produtos com maior preço de custo, maior preço de venda ou maior quantidade em estoque.

## Tecnologias

- **Python 3.12 ou superior** — implementação da aplicação e das regras de negócio.
- **MySQL** — armazenamento dos dados.
- **MySQL Connector/Python** — conexão entre Python e MySQL.
- **python-dotenv** — leitura das configurações armazenadas em variáveis de ambiente.

## Estrutura do projeto

```text
sistema-controle-estoque/
├── main.py
├── database.py
├── validacoes.py
├── cadastro_produtos.py
├── informacao_produtos.py
├── .env.example
├── .gitignore
└── requirements.txt
```

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Exibe o menu principal e direciona o usuário para as operações. |
| `database.py` | Configura e fornece a conexão com o MySQL. |
| `validacoes.py` | Reúne as validações de texto, preço, quantidade e estoque. |
| `cadastro_produtos.py` | Contém as operações de cadastro, atualização, venda e exclusão. |
| `informacao_produtos.py` | Contém as consultas, listagens e indicadores do estoque. |

## Requisitos

Antes de executar o projeto, tenha instalado:

- Python 3.12 ou superior.
- MySQL Server.
- Git (para clonar o repositório).

## Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/lucas-code-data/sistema-controle-estoque.git
cd sistema-controle-estoque
```

### 2. Crie e ative um ambiente virtual

No Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Instale as dependências

```bash
python -m pip install -r requirements.txt
```

### 4. Crie o banco de dados e a tabela

No MySQL Workbench ou em outro cliente MySQL, execute:

```sql
CREATE DATABASE IF NOT EXISTS sistema_estoque;

USE sistema_estoque;

CREATE TABLE IF NOT EXISTS produtos (
    id INT NOT NULL AUTO_INCREMENT,
    codigo VARCHAR(15) DEFAULT NULL,
    nome VARCHAR(100) NOT NULL,
    categoria VARCHAR(30) DEFAULT NULL,
    marca VARCHAR(30) DEFAULT NULL,
    preco_custo DECIMAL(10,2) NOT NULL,
    preco_venda DECIMAL(10,2) NOT NULL,
    quantidade INT NOT NULL,
    estoque_min INT NOT NULL DEFAULT 5,
    data_cadastro DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY codigo (codigo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

### 5. Configure as variáveis de ambiente

Crie seu arquivo `.env` usando o modelo:

```powershell
Copy-Item .env.example .env
```

Abra o `.env` e informe os dados de conexão do seu MySQL:

```env
DB_HOST=localhost
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_DATABASE=sistema_estoque
```

> **Importante:** não publique nem compartilhe o arquivo `.env`. Ele contém credenciais de acesso ao banco de dados. O `.gitignore` do projeto já está configurado para ignorá-lo.

### 6. Execute a aplicação

Com o MySQL em execução e o ambiente virtual ativado:

```bash
python main.py
```

## Objetivo do projeto

Este projeto foi desenvolvido para praticar e consolidar conhecimentos em Python e MySQL. Durante sua construção, foram trabalhados conceitos de programação modular, funções, validação de dados, tratamento de exceções, operações CRUD, consultas SQL e integração com banco de dados.

---

Desenvolvido por **Lucas Silva**

[Repositório no GitHub](https://github.com/lucas-code-data/sistema-controle-estoque)
