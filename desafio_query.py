from sqlalchemy import create_engine
from sqlalchemy import func
from sqlalchemy import Column, Integer, String, DECIMAL, ForeignKey

from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.exc import SQLAlchemyError

Banco = declarative_base()

class Fornecedor(Banco):
    __tablename__ = 'tbl_fornecedores'
    id = Column(Integer, primary_key=True)
    nome = Column(String(50), nullable=False)
    telefone = Column(String(20))
    email = Column(String(50))
    endereco = Column(String(100))
    data_cadastro = Column(String(10))

class Produto(Banco):
    __tablename__ = 'tbl_produtos'
    id = Column(Integer, primary_key=True)
    nome = Column(String(50), nullable=False)
    descricao = Column(String(200))
    preco = Column( DECIMAL)
    fornecedor_id = Column(Integer, ForeignKey('tbl_fornecedores.id'))
    
    # Estabelece a relação entre Produto e Fornecedor
    fornecedor = relationship("Fornecedor")

# MATEREALIZANDO A TABELA LOCALMENTE
## Deixa na memoria a tabela
# engine = create_engine('sqlite:///:memory:', echo=True)

## Cria um .db localmente ## echo serve para debugar em prod se remove
engine = create_engine('sqlite:///data/desafio.db', echo=True)
Banco.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

resultado = session.query(
    Fornecedor.nome,
    func.sum(Produto.preco).label('total_preco')
).join(Produto, Fornecedor.id == Produto.fornecedor_id
).group_by(Fornecedor.nome).all()

for nome, total_preco in resultado:
    print(f"Fornecedor: {nome}, Total Preço: {total_preco}")
