from app.database.database import SessionLocal
from app.models.models import Aposta, CasaDeAposta

def adicionar_casa_aposta(nome):
    with SessionLocal() as session:
        try:
            casa_de_aposta = CasaDeAposta(nome=nome)
            session.add(casa_de_aposta)
            session.commit()
        except Exception as erro:
            print(f"Erro ao adicionar casa de aposta, ERRO: {erro}")
        

def listar_casas_apostas():
    with SessionLocal() as session:
        try:
            lista_casas = session.query(CasaDeAposta).all()
            return lista_casas
        except Exception as erro:
            print(f"Erro ao listar casas de aposta, ERRO: {erro}")
        

def apagar_casa_id(casa_id):
    with SessionLocal() as session:
        try:
            casa_para_apagar = session.query(CasaDeAposta).filter_by(id=casa_id).first()
            session.delete(casa_para_apagar)
            session.commit()
        except Exception as erro:
            print(f"Erro ao deletar casa no Service, Erro: {erro}")
        