"""Troca nomes de pessoas e e-mails pessoais por fictícios no mesmo formato (chamado por mascarar.py).

Mantém maiúsculas/minúsculas, quantidade de palavras, partículas (de, da, dos...) e espaços:
    "MARIA DE TAL SOUZA"  ->  "NOMEQK DE SOBRENOMEQK SOBRENOMEQK"
    "maria.tal@x.com.br"  ->  "nomeqk.sobrenomeqk@x.com.br"
As duas letras vêm do próprio nome: a mesma pessoa recebe sempre o mesmo fictício.
Nomes são reconhecidos em "Responsável:", "pessoas:", textos entre aspas e assinaturas de autor.
Nome solto (só o primeiro), em comentário, nome de tarefa ou de arquivo, não é reconhecido.
"""
import hashlib
import re
import unicodedata

PARTICULAS = {"DE", "DA", "DO", "DAS", "DOS", "E"}
PRENOMES = set("""ADIR ALINE ALLINE ANA ANDERSON ANDRE ANGELO ANTONIO BEATRIZ BERNARDETE BRUNO CAMILA CARLOS CECILIA CHARLES
CHARLESTON CLEBER DANIEL DANIELLA DANIELLE DANUZIO DIEGO DIETER DIOGO EDER EDNA EDUARDO ELIANE ELIEZER EMERSON ERIKA ERICA
FELIPE FERNANDA FERNANDO FLAVIA FLAVIO FRANCIVALDO GEORGE GUILHERME GUSTAVO HILTON IVO JACILENE JEAN JOSE KENNIA LEANDRO
LUCAS LUIS LUIZ MARCELO MARCIA MARCOS MARIA MARINA MICHAEL MIGUEL MONICA OMAR PALOMA PATRICIA PAULO PHABRIENNY PRISCILA
RAFAEL RAPHAEL RENATA RENATO RICHARD ROBERTO RODRIGO RONY ROSECLAIR SERGIO SIMONE TAYNARA THIAGO TIAGO VANESSA VINICIUS
WAGNER WANESSA WANNE GRUWER DAIANY DOUGLAS GABRIEL AYRTON CESAR CLAUDIO CLAUDIONOR DENISE EDSON FABIAN FABIO FRANCISCO
GERARDO GILSON IVSON JOAO JOSUE JUPIRA LEONARDO LIVINGSTONE LOUISE LUCIANO LILIANE MAGNO MARCO MARIO PARIS PATRICIO REJANE
RISOCLEIDE RUTH SEBASTIAO TONY VANDERLEY YASMIM""".split())
SOBRENOMES = set("SILVA SANTOS SOUZA SOUSA OLIVEIRA RODRIGUES PEREIRA FERREIRA ALMEIDA GOMES RIBEIRO CARVALHO LIMA".split())
CARGOS = re.compile(r"GERENTE|ASSESSOR|DIRETOR|CONSELH|COORDENADOR|SUPERINTENDENTE|AUXILIAR|ANALISTA|PRESIDEN|CENTRO|CEN\b|"
                    r"DIVIS|LISTA|PAPEL|SAIDA|FILA|SETOR|NOME[A-Z]{2}")
RE_CABECALHO = re.compile(r"Responsável: ([^|\n(]+)(?=\n|\|)")
RE_PESSOAS = re.compile(r"\| pessoas: ([^\n]+)")
RE_LITERAL = re.compile(r"""['"]\s*%?([A-ZÀ-Ý]{2,}(?:[ ]+[A-ZÀ-Ý]{1,})+)%?\s*['"]""")
PALAVRA = r"[A-ZÀ-Ý][a-zà-ÿ]+"
RE_TITULO = re.compile(r"%s(?:(?:\s+(?:d[aeo]s?|e|%s))+(?:\s+[A-ZÀ-Ý])?|\s+[A-ZÀ-Ý])" % (PALAVRA, PALAVRA))  # aceita nome cortado
RE_ASPAS = re.compile(r'''"([^"\n]{4,})"|'([^'\n]{4,})\'''')
RE_AUTOR = re.compile(r"(?i:adjusted by|criado por|ajustado por|desenvolvido por|alterado por|autor)\s*:\s*"
                      r"(%s(?:\s+(?:d[aeo]s?\s+)?%s)+)" % (PALAVRA, PALAVRA))
