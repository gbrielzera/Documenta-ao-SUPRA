# Fluxo: Solicitação de Impressão de Peça 3D (SIP3D) — versão 31
Caminho: Fluxos > Base de Informações Técnicas Versão 31 Solicitação de Impressão de Peça 3D
XML: `XMLs para teste/Base_de_Informações_Técnicas_Versão_31_Solicitação_de_Impressão_de_Peça_3D.xml` | Supravizio 19.1.1 | SubProcessoId 29334 | DesenhoProcessoId 2795 | ProcessoId 210
Órgão dono: 2000004031 - COORDENACAO DE LOGISTICA | Responsável: NOMETL SOBRENOMETL SOBRENOMETL
Classe do subprocesso: Objetivo=Solicitação de Impressão de Peça 3D; DescricaoCliente=Solicitação de Impressão de Peça 3D; CriterioChargeBack=Nenhum; AcessoTotalAdmin=true; ReaberturaAutoAtendimento=true; VisibilidadeAutoAtendimento=Cliente; PublicarApontamentosAA=Nunca; PermiteVisualizacaoGestorSubNiveis=true
Serviços: Solicitação de Impressão de Peça 3D (SOLICITACAOIMPRESSAOPECA3D)

## Grafo do fluxo
- [446344] Tarefa "Técnico Responsável" {Favorecido Cobra} → [446348] 3 dias | [446351] Conclusão da Impressão 3D
- [446345] EventoFinal "" → (fim)
- [446346] EventoIntermediarioMensagem "Aviso OS em Aberta" → [446344] Técnico Responsável
- [446347] Tarefa "Selecionar Técnico" {Gestor Gurep Aprova} → [446350] Solicitação da Impressão 3D
- [446348] EventoIntermediarioTimer "3 dias" → [446346] Aviso OS em Aberta
- [446349] EventoInicial "" {Cliente} → [446352] Aprova Solicitação
- [446350] EventoIntermediarioMensagem "Solicitação da Impressão 3D" → [446344] Técnico Responsável
- [446351] EventoIntermediarioMensagem "Conclusão da Impressão 3D" → [446345] 
- [446352] Tarefa "Aprova Solicitação" {Gestor Gurep Aprova} → [446347] Selecionar Técnico

## Atividades

### [446344] Tarefa "Técnico Responsável"
Responsável: Favorecido Cobra (papel 277)
**ScriptInicio**
```python
OrdemServico.ModificaCampoFormularioHabilitado("FAVORECIDO_COBRA", False)
OrdemServico.ModificaCampoFormularioHabilitado("ITEM_CHECKLIST_159", False)
OrdemServico.ModificaCampoFormularioHabilitado("ITEM_CHECKLIST_133", False)
OrdemServico.ModificaCampoFormularioHabilitado("DESCRICAO3", False)
OrdemServico.ModificaCampoFormularioHabilitado("DESCRICAO1", False)
```
- Operação PR0001 Preencher Campos
  - DESCRICAO2 "Comentário" [Memo String(2000) → CP_ORDEM_SERVICO.DESCRICAO2] obrigatório
- Operação PR0001 Preencher Campos
  - ITEM_CHECKLIST_159 "Informe sua Unidade" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_159] obrigatório
