# API de livros

# GET, POST, PUT, DELETE

# GET - buscar ps dados dos livros (create)
# POST - adicionar novos livros (create)
# PUT - atualizar os dados dos livros (update)
#DELETE - Deletar informaçoes de livros (delete)

from fastapi import FastAPI, HTTPException

app = FastAPI()

livros = {}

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
def post_livros(id_l: int, nome_l: str, autor_l: str, ano_l: int):
    if id_l in livros:
        raise HTTPException(status_code=400, detail="livro ja cadastrado")
    else:
        livros[id_l] = {"nome": nome_l, "autor": autor_l, "ano": ano_l}
        return {"message": "Livro adicionado com sucesso"}

@app.put("/atualizar/{id_l}")
def put_livros(id_l: int, nome_l: str, autor_l: str, ano_l: int):
    livro = livros.get(id_l)
    if not livro:
        raise HTTPException(status_code=404, detail="Livro nao encontrado")
    else:
        if nome_l:
            livro["nome"] = nome_l
        if autor_l:
            livro["autor"] = autor_l
        if ano_l:
            livro["ano"] = ano_l
        return {"message": "Livro atualizado com sucesso"}

@app.delete("/deletar/{id_l}")
def del_l(id_l: int):
    livro = livros.get(id_l)
    if not livro:
        raise HTTPException(status_code=404, detail="Livro nao encontrado")
    else:
        del livros[id_l]
        return {"message": "Livro deletado com sucesso"}