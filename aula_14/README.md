# 🍹 API Casa de Sucos

* Por motivos de familiaridade, utilizei Postman em vez do Swagger.

API REST desenvolvida em Python utilizando FastAPI, com integração à API pública [Fruityvice](https://www.fruityvice.com/) para consultar informações nutricionais de frutas e realizar o cadastro de sucos.

## 📋 Descrição

O projeto consiste em uma API para gerenciamento de uma Casa de Sucos. A aplicação permite consultar informações nutricionais de frutas, cadastrar sucos, calcular seus valores nutricionais e listar os sucos cadastrados.

As informações nutricionais são obtidas através da API Fruityvice, considerando uma porção de **100 gramas de cada fruta**.

### Tecnologias utilizadas

- **Python:** linguagem de programação.
- **FastAPI:** framework para desenvolvimento da API REST.
- **Uvicorn:** servidor para execução da aplicação.
- **Requests:** biblioteca para realizar requisições HTTP.
- **Pydantic:** validação dos dados recebidos pela API.
- **Fruityvice API:** serviço externo para consulta de informações nutricionais.

## 🚀 Funcionalidades e endpoints

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/frutas/{nome}` | Consulta informações nutricionais de uma fruta. |
| POST | `/sucos` | Cadastra um novo suco e calcula seus valores nutricionais. |
| GET | `/sucos` | Lista todos os sucos cadastrados. |
| PUT | `/sucos/{id}` | Atualiza um suco e recalcula seus valores nutricionais. |

### 1. Consultar fruta

**GET** `/frutas/{nome}`

Consulta uma fruta na Fruityvice e retorna seu nome, calorias e açúcar, com os campos apresentados em português.

Exemplo de resposta:

```json
{
  "nome": "Banana",
  "calorias": 96,
  "acucar": 17.2
}
```

### 2. Cadastrar suco

**POST** `/sucos`

Recebe o nome do suco, uma lista de frutas e uma descrição de seu gosto.

A aplicação consulta cada fruta na Fruityvice, soma as calorias e o açúcar e armazena o resultado.

Exemplo de requisição:

```json
{
  "nome": "Vitamina Tropical",
  "frutas": ["banana", "strawberry"],
  "tem_gosto_de": "Tamarindo"
}
```

### 3. Listar sucos

**GET** `/sucos`

Retorna todos os sucos cadastrados, incluindo suas respectivas informações nutricionais.

### 4. Atualizar suco

**PUT** `/sucos/{id}`

Atualiza os dados de um suco existente, consulta novamente as frutas informadas e recalcula os valores nutricionais.

## ⚙️ Instruções de execução

### Pré-requisitos

- Python 3.10 ou superior.
- Pip instalado.
- Conexão com a internet para acessar a API Fruityvice.

### 1. Criar um ambiente virtual

```bash
python -m venv venv
```

Ative o ambiente virtual:

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 2. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 3. Executar a aplicação

```bash
uvicorn main:app --reload
```

Após iniciar o servidor, a API estará disponível em:

`http://127.0.0.1:8000`

## 📖 Documentação da API

O FastAPI disponibiliza uma documentação interativa automática através do Swagger UI.

Com a aplicação em execução, acesse:

`http://127.0.0.1:8000/docs`

Por meio dessa interface, é possível visualizar, executar e testar todas as rotas disponíveis.

## 🧪 Testes com Postman

Também é possível testar os endpoints utilizando o Postman.

Endereço base:

```text
http://127.0.0.1:8000
```

Exemplos de requisições:

- `GET /frutas/banana`
- `POST /sucos`
- `GET /sucos`
- `PUT /sucos/1`

Para as requisições POST e PUT, selecione **Body → raw → JSON** e informe os dados no formato JSON.

## ⚠️ Tratamento de erros

A aplicação contempla tratamento de erros para situações como:

- Fruta não encontrada na API Fruityvice: HTTP 404.
- Suco não encontrado: HTTP 404.
- Cadastro sem frutas: HTTP 400.
- Falha na comunicação com a API externa: HTTP 502.

## 💾 Armazenamento de dados

Os sucos cadastrados são armazenados temporariamente em uma lista Python em memória.

Isso significa que os registros permanecem disponíveis enquanto a aplicação estiver em execução, mas são perdidos quando o servidor é reiniciado.

---

**Projeto acadêmico** desenvolvido como atividade prática de integração e desenvolvimento de APIs REST utilizando Python e FastAPI.