**ITEM_CHECKLIST_159.ScriptModificado**
```python
from Venki.Supravizio.Processo.Custom import Pesquisa
def Pesquisasql(id_pessoa):

    if not String.IsNullOrEmpty(id_pessoa.ToString()):    
    
        SQL = DB.ExecuteDataTable("Select ORGAO.SIGLA, PESSOA.NOME, PESSOA.ID_PESSOA From PESSOA Inner Join ORGAO On ORGAO.ID_ORGAO = PESSOA.ID_ORGAO Where PESSOA.ID_PESSOA = " + id_pessoa.ToString())

        for i in SQL.Rows: 
            nome = i["NOME"].ToString()
            uor = i["SIGLA"].ToString()
        
        return nome,uor        
    
Formulario['DESCRICAO1'].Visivel = False

if Formulario["ITEM_CHECKLIST_159"].Valor in ['CENTRAL', 'RIO']:
    nome, uor = Pesquisasql(25347)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor
    
elif Formulario["ITEM_CHECKLIST_159"].Valor in ['UBE', 'BEL', 'CAR', 'VIT']:
    nome, uor = Pesquisasql(11622)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor
    
    
elif Formulario["ITEM_CHECKLIST_159"].Valor in ['BEM', 'BRA', 'CGR', 'CUI', 'GOI', 'MAN', 'PAM' 'POV']:
    nome, uor = Pesquisasql(23478)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor
    
    
elif Formulario["ITEM_CHECKLIST_159"].Valor in ['SLU','FOR','MAC','NAT','REC','SAL','TER']:
    nome, uor = Pesquisasql(19681)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor

elif Formulario["ITEM_CHECKLIST_159"].Valor in ['CUR','FLO','JOI','LON','PAF','PAL']:
    nome, uor = Pesquisasql(9763)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor


elif Formulario["ITEM_CHECKLIST_159"].Valor in ['BAU','CAM','MOL','RIP']:
    nome, uor = Pesquisasql(24465)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor

elif Formulario["ITEM_CHECKLIST_159"].Valor == 'OUTRO':
    nome, uor = Pesquisasql(11403)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor
    Formulario['DESCRICAO1'].Visivel = True
```
  - TEXT_1 "Responsável pela unidade" [TextBox String(1000) → CPE_CSC.TEXT_1] obrigatório — Coluna=2
  - TE_UOR "UOR" [TextBox String → CPE_CSC.TE_UOR] obrigatório
  - SCR_TODOS_RH "UOR Movimentação" [DropDownList String → CP_ORDEM_SERVICO.SCR_TODOS_RH] obrigatório
  - DESCRICAO1 "Informa a Unidade" [Memo String(2000) → CP_ORDEM_SERVICO.DESCRICAO1] obrigatório
  - ITEM_CHECKLIST_133 "Lista de Itens" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_133] obrigatório
**ITEM_CHECKLIST_133.ScriptModificado**
```python
Formulario['DESCRICAO3'].Visivel = False

if Formulario["ITEM_CHECKLIST_133"].Valor == "Outros (especificar)":
    Formulario["DESCRICAO3"].Visivel = True
```
  - JUSTIFICATIVA "Quantidade de peças impressas em 3D" [TextBox String → CPE_CSC.JUSTIFICATIVA] — Coluna=2
  - DESCRICAO3 "Informa Lista de Itens" [Memo String(500) → CP_ORDEM_SERVICO.DESCRICAO3] obrigatório
  - LABEL1 "Texto Informativo" [Label String(2000) → CP_ORDEM_SERVICO.LABEL1] obrigatório
  - ID_PERSON "ID pessoa ERP" [TextBox String → CP_ORDEM_SERVICO.ID_PERSON] obrigatório — Coluna=2

### [446345] EventoFinal ""

### [446346] EventoIntermediarioMensagem "Aviso OS em Aberta"
Destinatário: Favorecido Cobra (papel 277)
ModeloComunicado: Solicitação Impressão 3D
Corpo do comunicado: Prezado, OrdemServico.Customizado.FAVORECIDO_COBRA 
Informo que a solicitação de Impressão 3D ainda não foi concluída e permanece em Aberto
Chamado OrdemServico 
 Atenciosamente,
Central de Serviços

### [446347] Tarefa "Selecionar Técnico"
Responsável: Gestor Gurep Aprova (papel 1123)
**ScriptVolta**
```python
OrdemServico.ModificaCampoFormularioHabilitado("FAVORECIDO_COBRA", True)
```
- Operação PR0001 Preencher Campos
  - FAVORECIDO_COBRA "Técnico" [DropDownList String → CP_ORDEM_SERVICO.FAVORECIDO_COBRA] obrigatório
- Operação PR0001 Preencher Campos
  - LABEL1 "Texto Informativo" [Label String(2000) → CP_ORDEM_SERVICO.LABEL1] obrigatório
  - JUSTIFICATIVA "Quantidade de peças impressas em 3D" [TextBox String → CPE_CSC.JUSTIFICATIVA] — Coluna=2
  - DESCRICAO3 "Informa Lista de Itens" [Memo String(500) → CP_ORDEM_SERVICO.DESCRICAO3] obrigatório
  - ITEM_CHECKLIST_159 "Informe sua Unidade" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_159] obrigatório
