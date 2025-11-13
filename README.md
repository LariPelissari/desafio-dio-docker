# 🚀 Docker: Utilização Prática no Cenário de Microsserviços

Este projeto foi desenvolvido como parte do desafio **"Docker: Utilização Prática no Cenário de Microsserviços"**, com o objetivo de aplicar na prática os conceitos de containers, isolamento de ambientes e comunicação entre microsserviços.

---

## 📦 Sobre o Projeto

A proposta é criar uma estrutura simples de microsserviços utilizando **Docker** e **Docker Compose**, com duas aplicações principais:

- **Aplicação Web (Front-end)**: interface simples em Node.js ou PHP.
- **Banco de Dados (Back-end)**: banco **MySQL** containerizado.

O objetivo é demonstrar:
- Como empacotar aplicações com Docker;
- Como configurar múltiplos serviços em containers independentes;
- Como conectar aplicações entre si via rede Docker.

---

## 🏗️ Estrutura do Projeto

O projeto é composto por três serviços principais, definidos no `docker-compose.yaml`:

| Serviço | Tecnologia | Porta Host | Descrição |
| :--- | :--- | :--- | :--- |
| `frontend` | Nginx + HTML/JS | `8080` | Serve a interface de usuário. Se comunica com o `backend` para listar e criar usuários. |
| `backend` | Flask (Python) | `5000` | API RESTful que se conecta ao MySQL e expõe endpoints para manipulação de usuários. |
| `db` | MySQL 5.7 | N/A | Banco de dados persistente que armazena os dados dos usuários. |

---
## ⚙️ Tecnologias Utilizadas

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0.3-black?style=for-the-badge&logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-5.7-00758F?style=for-the-badge&logo=mysql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2ND_EDITION-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Compose-V3-black?style=for-the-badge&logo=docker&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-Webserver-269539?style=for-the-badge&logo=nginx&logoColor=white)

---
---

#### 🔑 Configuração de Acesso ao Banco de Dados

As credenciais do banco de dados são carregadas a partir do arquivo `.env` para o `db` e o `backend`:

| Variável           | Valor        |
|--------------------|--------------|
| `MYSQL_DATABASE`   | `usuarios`   |
| `MYSQL_USER`       | `appuser`    |
| `MYSQL_PASSWORD`   | `app123`     |

---

#### 📦 Detalhes do Backend

O contêiner do **backend** é construído com base na imagem `python:3.10-slim`.  
As dependências instaladas são:

- `Flask==3.0.3`  
- `mysql-connector-python==9.0.0`

---

### ⚙️ Como Executar

Certifique-se de ter o **Docker** e o **Docker Compose** instalados em sua máquina antes de iniciar.

#### 1️⃣ Subir o Ambiente

Execute o comando abaixo para construir as imagens e iniciar todos os serviços.  
O parâmetro `--build` garante que as imagens mais recentes sejam criadas:

```bash
docker-compose up --build
```
---
#### 2️⃣ Acessar a Aplicação

Após o Docker Compose inicializar todos os serviços (aguarde alguns segundos para o MySQL e o Backend estarem prontos):

Frontend (App): http://localhost:8080

Backend (API): http://localhost:5000

A API deve retornar:

```json
{"mensagem": "API Flask está funcionando 🚀"}
```
---
#### 3️⃣ Parar o Ambiente

Para derrubar e remover os contêineres, redes e volumes criados, execute:

```bash
docker-compose down
```
---
### 🧠 Aprendizados

Durante o desenvolvimento deste projeto, foram explorados conceitos fundamentais do ecossistema Docker:

Criação e uso de imagens customizadas;

Gerenciamento de containers com Docker Compose;

Comunicação entre serviços via redes Docker;

Persistência de dados com volumes.

---

### 🧑‍💻 Autora

 Larissa Pelissari

 Desenvolvedora de Software apaixonada por criar experiências digitais inteligentes e acessíveis.

 🌐 **Conecte-se comigo:**

- 💼 [LinkedIn](https://www.linkedin.com/in/laripelissari/)  
- 📂 [GitHub](https://github.com/LariPelissari)

📜 Licença

Este projeto é distribuído sob a licença MIT.
Sinta-se à vontade para usar e adaptar como quiser!
