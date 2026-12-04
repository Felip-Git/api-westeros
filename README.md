\<!-- BANNER -->

\<p align="center">   \<img src="[https://capsule-render.vercel.app/api?type=waving&color=0:0D47A1,50:1565C0,100:42A5F5&height=180&section=header&text=API%20Westeros&fontSize=42&fontColor=FFFFFF&fontAlignY=38](https://capsule-render.vercel.app/api?type=waving\&color=0:0D47A1,50:1565C0,100:42A5F5\&height=180\&section=header\&text=API%20Westeros\&fontSize=42\&fontColor=FFFFFF\&fontAlignY=38)" width="100%" /> \</p>

\<h1 align="center">Sistema de Gerenciamento de Westeros\</h1>

\<p align="center">   API REST para gerenciamento de personagens e casas de Westeros,   com persistência de dados, validações e documentação interativa. \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-0D47A1?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-0D47A1?style=for-the-badge\&logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/FastAPI-1565C0?style=for-the-badge&logo=fastapi&logoColor=white](https://img.shields.io/badge/FastAPI-1565C0?style=for-the-badge\&logo=fastapi\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/SQLModel-1976D2?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/SQLModel-1976D2?style=for-the-badge\&logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge\&logo=sqlite\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Pytest-2176D2?style=for-the-badge&logo=pytest&logoColor=white](https://img.shields.io/badge/Pytest-2176D2?style=for-the-badge\&logo=pytest\&logoColor=white)" /> \</p>

---

## 📌 Sobre o projeto

A **API Westeros** é uma aplicação REST desenvolvida com Python e FastAPI para organizar e gerenciar informações sobre personagens e casas do universo de Westeros.

O projeto simula um sistema utilizado pelos meistres da Cidadela, permitindo cadastrar, consultar, atualizar e remover personagens, além de administrar as casas às quais pertencem.

A aplicação utiliza SQLite para armazenamento dos dados, SQLModel para o mapeamento objeto-relacional e Pydantic para validação das informações recebidas.

## 🎯 Objetivo

Desenvolver uma API para centralizar o gerenciamento de personagens e casas de Westeros, aplicando conceitos de desenvolvimento de APIs REST, modelagem de dados, relacionamento entre entidades, validação de informações e testes automatizados.

## ⚙️ Funcionalidades

### Gerenciamento de personagens

- Cadastro de personagens.
- Consulta de um personagem específico.
- Listagem de personagens cadastrados.
- Atualização dos dados de personagens.
- Exclusão de personagens.
- Associação de personagens às respectivas casas.

### Gerenciamento de casas

- Cadastro de casas.
- Consulta de casas específicas.
- Listagem de casas cadastradas.
- Exclusão de casas.
- Validação para impedir a exclusão de casas que possuem personagens vinculados.

### Validação e organização dos dados

- Validação de campos obrigatórios com Pydantic.
- Verificação de idade e identificadores.
- Validação da existência da casa informada no cadastro de personagens.
- Tratamento de erros com códigos de resposta HTTP.
- Prevenção de cadastros duplicados de casas.

### Relacionamento e banco de dados

- Relacionamento de um para muitos entre casas e personagens.
- Persistência de dados utilizando SQLite.
- Criação automática das tabelas durante a inicialização.
- Integração com SQLModel para operações no banco de dados.

### Paginação e testes

- Paginação da listagem de personagens com `offset` e `limit`.
- Limitação da quantidade de registros por consulta.
- Testes automatizados com Pytest.
- Utilização de banco de dados em memória para isolamento dos testes.

### Documentação

- Documentação automática com Swagger UI.
- Documentação alternativa com ReDoc.
- Exemplos de requisições e respostas.
- Organização dos endpoints por entidades.

---

## 🧰 Tecnologias utilizadas

| Tecnologia   | Aplicação no projeto                       |
| ------------ | ------------------------------------------ |
| Python       | Linguagem principal                        |
| FastAPI      | Desenvolvimento da API REST                |
| SQLModel     | Modelagem e interação com o banco de dados |
| SQLite       | Banco de dados relacional                  |
| Pydantic     | Validação e estruturação dos dados         |
| SQLAlchemy   | Camada de persistência e consultas         |
| Pytest       | Testes automatizados                       |
| HTTPX        | Cliente HTTP utilizado nos testes          |
| Uvicorn      | Servidor de execução da aplicação          |
| Git e GitHub | Versionamento do projeto                   |

---

## 🗂️ Estrutura do projeto

```text
api-westeros/
│
├── app/
│   ├── database/
│   │   ├── __init__.py
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── casa.py
│   │   └── personagem.py
│   │
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── casas.py
│   │   └── personagens.py
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── casa.py
│   │   └── personagem.py
│   │
│   ├── __init__.py
│   └── main.py
│
├── tests/
│   ├── __init__.py
│   └── test_personagens.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 Como executar localmente

### 1. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Entre na pasta do projeto

```bash
cd api-westeros
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

Ative o ambiente virtual no Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Execute a aplicação

```bash
uvicorn app.main:app --reload
```

A API estará disponível em:

```text
http://127.0.0.1:8000
```

**Importante:** o banco de dados SQLite é criado automaticamente durante a inicialização da aplicação. Não é necessário configurar um servidor de banco de dados externo.

---

## 📖 Documentação da API

A aplicação utiliza os recursos de documentação automática do FastAPI, permitindo visualizar os endpoints, consultar os parâmetros e executar requisições diretamente pelo navegador.

| Documentação | Endereço                      |
| ------------ | ----------------------------- |
| Swagger UI   | `http://127.0.0.1:8000/docs`  |
| ReDoc        | `http://127.0.0.1:8000/redoc` |

---

## 🔗 Endpoints disponíveis

### Personagens

| Método | Endpoint                       | Descrição            |
| ------ | ------------------------------ | -------------------- |
| POST   | `/personagens/`                | Cadastrar personagem |
| GET    | `/personagens/`                | Listar personagens   |
| GET    | `/personagens/{personagem_id}` | Consultar personagem |
| PUT    | `/personagens/{personagem_id}` | Atualizar personagem |
| DELETE | `/personagens/{personagem_id}` | Excluir personagem   |

### Casas

| Método | Endpoint           | Descrição      |
| ------ | ------------------ | -------------- |
| POST   | `/casas/`          | Cadastrar casa |
| GET    | `/casas/`          | Listar casas   |
| GET    | `/casas/{casa_id}` | Consultar casa |
| DELETE | `/casas/{casa_id}` | Excluir casa   |

---

## 📝 Exemplos de utilização

### Cadastrar uma casa

**POST** `/casas/`

```json
{
  "nome": "Stark",
  "lema": "O inverno está chegando",
  "regiao": "Norte"
}
```

### Cadastrar um personagem

**POST** `/personagens/`

```json
{
  "nome": "Eddard Stark",
  "casa_id": 1,
  "titulo": "Lorde de Winterfell",
  "idade": 35,
  "vivo": true
}
```

O campo `casa_id` deve corresponder ao identificador de uma casa previamente cadastrada.

### Consultar personagens com paginação

**GET** `/personagens/`

A listagem permite controlar a quantidade de registros retornados por meio de dois parâmetros:

| Parâmetro | Descrição                                 | Padrão |
| --------- | ----------------------------------------- | ------ |
| `offset`  | Quantidade de registros ignorados         | 0      |
| `limit`   | Quantidade máxima de registros retornados | 10     |

Exemplo:

```text
GET /personagens/?offset=0&limit=5
```

O sistema permite consultas de até 100 personagens por requisição.

---

## 🧪 Testes automatizados

O projeto possui testes automatizados desenvolvidos com Pytest, utilizando um banco de dados SQLite em memória para garantir o isolamento das operações durante a execução dos testes.

Para executar os testes:

```bash
pytest -v
```

**Resultado obtido durante o desenvolvimento:**

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Testes-15%20passed-0D47A1?style=for-the-badge&logo=pytest&logoColor=white](https://img.shields.io/badge/Testes-15%20passed-0D47A1?style=for-the-badge\&logo=pytest\&logoColor=white)" />
\</p>

Os testes contemplam operações de cadastro, consulta, atualização, exclusão, validações, paginação e relacionamento entre personagens e casas.

---

## 🏗️ Modelagem dos dados

O sistema possui duas entidades principais:

**Casa**

Armazena as informações das casas de Westeros, incluindo nome, lema e região.

**Personagem**

Armazena os dados dos personagens, como nome, título, idade e situação (vivo ou não), além da referência à casa à qual pertence.

### Relacionamento entre entidades

O relacionamento implementado é de um para muitos (1\:N):

- Uma casa pode possuir vários personagens.
- Cada personagem está associado a uma única casa.
- A associação é realizada por meio do campo `casa_id`.

---

## 📊 Aprendizados e aplicações práticas

O desenvolvimento deste projeto permitiu aplicar conceitos importantes de desenvolvimento de software e engenharia de dados:

- Desenvolvimento de APIs REST com FastAPI.
- Organização de projetos Python em módulos.
- Criação e gerenciamento de rotas e endpoints.
- Modelagem de dados e relacionamentos relacionais.
- Integração entre aplicação e banco de dados SQLite.
- Validação de dados com Pydantic.
- Implementação de operações CRUD.
- Tratamento de exceções e respostas HTTP.
- Paginação de resultados.
- Desenvolvimento de testes automatizados.
- Documentação de APIs com Swagger e ReDoc.
- Utilização de Git e GitHub para versionamento.

## 🔮 Possíveis evoluções

O projeto pode evoluir com a implementação de autenticação, filtros de pesquisa, atualização parcial de registros, novos relacionamentos entre entidades e ampliação da cobertura de testes.

---

## 👨‍💻 Desenvolvedor

**Felipe Martins**

Estudante de Análise e Desenvolvimento de Sistemas no IFSul, com interesse em desenvolvimento de sistemas, análise de dados e automação de processos.

\<p align="left">
&#x20; \<a href="[https://www.linkedin.com/in/felipe-martins-b62714237/](https://www.linkedin.com/in/felipe-martins-b62714237/)">
&#x20;   \<img src="[https://img.shields.io/badge/LinkedIn-0D47A1?style=for-the-badge&logo=linkedin&logoColor=white](https://img.shields.io/badge/LinkedIn-0D47A1?style=for-the-badge\&logo=linkedin\&logoColor=white)" />
&#x20; \</a>
&#x20; \<a href="[https://github.com/Felip-Git](https://github.com/Felip-Git)">
&#x20;   \<img src="[https://img.shields.io/badge/GitHub-1565C0?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-1565C0?style=for-the-badge\&logo=github\&logoColor=white)" />
&#x20; \</a>
\</p>

\<p align="center">
&#x20; Desenvolvido com Python, organização e foco em soluções tecnológicas. 🐉
\</p>

\<p align="center">
&#x20; \<img src="[https://capsule-render.vercel.app/api?type=waving&color=0:42A5F5,50:1565C0,100:0D47A1&height=100&section=footer](https://capsule-render.vercel.app/api?type=waving\&color=0:42A5F5,50:1565C0,100:0D47A1\&height=100\&section=footer)" width="100%" />
\</p>
