from dotenv import load_dotenv
from zeep import Client
import os

# carrega as variáveis do .env
load_dotenv(".env", override=True)

# caminho do wsdl
WSDL = "sei.wsdl"

# lê as variáveis de ambiente
SIGLA_SISTEMA = os.getenv("SIGLA_SISTEMA")
IDENT_SERVICO = os.getenv("IDENT_SERVICO")
ID_UNIDADE = os.getenv("ID_UNIDADE")


# validações
if not SIGLA_SISTEMA:
    raise ValueError("SIGLA_SISTEMA não carregada do .env")

if not IDENT_SERVICO:
    raise ValueError("IDENT_SERVICO não carregada do .env")

if not ID_UNIDADE:
    raise ValueError("ID_UNIDADE não carregada do .env")

# cria o client SOAP
client = Client(WSDL)