RE_EMAIL = re.compile(r"([A-Za-z0-9._-]+)(@(?:bbts|bbtecno)\.com\.br)", re.I)
EMAILS_DE_AREA = {"contratos.clientes", "reembolsos.fopag", "jovemaprendiz_estagiario", "cesec.bsb", "cesec.comp"}


def codigo(chave):
    n = int(hashlib.sha1(chave.encode("utf-8")).hexdigest(), 16)
    return chr(65 + n % 26) + chr(65 + n // 26 % 26)


def sem_acento(palavra):
    return unicodedata.normalize("NFKD", palavra).encode("ascii", "ignore").decode().upper()


def no_formato(original, ficticio):
    if original.isupper():
        return ficticio.upper()
    return ficticio.capitalize() if original[0].isupper() else ficticio.lower()


def coletar(textos):
    nomes = set()
    for t in textos:
        achados = [m.group(1) for m in RE_CABECALHO.finditer(t)]
        achados += [n for m in RE_PESSOAS.finditer(t) for n in m.group(1).split(",")]
        achados += [m.group(1) for m in RE_LITERAL.finditer(t)
                    if m.group(1).split()[0] in PRENOMES or SOBRENOMES & set(m.group(1).split())]
        # nomes só com iniciais maiúsculas: itens de listas, textos entre aspas e assinaturas de autor
        for m in RE_ASPAS.finditer(t):
            for parte in re.split(r"[;,|]", m.group(1) or m.group(2)):
                parte = parte.strip()
                if RE_TITULO.fullmatch(parte) and sem_acento(parte.split()[0]) in PRENOMES:
                    achados.append(parte)
        achados += [m.group(1) for m in RE_AUTOR.finditer(t)]
        # listas sem aspas separadas por ";" (opções de um campo) com ao menos dois nomes
        for linha in t.splitlines():
            if ";" not in linha:
                continue
            for trecho in linha.split("\t"):
                partes = [x.strip() for x in trecho.split(";")]
                titulos = [x for x in partes if RE_TITULO.fullmatch(x)]
                if sum(sem_acento(x.split()[0]) in PRENOMES or x.startswith("Nome") for x in titulos) >= 2:
                    achados += titulos
        for n in achados:
            n = " ".join(n.strip(" _\r").split())
            if (n.isupper() or RE_TITULO.fullmatch(n)) and len(n.split()) > 1 \
                    and not CARGOS.search(n.upper()) and not re.search(r"\d", n):
                nomes.add(n.upper())
    return nomes


def trocar(textos):
    """Recebe {chave: texto} e devolve ({chave: texto novo}, quantidade de trocas)."""
    nomes = sorted(coletar(textos.values()), key=len, reverse=True)
    total = 0
    padrao = None
    if nomes:
        alternativas = "|".join(r"[ \t]+".join(map(re.escape, n.split())) for n in nomes)
        padrao = re.compile(r"(?<![A-Za-zÀ-ÿ])(?:%s)(?![A-Za-zÀ-ÿ])" % alternativas, re.I)

    def pessoa(m):
        nonlocal total
        total += 1
        letras = codigo(" ".join(m.group(0).upper().split()))
        pedacos = re.split(r"([ \t]+)", m.group(0))
        ordem = 0
        for i in range(0, len(pedacos), 2):
            if pedacos[i].upper() not in PARTICULAS:
                pedacos[i] = no_formato(pedacos[i], ("nome" if ordem == 0 else "sobrenome") + letras)
                ordem += 1
        return "".join(pedacos)

    def email(m):
        nonlocal total
        local = m.group(1)
        baixo = local.lower()
        pessoal = baixo.startswith("ext-") or (re.fullmatch(r"(?:ext-)?[a-z]+[._][a-z]+", baixo) and baixo not in EMAILS_DE_AREA) or \
            any(p.lower() in baixo for p in PRENOMES if len(p) > 4)
        if not pessoal or baixo.startswith("nome"):
            return m.group(0)
        total += 1
        letras = codigo(baixo)
        return no_formato(local, f"nome{letras}.sobrenome{letras}") + m.group(2)

    saida = {}
    for chave, texto in textos.items():
        if padrao:
            texto = padrao.sub(pessoa, texto)
        saida[chave] = RE_EMAIL.sub(email, texto)
    return saida, total
