# Este desafio focará na criação de duas tabelas relacionadas, Produto e Fornecedor,
#  utilizando SQLAlchemy. Cada produto terá um fornecedor associado, demonstrando o uso 
# de chaves estrangeiras para estabelecer relações entre tabelas. Além disso, você realizará 
# inserções nessas tabelas para praticar a manipulação de dados.

from sqlalchemy import create_engine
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

# Inserindo fornecedores
try:
    with Session() as session:
        fornecedores = [
            Fornecedor(nome="Fornecedor A", telefone="12345678", email="contato@a.com", endereco="Endereço A"),
            Fornecedor(nome="Fornecedor B", telefone="87654321", email="contato@b.com", endereco="Endereço B"),
            Fornecedor(nome="Fornecedor C", telefone="12348765", email="contato@c.com", endereco="Endereço C"),
            Fornecedor(nome="Fornecedor D", telefone="56781234", email="contato@d.com", endereco="Endereço D"),
            Fornecedor(nome="Fornecedor E", telefone="43217865", email="contato@e.com", endereco="Endereço E")
        ]

        session.add_all(fornecedores)
        session.commit()
except SQLAlchemyError as e: # Capturando exceçoes do SQLAlchemy
    print(f"Erro ao inserir fornecedores: {e}")

# Inserindo produtos
try:
    with Session() as session:
        produtos = [
            Produto(nome="Produto 1", descricao="Descrição do Produto 1", preco=100, fornecedor_id=1),
            Produto(nome="Produto 2", descricao="Descrição do Produto 2", preco=200, fornecedor_id=2),
            Produto(nome="Produto 3", descricao="Descrição do Produto 3", preco=300, fornecedor_id=3),
            Produto(nome="Produto 4", descricao="Descrição do Produto 4", preco=400, fornecedor_id=4),
            Produto(nome="Produto 5", descricao="Descrição do Produto 5", preco=500, fornecedor_id=5)
        ]

        session.add_all(produtos)
        session.commit()
except SQLAlchemyError as e: # Capturando exceçoes do SQLAlchemy
    print(f"Erro ao inserir produtos: {e}")
