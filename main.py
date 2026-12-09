# API de livros

# GET, POST, PUT, DELETE

# GET - buscar ps dados dos livros (create)
# POST - adicionar novos livros (create)
# PUT - atualizar os dados dos livros (update)
#DELETE - Deletar informaçoes de livros (delete)

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

livros = {}

class Livro(BaseModel):
    nome_l: str
    autor_l: str
    ano_l: int

@app.get("/livros")
def get_livros():
    if not livros:
        return {"message": "Nao existe nenhum livro cadastrado"}
    else:
        return {"livros": livros}

# id do livro
# nome do livro
# autor do livro
# ano de lançamento do livro


@app.post("/adicionar")
def post_livros(id_l: int, livro: Livro):
    if id_l in livros:
        raise HTTPException(status_code=400, detail="livro ja cadastrado")
    else:
        livros[id_l] = livro.model_dump()
        return {"message": "Livro adicionado com sucesso"}

@app.put("/atualizar/{id_l}")
def put_livros(id_l: int, livro: Livro):
    livro = livros.get(id_l)
    if not livro:
        raise HTTPException(status_code=404, detail="Livro nao encontrado")
    else:
        livros[id_l] = livro.model_dump()
        return {"message": "Livro atualizado com sucesso"}

@app.delete("/deletar/{id_l}")
def del_l(id_l: int):
    livro = livros.get(id_l)
    if not livro:
        raise HTTPException(status_code=404, detail="Livro nao encontrado")
    else:
        del livros[id_l]
        return {"message": "Livro deletado com sucesso"}