Sistema de Controle de Estoque

Aplicação desenvolvida em Python e MySQL para gerenciamento de estoque de produtos. O sistema permite realizar operações de cadastro, atualização, consulta, vendas e exclusão de produtos, além de fornecer informações sobre os níveis de estoque e indicadores financeiros.

Funcionalidades

Gerenciamento de produtos

Cadastro de produtos com geração automática de código identificador.

Atualização das informações dos produtos.

Busca de produtos pelo ID.

Listagem de todos os produtos cadastrados.

Exclusão de produtos com confirmação.

Controle de estoque

Registro de vendas com atualização automática da quantidade disponível.

Identificação de produtos com estoque baixo ou zerado.

Definição de quantidade mínima para cada produto.

Validação da quantidade disponível antes de realizar uma venda.

Informações e indicadores

Consulta da quantidade total de produtos cadastrados.

Cálculo do valor investido no estoque com base nos preços de custo.

Estimativa do faturamento potencial caso todo o estoque seja vendido.

Cálculo do lucro bruto estimado.

Ranking dos cinco produtos com maiores preços de custo, preços de venda ou quantidades em estoque.

Tecnologias utilizadas

Python: desenvolvimento da aplicação e implementação das regras de negócio.

MySQL: armazenamento e gerenciamento dos dados.

MySQL Connector/Python: integração entre Python e MySQL.

Python-dotenv: gerenciamento das variáveis de ambiente.

Estrutura do projeto

sistema-controle-estoque/
│
├── main.py
├── database.py
├── validacoes.py
├── cadastro_produtos.py
├── informacao_produtos.py
│
├── .env.example
├── .gitignore
└── requirements.txt

Descrição dos arquivos:

Arquivo

Responsabilidade

main.py

Menu principal e navegação do sistema.

database.py

Estabelece a conexão com o MySQL.

validacoes.py

Centraliza as funções de validação e verificações do estoque.

cadastro_produtos.py

Gerencia cadastro, atualização, vendas e exclusão de produtos.

informacao_produtos.py

Realiza consultas, listagens e cálculos de indicadores.

Instalação e configuração

1. Clone o repositório

git clone https://github.com/lucas-code-data/sistema-controle-estoque.git

Entre na pasta do projeto:

cd sistema-controle-estoque

2. Crie um ambiente virtual

python -m venv .venv

Ative o ambiente virtual no Windows PowerShell:

.\.venv\Scripts\Activate.ps1

3. Instale as dependências

python -m pip install -r requirements.txt

4. Configure o banco de dados

Certifique-se de que o MySQL Server esteja instalado e em execução.

Crie o banco de dados e a tabela executando o seguinte script no MySQL Workbench:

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

5. Configure as variáveis de ambiente

Crie seu arquivo .env a partir do modelo disponibilizado:

Copy-Item .env.example .env

Abra o arquivo .env e informe suas credenciais do MySQL:

DB_HOST=localhost
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_DATABASE=sistema_estoque

Importante: o arquivo .env contém informações privadas e não deve ser compartilhado ou enviado ao GitHub.

6. Execute a aplicação

Com o ambiente virtual ativado e o banco de dados configurado, execute:

python main.py

Objetivo do projeto

Este projeto foi desenvolvido com o objetivo de praticar e consolidar conhecimentos em Python e MySQL, explorando conceitos como programação modular, funções, validação de dados, tratamento de exceções, operações CRUD, consultas SQL e integração com banco de dados.

O desenvolvimento também permitiu trabalhar com regras de negócio relacionadas ao controle de estoque e à obtenção de informações gerenciais.

Desenvolvido por Lucas Silva

GitHub