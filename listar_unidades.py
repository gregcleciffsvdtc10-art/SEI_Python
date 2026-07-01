from zeep import Client, xsd
from zeep.exceptions import Fault
from dotenv import load_dotenv
import os

load_dotenv(".env", override=True)

client = Client("sei.wsdl")

SIGLA_SISTEMA = os.getenv("SIGLA_SISTEMA")
IDENT_SERVICO = os.getenv("IDENT_SERVICO")

try:
    resp = client.service.listarUnidades(
        SiglaSistema=SIGLA_SISTEMA,
        IdentificacaoServico=IDENT_SERVICO,
        IdTipoProcedimento=xsd.SkipValue,
        IdSerie=xsd.SkipValue
    )

    print("✅ Retorno:")
    print(resp)

except Fault as e:
    print("❌ Fault do SEI:")
    print(e)

except Exception as e:
    print("❌ Erro geral:")
    print(type(e).__name__, e)