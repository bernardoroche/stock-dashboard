from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base

# Cria todas as tabelas no banco automaticamente
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Stock Portfolio Tracker",
    description="API para gerenciar portfólio de ações",
    version="1.0.0"
)

# Permite o frontend React conversar com a API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rota de teste — só pra confirmar que a API está rodando
@app.get("/")
def root():
    return {"message": "Stock Portfolio Tracker API is running!"}