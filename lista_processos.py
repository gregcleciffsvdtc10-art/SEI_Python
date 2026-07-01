import requests
import re
import pandas as pd

session = requests.Session()

url = "https://seihml.tjba.jus.br/sei/controlador.php"

params = {
    "acao": "protocolo_pesquisa_rapida",
    "acao_origem": "protocolo_pesquisa_rapida",
    "infra_sistema": "100000100",
    "infra_unidade_atual": "110001029",
    "infra_hash": "0f9b723aec7d2f99727edef04a0f520a3bc376b0e1872a1600d4cde77ffe671a",
}

headers = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
    "cache-control": "max-age=0",
    "content-type": "application/x-www-form-urlencoded",
    "origin": "https://seihml.tjba.jus.br",
    "referer": "https://seihml.tjba.jus.br/sei/controlador.php?acao=protocolo_pesquisa_rapida&acao_origem=protocolo_pesquisa_rapida&infra_sistema=100000100&infra_unidade_atual=110001029&infra_hash=0f9b723aec7d2f99727edef04a0f520a3bc376b0e1872a1600d4cde77ffe671a",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36",
}

cookies = {
    "_ga_Z04H02LES2": "GS2.1.s1769772260$o2$g0$t1769772260$j60$l0$h0",
    "SIP_U_TJBA_SEI": "0",
    "_ga_PSN9EXM0YE": "GS2.1.s1772028005$o6$g0$t1772028005$j60$l0$h0",
    "_ga": "GA1.3.35427934.1769718501",
    "PHPSESSID": "mlet70ggikccjkek3c6s24unlv",
    "TJBA_SEI_lusedias_menu_mostrar": "N",
    "AWSALB": "wbtZh+578nEYExC6fvtwarjhi298DGVTnrTmYQB3A/MH9lkWLpwFZuxiInAvZM6Fhyq6x5uvFAN+UGHXukXAYKT9yv9qCeGzgHhSzFUHmQN8ZVIp/FtRYnvu9dY1",
    "AWSALBCORS": "wbtZh+578nEYExC6fvtwarjhi298DGVTnrTmYQB3A/MH9lkWLpwFZuxiInAvZM6Fhyq6x5uvFAN+UGHXukXAYKT9yv9qCeGzgHhSzFUHmQN8ZVIp/FtRYnvu9dY1",
}

payload = {
    "hdnInfraTipoPagina": "1",
    "sbmPesquisar": "Pesquisar",
    "rdoPesquisarEm": "P",
    "chkSinConsiderarDocumentos": "S",
    "chkSinDocumentosGerados": "S",
    "chkSinDocumentosRecebidos": "S",
    "q": "",
    "selOrgaoPesquisa[]": "0",
    "txtUnidade": "",
    "hdnIdUnidade": "",
    "txtAssunto": "",
    "hdnIdAssunto": "",
    "txtAssinante": "",
    "hdnIdAssinante": "",
    "txtContato": "",
    "hdnIdContato": "",
    "chkSinInteressado": "S",
    "chkSinRemetente": "S",
    "chkSinDestinatario": "S",
    "txtDescricaoPesquisa": "",
    "txtObservacaoPesquisa": "",
    "txtProtocoloPesquisa": "",
    "selTipoProcedimentoPesquisa": "",
    "selSeriePesquisa": "",
    "txtNumeroDocumentoPesquisa": "",
    "txtNomeArvoreDocumentoPesquisa": "",
    "txtDinValorInicio": "",
    "txtDinValorFim": "",
    "txtUsuarioGerador1": "",
    "hdnIdUsuarioGerador1": "",
    "txtUsuarioGerador2": "",
    "hdnIdUsuarioGerador2": "",
    "txtUsuarioGerador3": "",
    "hdnIdUsuarioGerador3": "",
    "txtDataInicio": "",
    "txtDataFim": "",
    "selData": "I",
    "hdnInicio": "0",
}

resp = session.post(
    url,
    params=params,
    data=payload,
    headers=headers,
    cookies=cookies,
    allow_redirects=True,
    timeout=60,
)

print("status:", resp.status_code)
print("url final:", resp.url)
print("tamanho html:", len(resp.text))

with open("resposta_pesquisa_hml.html", "w", encoding="utf-8") as f:
    f.write(resp.text)

protocolos = sorted(set(re.findall(r"\d+\.\d+/\d{4}-\d+", resp.text)))
print("qtd protocolos encontrados:", len(protocolos))
print(protocolos[:20])


df = pd.DataFrame({"protocolo": protocolos})
print(df.head())