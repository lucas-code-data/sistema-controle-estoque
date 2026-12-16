# Sistema de Controle de Estoque

Aplicação de terminal desenvolvida em **Python** e **MySQL** para administrar produtos e acompanhar informações de estoque. O sistema reúne operações de cadastro, consulta, atualização, venda e exclusão, além de consultas para visualizar os níveis e os valores dos produtos armazenados.

![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-Terminal-555555)

## Visão geral

O projeto simula as operações básicas de estoque de uma pequena loja. Cada produto possui informações como nome, categoria, marca, preços de custo e venda, quantidade disponível e limite mínimo de estoque.

Os dados são armazenados em um banco de dados MySQL, enquanto o Python executa as regras de negócio e apresenta as opções por meio de um menu interativo no terminal.

## Funcionalidades

### Gerenciamento de produtos

- Cadastrar produtos com código gerado automaticamente no formato `PROD` + ID do registro.
- Listar todos os produtos cadastrados.
- Buscar um produto pelo ID.
- Atualizar as informações de um produto.
- Excluir produtos mediante confirmação.

### Controle de estoque

- Registrar vendas e atualizar a quantidade disponível.
- Validar a quantidade disponível antes de concluir uma venda.
- Definir uma quantidade mínima para cada produto.
- Consultar produtos com quantidade igual ou inferior ao estoque mínimo, incluindo produtos sem unidades disponíveis.

### Consultas e indicadores

- Consultar a quantidade de produtos cadastrados e a soma das unidades em estoque.
- Calcular o valor de custo representado pelo estoque atual.
- Estimar o faturamento potencial considerando a venda de todas as unidades disponíveis.
- Calcular o lucro bruto estimado sobre o estoque atual.
- Consultar um ranking dos cinco primeiros produtos por preço de custo, preço de venda ou quantidade em estoque.

> **Observação:** os valores financeiros são estimativas calculadas com base nos preços e nas quantidades atualmente cadastrados. O projeto não mantém um histórico contábil de compras ou vendas.

## Tecnologias utilizadas

- **Python 3.12 ou superior** — lógica da aplicação e regras de negócio.
- **MySQL** — armazenamento dos dados.
- **MySQL Connector/Python** — conexão entre Python e MySQL.
- **python-dotenv** — leitura das configurações armazenadas em variáveis de ambiente.

## Estrutura do projeto

```text
sistema-controle-estoque/
├── main.py                  # Menu principal e navegação
├── database.py              # Conexão com o MySQL
├── validacoes.py            # Validações e verificações do estoque
├── cadastro_produtos.py     # Cadastro, atualização, vendas e exclusão
├── informacao_produtos.py   # Listagens, buscas e indicadores
├── .env.example             # Modelo das variáveis de ambiente
├── .gitignore               # Arquivos e pastas ignorados pelo Git
└── requirements.txt         # Dependências Python
```

## Requisitos

Antes de executar o projeto, tenha instalado:

- Python 3.12 ou superior.
- MySQL Server.
- Git, para clonar o repositório.

## Instalação e execução

### 1. Clonar o repositório

```bash
git clone https://github.com/lucas-code-data/sistema-controle-estoque.git
cd sistema-controle-estoque
```

### 2. Criar e ativar um ambiente virtual

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux ou macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

Com o ambiente virtual ativado, execute:

```bash
python -m pip install -r requirements.txt
```

### 4. Criar o banco de dados e a tabela

Com o MySQL Server em execução, abra o MySQL Workbench ou outro cliente MySQL e execute:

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

A coluna `codigo` aceita `NULL` inicialmente porque o cadastro primeiro insere o produto, recupera o ID gerado pelo MySQL e, em seguida, atualiza o registro com o código correspondente. A restrição `UNIQUE` impede a repetição de códigos não nulos.

### 5. Configurar as variáveis de ambiente

Crie seu arquivo `.env` a partir do modelo disponibilizado no repositório.

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

**Linux ou macOS:**

```bash
cp .env.example .env
```

Abra o arquivo `.env` e informe os dados de conexão do seu MySQL:

```env
DB_HOST=localhost
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_DATABASE=sistema_estoque
```

> **Importante:** não compartilhe nem envie o arquivo `.env` ao GitHub. Ele contém credenciais privadas. O `.gitignore` do projeto está configurado para ignorá-lo.

### 6. Executar a aplicação

Com o ambiente virtual ativado, o MySQL em execução, o banco criado e as variáveis configuradas, execute:

```bash
python main.py
```

O menu principal será exibido no terminal e permitirá acessar as operações disponíveis.

## Objetivo de aprendizagem

Este projeto foi desenvolvido para praticar e consolidar conhecimentos em Python e MySQL, especialmente:

- Programação modular e organização de responsabilidades.
- Criação e reutilização de funções.
- Validação de entradas e tratamento de exceções.
- Operações CRUD (*Create, Read, Update e Delete*).
- Consultas SQL, filtros, ordenação e funções de agregação.
- Integração de uma aplicação Python com um banco de dados relacional.
- Implementação de regras de negócio para controle de estoque.

## Autor

**Lucas Silva**

- GitHub: [@lucas-code-data](https://github.com/lucas-code-data)
- Repositório: [sistema-controle-estoque](https://github.com/lucas-code-data/sistema-controle-estoque)