**ITEM_CHECKLIST_159.ScriptModificado**
```python
from Venki.Supravizio.Processo.Custom import Pesquisa
def Pesquisasql(id_pessoa):

    if not String.IsNullOrEmpty(id_pessoa.ToString()):    
    
        SQL = DB.ExecuteDataTable("Select ORGAO.SIGLA, PESSOA.NOME, PESSOA.ID_PESSOA From PESSOA Inner Join ORGAO On ORGAO.ID_ORGAO = PESSOA.ID_ORGAO Where PESSOA.ID_PESSOA = " + id_pessoa.ToString())

        for i in SQL.Rows: 
            nome = i["NOME"].ToString()
            uor = i["SIGLA"].ToString()
        
        return nome,uor        
    
Formulario['DESCRICAO1'].Visivel = False

if Formulario["ITEM_CHECKLIST_159"].Valor in ['CENTRAL', 'RIO']:
    nome, uor = Pesquisasql(25347)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor
    
elif Formulario["ITEM_CHECKLIST_159"].Valor in ['UBE', 'BEL', 'CAR', 'VIT']:
    nome, uor = Pesquisasql(11622)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor
    
    
elif Formulario["ITEM_CHECKLIST_159"].Valor in ['BEM', 'BRA', 'CGR', 'CUI', 'GOI', 'MAN', 'PAM' 'POV']:
    nome, uor = Pesquisasql(23478)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor
    
    
elif Formulario["ITEM_CHECKLIST_159"].Valor in ['SLU','FOR','MAC','NAT','REC','SAL','TER']:
    nome, uor = Pesquisasql(19681)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor

elif Formulario["ITEM_CHECKLIST_159"].Valor in ['CUR','FLO','JOI','LON','PAF','PAL']:
    nome, uor = Pesquisasql(9763)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor


elif Formulario["ITEM_CHECKLIST_159"].Valor in ['BAU','CAM','MOL','RIP']:
    nome, uor = Pesquisasql(24465)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor

elif Formulario["ITEM_CHECKLIST_159"].Valor == 'OUTRO':
    nome, uor = Pesquisasql(11403)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor
    Formulario['DESCRICAO1'].Visivel = True
```
  - ID_PERSON "ID pessoa ERP" [TextBox String → CP_ORDEM_SERVICO.ID_PERSON] obrigatório — Coluna=2
  - TEXT_1 "Responsável pela unidade" [TextBox String(1000) → CPE_CSC.TEXT_1] obrigatório — Coluna=2
  - TE_UOR "UOR" [TextBox String → CPE_CSC.TE_UOR] obrigatório
  - SCR_TODOS_RH "UOR Movimentação" [DropDownList String → CP_ORDEM_SERVICO.SCR_TODOS_RH] obrigatório
  - DESCRICAO1 "Informa a Unidade" [Memo String(2000) → CP_ORDEM_SERVICO.DESCRICAO1] obrigatório
  - ITEM_CHECKLIST_133 "Lista de Itens" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_133] obrigatório
**ITEM_CHECKLIST_133.ScriptModificado**
```python
Formulario['DESCRICAO3'].Visivel = False

if Formulario["ITEM_CHECKLIST_133"].Valor == "Outros (especificar)":
    Formulario["DESCRICAO3"].Visivel = True
```

### [446348] EventoIntermediarioTimer "3 dias"
Config: TempoIntervalo=4320

