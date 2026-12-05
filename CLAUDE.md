# Base de conhecimento do Supravizio

Esta pasta existe para responder perguntas e resolver demandas sobre o Supravizio (BPMS da Venki,
versão 19.1.1, banco Oracle neste cliente): uso do sistema, scripts IronPython, tarefas,
integrações/APIs, consultas SQL e análise dos fluxos exportados em XML. Responder em português.

## Comece por aqui (chat novo)

1. Ler `guias/contexto.md`: quem é o usuário, o ambiente, siglas, campos, papéis e tabelas recorrentes.
2. Ver se `guias/receitas.md` já resolve a pergunta. Para demanda de correção, ver antes se há caso parecido em `guias/exemplo_*.md`
   (casos resolvidos, com o raciocínio) e adaptar; ao ter uma correção confirmada pelo usuário, registrar um novo.
   Os casos são uma "casca" montada com os testes [usuário]: indicam uma solução possível, não a única. **Mesmo com um caso
   parecido, sempre consultar o restante do material** e confirmar a causa no fluxo em questão antes de propor a correção.
3. Se for sobre um fluxo, achar o arquivo em `fluxos/_INDICE.md`.
4. Se o usuário pedir para continuar uma demanda, ela estará em `guias/demanda_*.md` (hoje não há nenhuma em andamento).
   `guias/exemplo_lote_perfil_especialidade.md` é um exemplo de análise já concluído, não uma tarefa.
5. Só então buscar (regra abaixo).
6. Se o usuário mandar um arquivo, consulta ou print, veja em `PLANO.md` a qual item ele corresponde, incorpore e
   registre a entrega na tabela do fim do plano.

## Regras do usuário (valem sempre)

**Script mínimo.** Todo script pedido deve ser o menor e mais limpo que funciona:
- nada de funções auxiliares (`def Texto`, `def DefinirVisibilidade`...) quando o código cabe direto;
- nada de `import`/`clr.AddReference` além do estritamente necessário; o editor já insere
  `import clr`, `from System import *` e os imports de `Venki...Custom`;
- sem `try/except` defensivo, logs, contadores, mensagens de resumo ou comentários, a menos que
  sejam pedidos ou indispensáveis (ex.: chamada a API externa);
- sem variáveis intermediárias que só renomeiam um valor; sem código para casos não pedidos;
- se algo opcional for realmente recomendável (ex.: tratar campo vazio), citar em uma frase
  depois do script, sem colocá-lo no código.
Os fluxos existentes em `fluxos/` são verbosos e cheios de auxiliares: servem como prova de que um
método existe e funciona, não como modelo de estilo.

**Correção de fluxo vem no XML.** Quando o usuário mandar o XML de um fluxo para corrigir, entregar sempre uma cópia do XML já
corrigida em `XMLs corrigidos/` (não só os trechos na resposta), seguindo `guias/xml-fluxo.md`; nunca sobrescrever o original.

**Forma de visibilidade.** Preferir `Formulario["CAMPO"].Visivel = True` / `False` em `if/else`
explícito, que é como o usuário escreve.

## Regra de ouro: buscar, não ler tudo

Nunca abrir `raw/` nem os XMLs crus, e nunca varrer `docs/` inteiro. O caminho é:

1. `python -X utf8 tools/buscar.py "termos" [-t doc|fluxo|catalogo|guia] [-n 8]`
   devolve `arquivo:linha`, título e trecho. Sem acento e com prefixo já funcionam.
2. Ler só os 1 a 4 arquivos (ou trechos, com offset) que a busca apontou.
3. Para nome exato (função, tabela, campo), usar Grep em `docs/`, `fluxos/` ou `catalogo/`.

## O que há em cada pasta

