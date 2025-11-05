from fastapi import FastAPI
from cadastro import cadastro_routh

app = FastAPI(title="Microserviço de Cadastro de Usuário")

# Inclui as rotas do cadastro
app.include_router(cadastro_routh)

@app.get("/")
def read_root():
    return {"message": "API está funcionando!"}


# Executar com: uvicorn main:app --reload
