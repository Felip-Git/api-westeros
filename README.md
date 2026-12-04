<!-- BANNER -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0D47A1,50:1565C0,100:42A5F5&height=180&section=header&text=API%20Westeros&fontSize=42&fontColor=FFFFFF&fontAlignY=38" width="100%" />
</p>

<h1 align="center">Sistema de Gerenciamento de Westeros</h1>

<p align="center">
  API REST para gerenciamento de personagens e casas de Westeros,
  com persistência de dados, validações e documentação interativa.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-0D47A1?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-1565C0?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLModel-1976D2?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Pytest-2176D2?style=for-the-badge&logo=pytest&logoColor=white" />
</p>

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
- Util