| Pasta | Conteúdo |
|---|---|
| `guias/` | Leitura inicial. `contexto.md` (ambiente e usuário), `sql.md` (banco real: regras, índices, consultas), `consultas_banco.md` (consultas de leitura a pedir ao usuário), `testes_qualidade.md` (roteiro de testes em Qualidade e resultados), `aulas_resumo.md` (conhecimento das 6 aulas por tema: aprovação, ANS/ANO, assíncrono, papéis, importação, mensagens, Timer/Regra), `receitas.md` (dúvidas já resolvidas), `scripts.md` (onde cada script roda), `api_scripts.md` (assinaturas reais dos objetos de script), `desenho_fluxos.md` (como propor e montar um fluxo; formato da proposta), `scripts_contexto.md` (uso real por tipo de script), `banco.md` (tabelas), `xml-fluxo.md` (estrutura do XML), `exemplo_*.md` (casos analisados ou resolvidos, para reaproveitar), `demanda_*.md` (demandas em andamento, se houver) |
| `docs/` | Documentação oficial em Markdown, 1 arquivo por tópico; `_INDICE.md` é o sumário em árvore |
| `fluxos/` | Resumo de cada XML de fluxo: grafo, atividades, campos, scripts completos; `_INDICE.md` lista todos |
| `catalogo/` | `api/<Classe>.md` (assinaturas das 300 classes da API de scripts, DLLs do Client v18.1.1); `biblioteca/*.py` (biblioteca de scripts do cliente); `campos.tsv` (campos customizados); `schema.txt` (colunas das tabelas oficiais, doc de 2018); `schema_real.tsv` (colunas reais de produção); `campos_banco.tsv` (mapa oficial de campos da produção); `dicionario_dll.tsv` (classe → tabela → coluna, das DLLs; tipo .NET); `erros_supravizio.md` (49 códigos de erro com causa, efeito e ação); `classes_supravizio.tsv` (346 classes com ID e descrição); `modulos_supravizio.tsv`; `campos_vs_banco.md`; `tabelas_customizadas.md`; `tabelas_usadas_em_sql.md` |
| `tools/` | Scripts de busca e manutenção |
| `XMLs para teste/`, `raw/`, `Supravizio Client3/`, `Supravizio.chm` | Fontes originais; só existem no PC do usuário e não devem ser lidas direto |

Prefixos úteis em `docs/`: `dados_<tabela>` (modelo de dados), `objetos_<classe>` (modelo de objetos),
`enum_<nome>` (enumerações), `prop_<classe>_<prop>` (uma propriedade), `db_*`, `ad_*`, `ldap_*`
(funções dos objetos de script), `tutorial_*`.

## Por tipo de pergunta

- **Como fazer X na tela / conceito**: buscar com `-t doc`.
- **Mensagem de erro** (ex.: `PR0011`, "Associação não configurada"): `buscar.py "código ou texto" -t catalogo`; `catalogo/erros_supravizio.md`.
- **Escrever ou revisar script**: aplicar a regra do script mínimo; `guias/scripts.md` diz onde o
  script roda e quais variáveis existem; conferir cada método e a assinatura em `guias/api_scripts.md`
  (ou `catalogo/api/<Classe>.md`); nomes de campo em `catalogo/campos.tsv`; se precisar de prova de uso,
  `buscar.py ... -t fluxo,catalogo`.
- **SQL**: ler `guias/sql.md` primeiro (regras de desempenho, tamanhos, índices, valores de domínio e
  consultas prontas). Colunas **reais** de produção: `grep -P "^TABELA	" catalogo/schema_real.tsv`
  (schema completo de produção: 776 tabelas, 12.716 colunas, 2026-10-26; `catalogo/schema.txt` e `docs/dados_<tabela>.md` são a doc de 2018 e podem divergir).
  Tabela e coluna física de um campo: `grep -P "\tNOME_DO_CAMPO\t" catalogo/campos_banco.tsv` (mapa oficial da produção; `campos.tsv`, dos XMLs, pode divergir: `catalogo/campos_vs_banco.md`). Sintaxe Oracle.
  Para **homologação** (difere da produção): `campos_homolog.tsv`, `schema_homolog.tsv`, `homolog_vs_producao.md`.
  Se faltar informação do banco, pedir ao usuário (só tem SELECT) uma consulta de `guias/consultas_banco.md`.
- **Papel / aprovadores**: `catalogo/cadastros_apoio.md` (papéis, grupos e serviços existentes) e
  `catalogo/papeis_scripts.md` (código dos papéis por script).
- **Integração / API / web service**: `docs/web_services.md`, `docs/webservices.md`,
  `docs/iniciador_por_mensagem.md`, tutoriais 13 e 14; exemplos REST reais em `catalogo/biblioteca/api*.py`.
- **Entender ou alterar um fluxo (XML)**: ler `fluxos/<nome>.md` (começar pelo `## Grafo do fluxo`);
  estrutura do XML em `guias/xml-fluxo.md`; detalhe de um nó com
  `python -X utf8 tools/fluxo.py bruto "<xml>" <Id|NOME_CAMPO>` (só no PC, exige o XML).
- **Demanda inteira (novo fluxo ou mudança)**: ler `guias/desenho_fluxos.md` (regras e formato da proposta); ler o fluxo original; procurar um fluxo parecido já
  feito (`fluxos/_INDICE.md` marca grid, aprovação, lote, API...); listar as regras de negócio
  extraídas dos scripts; propor o desenho; apontar o que depende de documento ou decisão; registrar
  em `guias/demanda_<nome>.md` se o trabalho continuar depois.

