import sqlalchemy
from sqlalchemy import Column,String,Integer, ForeignKey,Float,Boolean,DateTime
from ..database.database import *
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class CasaDeAposta(Base):
    __tablename__ = "CasaDeAposta"
    id = Column(Integer, primary_key=True)
    nome = Column("nome", String, unique=True)
    apostas = relationship("Aposta", back_populates="casa")

    

class Aposta(Base):
    __tablename__ = "Apostas"
    id = Column(Integer, primary_key=True)
    evento = Column(String)
    mercado = Column("mercado", String)
    stake = Column("stake", Float)
    odd = Column("odd", Float)
    status = Column("status", String)
    data_aposta = Column("data_aposta", DateTime)
    casa_id = Column("casa_id", ForeignKey("CasaDeAposta.id"))
    casa = relationship("CasaDeAposta", back_populates="apostas")

    
def Criar_tabelas():
    Base.metadata.create_all(bind=engine)
