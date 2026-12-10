
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests

app = FastAPI(title="API Casa de Sucos")

# Armazenamento temporário dos sucos
sucos = []

# URL da API externa
FRUITYVICE_URL = "https://www.fruityvice.com/api/fruit"


# Modelo para receber os dados do suco
class Suco(BaseModel):
    nome: str
    frutas: list[str]
    tem_gosto_de: str


# Consulta uma fruta na Fruityvice
def consultar_fruta(nome: str):
    try:
        resposta = requests.get(
            f"{FRUITYVICE_URL}/{nome.lower()}",
            timeout=10
        )

        if resposta.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail=f"A fruta '{nome}' não foi encontrada."
            )

        resposta.raise_for_status()

        dados = resposta.json()

        return {
            "nome": dados["name"],
            "calorias": dados["nutritions"]["calories"],
            "acucar": dados["nutritions"]["sugar"]
        }

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Não foi possível consultar a API Fruityvice."
        )


# Calcula os valores nutricionais das frutas
def calcular_nutrientes(frutas: list[str]):
    total_calorias = 0
    total_acucar = 0

    for fruta in frutas:
        dados = consultar_fruta(fruta)

        total_calorias += dados["calorias"]
        total_acucar += dados["acucar"]

    return {
        "total_calorias": total_calorias,
        "total_acucar": round(total_acucar, 2)
    }


# 1. GET /frutas/{nome}
# Consulta informações nutricionais de uma fruta
@app.get("/frutas/{nome}")
def buscar_fruta(nome: str):
    return consultar_fruta(nome)


# 2. POST /sucos
# Cadastra um novo suco
@app.post("/sucos", status_code=201)
def cadastrar_suco(suco: Suco):

    if not suco.frutas:
        raise HTTPException(
            status_code=400,
            detail="Informe pelo menos uma fruta."
        )

    nutrientes = calcular_nutrientes(suco.frutas)

    novo_suco = {
        "id": len(sucos) + 1,
        "nome": suco.nome,
        "frutas": suco.frutas,
        "tem_gosto_de": suco.tem_gosto_de,
        "total_calorias": nutrientes["total_calorias"],
        "total_acucar": nutrientes["total_acucar"]
    }

    sucos.append(novo_suco)

    return novo_suco


# 3. GET /sucos
# Lista todos os sucos cadastrados
@app.get("/sucos")
def listar_sucos():
    return sucos


# 4. PUT /sucos/{id}
# Atualiza as frutas de um suco e recalcula os nutrientes
@app.put("/sucos/{id}")
def atualizar_suco(id: int, suco: Suco):

    suco_encontrado = None

    for item in sucos:
        if item["id"] == id:
            suco_encontrado = item
            break

    if suco_encontrado is None:
        raise HTTPException(
            status_code=404,
            detail=f"Suco com ID {id} não encontrado."
        )

    if not suco.frutas:
        raise HTTPException(
            status_code=400,
            detail="Informe pelo menos uma fruta."
        )

    nutrientes = calcular_nutrientes(suco.frutas)

    suco_encontrado["nome"] = suco.nome
    suco_encontrado["frutas"] = suco.frutas
    suco_encontrado["tem_gosto_de"] = suco.tem_gosto_de
    suco_encontrado["total_calorias"] = nutrientes["total_calorias"]
    suco_encontrado["total_acucar"] = nutrientes["total_acucar"]

    return suco_encontrado