### [446349] EventoInicial ""
Responsável: Cliente (papel 18)
TipoSolicitacao: Solicitação de Impressão de Peça 3D
**ScriptFormCarregado**
```python
Formulario['LABEL1'].Valor = "<div style='display: flex; justify-content: center; align-items: center;'><div style='display: flex; align-items: center; width: 100%; background: #0157C2; border-radius: 16px; padding: 2%;'><br><p style='flex: 1; text-align: center; color: white; font-weight: 600; font-size: 16px; font-family: Franklin Gothic Medium, Arial Narrow, Arial, sans-serif; margin: 0;'>Solicitação de Impressão de Peça 3D</p></div></div><br><br>";

Formulario["ITEM_CHECKLIST_159"].Itens = 'CAR;CENTRAL;RIO;UBE;VIT;BEL;BEM;BRA;CGR;CUI;GOI;MAN;PAM;POV;SLU;FOR;MAC;NAT;REC;SAL;TER;CUR;FLO;JOI;LON;PAF;PAL;BAU;CAM;MOL;RIP;OUTRO'

Formulario["ITEM_CHECKLIST_133"].Itens = 'Amortecedor Painel Frontal 130mm;Apoio Esq.Eixo Placa Trava k7 Alimentação;Botão Monitor PERF-000055;Chave de Posição Head - DIEBOLD;CLIP RJ-45 Reciclador Diebold;Cortina Alimentação de cedula - PERTO;Cortina de Alimentação de Cedula-Perto;CP1xTrava do HUT-Diebold-R01_PETG_7m23s.gcode;Dobradiça Cassete Rejeição;Eixo rolo fita Impressora Compex;Guia Esq. Cortina k7 Perto;Lateral Direita Scanner;Pino Guia Conector;Presilha do Frame;Protetor do soquete do processador;Reparo BandejaEsq. k7 Rej.;Reparo da bandeja de cartão;Reparo Dir de Fixação;Reparo Furação Bandeja;Rolo capta fita impressora Compex;Suporte da Placa;Suporte de notebook;Suporte do Motor;Suporte Motor k7 Entintamento;Suporte Notebook;Suporte para Notebook;Suporte placa Cassete;Suporte Polia Cassete;Suporte TAA PERTO Reciclador;TAMPA_CAIXA_RASTREADOR_SOBR-006669;TAMPA_CAIXA_RASTREADOR_SOBR-008120;Tampa_Fluido_GN-R021;Tampa_Fluido_GN-R022;Trava Amortecedor Painel Frontal TAA - DIEBOLD 130mm;Trava Amortecedor Painel Frontal TAA - PERTO 120mm;Trava Conj. Principal (SOBR-3052);Trava do Frame;Trava do Hut - DIEBOLD;Trava do RJ45;Trava K7 Perto;Outros (especificar)'

Formulario['DESCRICAO1'].Visivel = False
Formulario['ID_PERSON'].Visivel = False
Formulario['TEXT_1'].Habilitado = False
Formulario['SCR_TODOS_RH'].Visivel = False
Formulario['DESCRICAO3'].Visivel = False
```
- Operação PR0001 Preencher Campos
  - ITEM_CHECKLIST_159 "Informe sua Unidade" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_159] obrigatório
**ITEM_CHECKLIST_159.ScriptModificado**
```python
from Venki.Supravizio.Processo.Custom import Pesquisa
def Pesquisasql(id_pessoa):

    if not String.IsNullOrEmpty(id_pessoa.ToString()):    
    
        SQL = DB.ExecuteDataTable("Select ORGAO.SIGLA, PESSOA.NOME, PESSOA.ID_PESSOA From PESSOA Inner Join ORGAO On ORGAO.ID_ORGAO = PESSOA.ID_ORGAO Where PESSOA.ID_PESSOA = " + id_pessoa.ToString())

        for i in SQL.Rows: 
            nome = i["NOME"].ToString()
            uor = i["SIGLA"].ToString()
        
        return nome,uor        
    
Formulario['DESCRICAO1'].Visivel = False

if Formulario["ITEM_CHECKLIST_159"].Valor in ['CENTRAL', 'RIO']:
    nome, uor = Pesquisasql(25347)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor
    
elif Formulario["ITEM_CHECKLIST_159"].Valor in ['UBE', 'BEL', 'CAR', 'VIT']:
    nome, uor = Pesquisasql(11622)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor
    
    
elif Formulario["ITEM_CHECKLIST_159"].Valor in ['BEM', 'BRA', 'CGR', 'CUI', 'GOI', 'MAN', 'PAM' 'POV']:
    nome, uor = Pesquisasql(23478)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor
    
    
elif Formulario["ITEM_CHECKLIST_159"].Valor in ['SLU','FOR','MAC','NAT','REC','SAL','TER']:
    nome, uor = Pesquisasql(19681)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor

elif Formulario["ITEM_CHECKLIST_159"].Valor in ['CUR','FLO','JOI','LON','PAF','PAL']:
    nome, uor = Pesquisasql(9763)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor


elif Formulario["ITEM_CHECKLIST_159"].Valor in ['BAU','CAM','MOL','RIP']:
    nome, uor = Pesquisasql(24465)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor

elif Formulario["ITEM_CHECKLIST_159"].Valor == 'OUTRO':
    nome, uor = Pesquisasql(11403)
    Formulario["TEXT_1"].Valor = nome
    Formulario['TE_UOR'].Valor = uor
    Formulario['DESCRICAO1'].Visivel = True
```
  - ID_PERSON "ID pessoa ERP" [TextBox String → CP_ORDEM_SERVICO.ID_PERSON] obrigatório — Coluna=2
  - SCR_TODOS_RH "UOR Movimentação" [DropDownList String → CP_ORDEM_SERVICO.SCR_TODOS_RH] obrigatório
  - DESCRICAO1 "Informa a Unidade" [Memo String(2000) → CP_ORDEM_SERVICO.DESCRICAO1] obrigatório
  - ITEM_CHECKLIST_133 "Lista de Itens" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_133] obrigatório