## Honestidade

- Citar a fonte de cada afirmação (arquivo em `docs/`, fluxo ou catálogo).
- Três níveis de evidência para script: documentado (`docs/`), assinatura confirmada nas DLLs
  (`guias/api_scripts.md`, versão 18.1.1; os fluxos são 19.1.1) e observado em fluxos do cliente.
  Dizer qual é qual. Assinatura confirmada não garante comportamento: sugerir teste em Qualidade.
- O usuário normalmente não consegue testar na hora: dizer o que não foi testado.
- A lista de variáveis disponíveis em cada tipo de script não está nas DLLs de forma legível
  (código ofuscado, não descompilar); usar `guias/scripts.md` e `guias/scripts_contexto.md`.
- Não inventar função, propriedade, tabela ou coluna. Se a busca não achar, dizer isso.
- O schema real de produção (776 tabelas) está em `catalogo/schema_real.tsv`; a doc de 2018 pode divergir dele.

## Aprender com o uso

Quando o usuário confirmar, corrigir ou ensinar algo, atualizar `guias/receitas.md` (receita nova ou
ajuste, com a fonte: [doc], [api], [fluxo] ou [usuário]) e, se for sobre o ambiente,
`guias/contexto.md`. No PC, rodar `tools/indexar.py`; para publicar, `tools/mascarar.py`, commit e
push (só com o pedido do usuário).

## Manutenção (no PC do usuário)

```
python -X utf8 tools/baixar.py                 # baixa/atualiza raw/ (retomável)
python -X utf8 tools/importar_chm.py <pasta>   # tópicos que só existem no Supravizio.chm -> raw/
python -X utf8 tools/converter.py              # raw/ -> docs/
python -X utf8 tools/fluxo.py resumir --todos  # XMLs -> fluxos/
python -X utf8 tools/fluxo.py catalogo         # XMLs -> catalogo/
python -X utf8 tools/guias.py                  # guias/banco.md, scripts_contexto.md, schema.txt, fluxos/_INDICE.md
powershell -ExecutionPolicy Bypass -File tools\extrair_api.ps1   # DLLs do Client -> catalogo/api/_api.json
python -X utf8 tools/api.py                    # _api.json -> catalogo/api/*.md e guias/api_scripts.md
python -X utf8 tools/schema_real.py <export>   # export de ALL_TAB_COLUMNS -> catalogo/schema_real.tsv
python -X utf8 tools/campos_banco.py <export>  # export de SV_CUSTOM_PROPERTY -> catalogo/campos_banco.tsv e campos_vs_banco.md
python -X utf8 tools/importar_metadados.py <pasta>  # xlsx de erros, classes e módulos -> catalogo/
python -X utf8 tools/montar_skill.py           # gera dist/supravizio.skill (skill do Claude) a partir do projeto; mascara e-mails e nomes só no pacote
python -X utf8 tools/mascarar.py               # OBRIGATÓRIO antes de commitar: mascara senhas/tokens e troca nomes e e-mails pessoais (tools/nomes.py)
python -X utf8 tools/indexar.py                # recria kb.sqlite (rodar por último)
```

Novo XML: copiar para `XMLs para teste/`, rodar `fluxo.py resumir "<arquivo>"`, `guias.py`,
`mascarar.py` e `indexar.py`.
Escritos à mão: `CLAUDE.md`, `guias/contexto.md`, `receitas.md`, `scripts.md`, `xml-fluxo.md` e
`demanda_*.md`, `exemplo_*.md`, `sql.md` e `consultas_banco.md`. Os demais arquivos são gerados e não devem ser editados.

## Skill do Claude

`skill-src/` (SKILL.md e scripts/kb.py, versionados) + `tools/montar_skill.py` geram `dist/supravizio.skill` (3 MB), que leva
todo o conhecimento do projeto num único pacote para o Claude.ai / Claude Code. A skill é só leitura e é uma fotografia: depois
de atualizar o projeto, rodar a montagem de novo. `skill-build/` e `dist/` não são versionados.

## Ambiente na nuvem / clone do GitHub

O repositório é privado e não inclui as fontes originais nem `kb.sqlite` (ver `.gitignore`).
`tools/buscar.py` recria o índice sozinho na primeira busca. Credenciais aparecem como
`***MASCARADO***`: nunca pedir nem reconstituir os valores. Nomes de pessoas aparecem como fictícios no mesmo formato
(`NOMEXX SOBRENOMEXX DE SOBRENOMEXX`, `nomexx.sobrenomexx@...`): são só exemplos de formato; em script, usar o nome que o
usuário informar. Nomes soltos podem restar em nomes de tarefa, campo, papel ou fluxo.