**ITEM_CHECKLIST_133.ScriptModificado**
```python
Formulario['DESCRICAO3'].Visivel = False

if Formulario["ITEM_CHECKLIST_133"].Valor == "Outros (especificar)":
    Formulario["DESCRICAO3"].Visivel = True
```
  - JUSTIFICATIVA "Quantidade de peças impressas em 3D" [TextBox String → CPE_CSC.JUSTIFICATIVA] — Coluna=2
  - DESCRICAO3 "Informa Lista de Itens" [Memo String(500) → CP_ORDEM_SERVICO.DESCRICAO3] obrigatório
  - LABEL1 "Texto Informativo" [Label String(2000) → CP_ORDEM_SERVICO.LABEL1] obrigatório
  - TEXT_1 "Responsável pela unidade" [TextBox String(1000) → CPE_CSC.TEXT_1] obrigatório — Coluna=2
  - TE_UOR "UOR" [TextBox String → CPE_CSC.TE_UOR] obrigatório

### [446350] EventoIntermediarioMensagem "Solicitação da Impressão 3D"
Destinatário: Favorecido Cobra (papel 277)
ModeloComunicado: Aviso Impressão 3D
Corpo do comunicado: Prezado, OrdemServico.Customizado.FAVORECIDO_COBRA Foi registrado uma solicitação de impressão 3D
Chamado OrdemServico 
 Atenciosamente,
Central de Serviços

### [446351] EventoIntermediarioMensagem "Conclusão da Impressão 3D"
Destinatário: Cliente (papel 18)
ModeloComunicado: Impressão 3D Concluida
Corpo do comunicado: Prezado. OrdemServico.Customizado.CLIENTE 
Sua Solicitação da Impressão 3D foi concluida
Chamado OrdemServico 
 Atenciosamente,
Central de Serviços

### [446352] Tarefa "Aprova Solicitação"
Responsável: Gestor Gurep Aprova (papel 1123)
**ScriptInicio**
```python
OrdemServico.ModificaCampoFormularioHabilitado("ITEM_CHECKLIST_159", False)
OrdemServico.ModificaCampoFormularioHabilitado("ITEM_CHECKLIST_133", False)
OrdemServico.ModificaCampoFormularioHabilitado("DESCRICAO3", False)
OrdemServico.ModificaCampoFormularioHabilitado("JUSTIFICATIVA", False)
OrdemServico.ModificaCampoFormularioHabilitado("DESCRICAO1", False)
```
- Operação PR0002 Aprovar
  - (aprovação) ITEM_CHECKLIST_159 "Informe sua Unidade" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_159]
  - (aprovação) JUSTIFICATIVA "Quantidade de peças impressas em 3D" [TextBox String → CPE_CSC.JUSTIFICATIVA]
  - (aprovação) TEXT_1 "Responsável pela unidade" [TextBox String(1000) → CPE_CSC.TEXT_1]
  - (aprovação) DESCRICAO3 "Informa Lista de Itens" [Memo String(500) → CP_ORDEM_SERVICO.DESCRICAO3]
  - (aprovação) ITEM_CHECKLIST_133 "Lista de Itens" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_133]
  - (aprovação) TE_UOR "UOR" [TextBox String → CPE_CSC.TE_UOR]
  - (aprovação) DESCRICAO1 "Informa a Unidade" [Memo String(2000) → CP_ORDEM_SERVICO.DESCRICAO1]
  - aprovador: Gestor Gurep Aprova (Unico)

## Papéis usados
### papel 277: Favorecido Cobra
Tipo=Script
**ScriptSelecaoAtores**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
from Venki.Supravizio.Processo.Custom import Ator
if OrdemServico.GetCustom("FAVORECIDO_COBRA"):
    favorecidoCobra = Pessoa.Carrega(Convert.ToInt32(OrdemServico.GetCustom("FAVORECIDO_COBRA")))

    if favorecidoCobra != None:
        Atores.Adiciona(favorecidoCobra, "Favorecido")
else:
    Atores.Adiciona(OrdemServico.Cliente, "Favorecido")
```
### papel 1123: Gestor Gurep Aprova
Tipo=Script
**ScriptSelecaoAtores**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
from Venki.Supravizio.Processo.Custom import Aprovador
from Venki.Supravizio.Processo.Custom import Ator
# Verifica se a UOR está preenchida na abertura da Ordem de Serviço 
# Se estiver preenchida, pega apenas o número da UOR antes do " - " 
# Caso contrário, utiliza o valor do campo SCR_TODOS_RH 

if not String.IsNullOrEmpty(OrdemServico['TE_UOR'].ToString()):
    num_uor = OrdemServico['TE_UOR'].split(' - ')[0]
else:
    num_uor = OrdemServico['SCR_TODOS_RH']

# Mapeamento dos grupos de acordo com a UOR
aprova1 = ["2000004422"]
aprova2 = ["2000004419"]
aprova3 = ["2000004420"]
aprova4 = ["2000004418"]
aprova5 = ["2000004417"]
aprova6 = ["2000044211"]
aprova7 = ["2000004031"]

# Define as pessoas que aprovam de acordo com os grupos acima
# Esses números não são as matrículas (buscar na tabela de pessoas o ID de cada uma)

if num_uor in aprova1:
    Atores.Adiciona(Pessoa.Carrega(25347), "Aprovador GERED")

elif num_uor in aprova2:
    Atores.Adiciona(Pessoa.Carrega(11622), "Aprovador GERED")

elif num_uor in aprova3:
    Atores.Adiciona(Pessoa.Carrega(23478), "Aprovador GERED")

elif num_uor in aprova4:
    Atores.Adiciona(Pessoa.Carrega(19681), "Aprovador GERED")

elif num_uor in aprova5:
    Atores.Adiciona(Pessoa.Carrega(9763), "Aprovador GERED")

elif num_uor in aprova6:
    Atores.Adiciona(Pessoa.Carrega(24465), "Aprovador GERED")

elif num_uor in aprova7:
    Atores.Adiciona(Pessoa.Carrega(11403), "Aprovador GERED")

else:
    Utils.LogError("Não faz parte da Gered: " + str(num_uor), "INFO")
```
### papel 18: Cliente
Tipo=PessoaOrdemServico; NomeCampoOcorrencia=Nativo.OrdemServico.Cliente
**ScriptSelecaoAtores**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
from Venki.Supravizio.Processo.Custom import Ator
Atores.Adiciona(OrdemServico.Cliente, "Pessoa informada como Cliente na Ordem de Serviço")
```

## Campos customizados usados (definição global)

### DESCRICAO2 — Continuação da Análise Audit
Memo String(2000) → CP_ORDEM_SERVICO.DESCRICAO2

### ITEM_CHECKLIST_159 — Item para checklist 159
DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_159
Itens: Sim;
Não;Não se aplica

### TEXT_1 — TEXT_1
TextBox String(1000) → CPE_CSC.TEXT_1

### TE_UOR — UOR
TextBox String → CPE_CSC.TE_UOR
Descrição: Orgão

### SCR_TODOS_RH — UOR Movimentação
DropDownList String → CP_ORDEM_SERVICO.SCR_TODOS_RH
Descrição: SCR Movimentação
**LookupScript**
```python
###PGESV###
Itens = DB.ExecuteDataTable("SELECT to_char(SCR) as SCR, NOME FROM VW_SV_CAD_SCR_COB_GL_CENTRO");
```

### DESCRICAO1 — Caixa de texto
Memo String(2000) → CP_ORDEM_SERVICO.DESCRICAO1

### ITEM_CHECKLIST_133 — Item para checklist 133
DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_133
Itens: Sim;
Não;Não se aplica

### JUSTIFICATIVA — Justificativa
TextBox String → CPE_CSC.JUSTIFICATIVA

### DESCRICAO3 — Razoabilidade do prazo
Memo String(500) → CP_ORDEM_SERVICO.DESCRICAO3
Descrição: Informar o motivo pelo qual o novo prazo é o ideal para que a recomendação seja implementada sem a necessidade de nova reprogramação, considerando o risco envolvido.

### LABEL1 — Texto Informativo
Label String(2000) → CP_ORDEM_SERVICO.LABEL1

### ID_PERSON — ID pessoa ERP
TextBox String → CP_ORDEM_SERVICO.ID_PERSON

### FAVORECIDO_COBRA — Colaborador BBTS
DropDownList String → CP_ORDEM_SERVICO.FAVORECIDO_COBRA
**LookupScript**
```python
Itens = DB.ExecuteDataTable("SELECT DISTINCT to_char(p.id_pessoa) as  id_pessoa, p.nome ||  ' (' || p.usuario_rede || ')' as nomemat FROM cp_pessoa cp inner join PESSOA P on cp.id_pessoa = p.id_pessoa WHERE 1=1 and (p.ativo = 'Sim' or p.ativo = 'Nao') order by nomemat")
```
