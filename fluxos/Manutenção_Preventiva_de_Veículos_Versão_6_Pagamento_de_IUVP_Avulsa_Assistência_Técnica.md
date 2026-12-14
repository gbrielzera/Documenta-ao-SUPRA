# Fluxo: Pagamento de IUVP Avulsa Assistência Técnica (IUVPAVULSA) — versão 6
Caminho: Fluxos > Manutenção Preventiva de Veículos Versão 6 Pagamento de IUVP Avulsa Assistência Técnica
XML: `XMLs para teste/Manutenção_Preventiva_de_Veículos_Versão_6_Pagamento_de_IUVP_Avulsa_Assistência_Técnica.xml` | Supravizio 19.1.1 | SubProcessoId 26809 | DesenhoProcessoId 2635 | ProcessoId 190
Órgão dono: 2000004019 - DIVISAO DE APOIO A REDE DE SERVICOS | Responsável: CARLOS ALBERTO REZENDE SOUZA NETO
Classe do subprocesso: Objetivo=Pagamento de IUVP Avulsa Assistência Técnica; DescricaoCliente=Pagamento de IUVP Avulsa Assistência Técnica; CriterioChargeBack=Nenhum; DisponivelConsultaConhecimento=true; RegraAutorizacao=VisivelSolucionadorMacroprocesso; AcessoTotalAdmin=true; ReaberturaAutoAtendimento=true; HabilitaConsultaAutomaticaBaseConhecimento=true; VisibilidadeAutoAtendimento=Cliente; PublicarApontamentosAA=Nunca; ObjetivoPlano=Pagamento de IUVP Avulsa Assistência Técnica; PermiteVisualizacaoGestorSubNiveis=true
Serviços: Correção de Pagamento (CORRECAOPAGIUVP); Desligamento de Funcionário/ Remoção de Veículo (IUVPSERVICO)

## Grafo do fluxo
- [411218] EventoIntermediarioMensagem "Informe para o Funcionário e Gestor sobre o Processo" → [411224] Informe para o Funcionário e Gestor sobre o Proces
- [411219] Tarefa "Gerente Regional aprova
" {Favorecido Cobra} → [G89903] Aprovou?
- [411220] Tarefa "Superintendente aprova
" {Favorecido Todos} → [G89900] Aprovou?
- [411221] Tarefa "Contas a pagar" {Fila CSC - Financeiro} → [411218] Informe para o Funcionário e Gestor sobre o Proces
- [411222] EventoFinal "" → (fim)
- [411223] FimCancelamento "" → (fim)
- [411224] EventoIntermediarioMensagem "Informe para o Funcionário e Gestor sobre o Processo" → [411222] 
- [411225] Tarefa "Informar valor correspondente aos dias validados" {Fila Dires} → [G89901] Qual o serviço?

- [411226] LinkInicial "" → [G89904] Valor maior que 0?
- [411227] EventoInicial "" {Pagamento IUVP } → [411229] Gestor do CAT aprova

- [411228] FimCancelamento "" → (fim)
- [411229] Tarefa "Gestor do CAT aprova
" {Gerente do Cliente} → [G89902] Aprovou?
- [411230] EventoFinal "" {Favorecido} → (fim)
- [G89900] Gateway "Aprovou?" → «Aprovado» [411221] Contas a pagar | «Reprovado» [411223] 
- [G89901] Gateway "Qual o serviço?
" → «Pagamento» [411219] Gerente Regional aprova
 | «Correção» [411221] Contas a pagar
- [G89902] Gateway "Aprovou?" → «Reprovado» [411228]  | «Aprovado» [411225] Informar valor correspondente aos dias validados
- [G89903] Gateway "Aprovou?" → «Reprovado» [411223]  | «Aprovado» [411220] Superintendente aprova

- [G89904] Gateway "Valor maior que 0?" → «Não» [411230]  | «Sim» [411221] Contas a pagar

## Gateways
### [G89900] Aprovou? (DataBasedExclusiveDecision)
**ExpressaoComparacaoDecision**
```python
OrdemServico.PossuiAprovacao("SUPERINTENDENTE")
```
- alternativa → [411221] Contas a pagar: OperadorDecision=Equal; ReferenciaDecision=Aprovado; SequenciaAvaliacao=0
**ValorComparacaoDecision**
```python
True
```
- alternativa → [411223] : OperadorDecision=Equal; ReferenciaDecision=Reprovado; SequenciaAvaliacao=1
**ValorComparacaoDecision**
```python
False
```
### [G89901] Qual o serviço?
 (DataBasedExclusiveDecision)
**ExpressaoComparacaoDecision**
```python
OrdemServico.Servico.Sigla == "CORRECAOPAGIUVP"
```
- alternativa → [411219] Gerente Regional aprova
: OperadorDecision=Equal; ReferenciaDecision=Pagamento; SequenciaAvaliacao=0
**ValorComparacaoDecision**
```python
False
```
- alternativa → [411221] Contas a pagar: OperadorDecision=Equal; ReferenciaDecision=Correção; SequenciaAvaliacao=1
**ValorComparacaoDecision**
```python
True
```
### [G89902] Aprovou? (DataBasedExclusiveDecision)
**ExpressaoComparacaoDecision**
```python
OrdemServico.PossuiAprovacao("GERENTE")
```
- alternativa → [411228] : OperadorDecision=Equal; ReferenciaDecision=Reprovado; SequenciaAvaliacao=1
**ValorComparacaoDecision**
```python
False
```
- alternativa → [411225] Informar valor correspondente aos dias validados: OperadorDecision=Equal; ReferenciaDecision=Aprovado; SequenciaAvaliacao=2
**ValorComparacaoDecision**
```python
True
```
### [G89903] Aprovou? (DataBasedExclusiveDecision)
**ExpressaoComparacaoDecision**
```python
OrdemServico.PossuiAprovacao("GERENTEREGIONAL")
```
- alternativa → [411223] : OperadorDecision=Equal; ReferenciaDecision=Reprovado; SequenciaAvaliacao=1
**ValorComparacaoDecision**
```python
False
```
- alternativa → [411220] Superintendente aprova
: OperadorDecision=Equal; ReferenciaDecision=Aprovado; SequenciaAvaliacao=0
**ValorComparacaoDecision**
```python
True
```
### [G89904] Valor maior que 0? (DataBasedExclusiveDecision)
**ExpressaoComparacaoDecision**
```python
Convert.ToDecimal(OrdemServico["VALOR_TOTAL_REEMBOLSO"]) > 0.0
```
- alternativa → [411230] : OperadorDecision=Equal; ReferenciaDecision=Não; SequenciaAvaliacao=1
**ValorComparacaoDecision**
```python
False
```
- alternativa → [411221] Contas a pagar: OperadorDecision=Equal; ReferenciaDecision=Sim; SequenciaAvaliacao=0
**ValorComparacaoDecision**
```python
True
```

## Atividades

### [411218] EventoIntermediarioMensagem "Informe para o Funcionário e Gestor sobre o Processo"
Destinatário: Gerente do Cliente (papel 10)
Config: ListaDestinatarios=deslocamentotecnico@bbts.com.br
ModeloComunicado: Informe para o funcionário e gestor sobre o processo
Corpo do comunicado: Prezado(a), 
Informamos que foi aberta a solicitação nº OrdemServico.Numero - Indenização pela Utilização de Veículo Próprio (IUVP), referente ao mês OrdemServico.Customizado.MES_REFERENCIA , conforme previsto na NI 1346. 
O valor a ser creditado em sua conta será de R$ OrdemServico.Customizado.VALOR_TOTAL_REEMBOLSO . 
Caso identifique alguma inconsistência, gentileza acionar o e-mail dires@bbts.com.br.
Atenciosamente,
CENTRAL DE SERVIÇOS

### [411219] Tarefa "Gerente Regional aprova
"
Responsável: Favorecido Cobra (papel 277)
Config: Codigo=GERENTEREGIONAL
- Operação PR0002 Aprovar: MinimoAprovadores=1; ReutilizaAprovacaoAnterior=true; ReenvioEmailAprovacao=12
  - (aprovação) QTD_DIAS_HOMOL "Quantidade de Dias Úteis Validados Pagamento do Período" [TextBox Integer → CP_ORDEM_SERVICO.QTD_DIAS_HOMOL]
  - item para aprovação "anexar FQ de remoção - FQ1343-006"
  - aprovador: Favorecido Cobra (Unico)

### [411220] Tarefa "Superintendente aprova
"
Responsável: Favorecido Todos (papel 385)
Config: Codigo=SUPERINTENDENTE
- Operação PR0002 Aprovar: MinimoAprovadores=1; ReenvioEmailAprovacao=12
  - (aprovação) QTD_DIAS_HOMOL "Quantidade de Dias Úteis Validados Pagamento do Período" [TextBox Integer → CP_ORDEM_SERVICO.QTD_DIAS_HOMOL]
  - item para aprovação "anexar FQ de remoção - FQ1343-006"
  - aprovador: Favorecido Todos (Unico)

### [411221] Tarefa "Contas a pagar"
Responsável: Fila CSC - Financeiro (papel 550)
**ScriptInicio**
```python
from Venki.Supravizio.Recurso.Custom import Orgao
from Venki.Supravizio.Recurso.Custom import Pessoa
idFavorecido = Convert.ToInt32(OrdemServico.GetCustom("FAVORECIDO_TODOS"))
favorecido = Pessoa.Carrega(idFavorecido)
nomeFavorecido = favorecido.Nome
orgao = Orgao.Carrega(favorecido.OrgaoId)
sigla = orgao.Sigla
OrdemServico.SetCustom("SIGLA_SCR",sigla.ToString())

matricula = OrdemServico["MATRICULA"].ToString()
valor = OrdemServico["VALOR_TOTAL_REEMBOLSO"].ToString()
numero = OrdemServico.Numero.ToString()
fornecedor = '001.110001.3000001000.219399.000000.000.00000'

qry = "SELECT MAX(INICIO_DATA_FUNCAO), EMPRESA, SUBSTR('"+sigla.ToString()+"', 1, 1) AS PREFIXO  FROM CAD_FUNCIONARIO_V WHERE DATA_DE_DEMISSAO IS NULL AND MATRICULA = '" + matricula.ToString() + "' GROUP BY EMPRESA"

lista = Utils.ExecuteDataTable(qry)
if (lista != None):
    for linha in lista.Rows:
        if (DBNull.Value.Equals(linha["EMPRESA"]) != True ):
            empresa = linha["EMPRESA"].ToString()
            OrdemServico.SetCustom("NUM_CHAVE",empresa.ToString())
            
        if (DBNull.Value.Equals(linha["PREFIXO"]) != True ):
            scr = linha["PREFIXO"].ToString()
            OrdemServico.SetCustom("NUM_ITEM",scr.ToString())  


filial = OrdemServico["NUM_CHAVE"].ToString()
inicio = OrdemServico["NUM_ITEM"].ToString()
uor = OrdemServico["SIGLA_SCR"].ToString()
termo = '00 DDL'

##if OrdemServico.Servico.Sigla == "CORRECAOPAGIUVP" or  OrdemServico.Servico.Sigla == "IUVPSERVICO":
nota = 'IUVP'
rubrica = '90303'
desc = 'IUVPSV'
    
if inicio == '1' or inicio == '2':
    prefixo = '337'
else:
    prefixo = '343'
    

conta = "001."+ filial +"."+ uor +"."+ prefixo + rubrica +".000000.000.00000"
OrdemServico.SetCustom("NUM_DOCU", conta)

#Formatação do valor
valor = DB.ExecuteScalar("select replace('"+ OrdemServico.GetCustom("VALOR_TOTAL_REEMBOLSO").ToString() + "',',','.') as valor from dual")
valor = DB.ExecuteScalar("select TO_char("+ valor.ToString() + ", '9999D99') as valor from dual")
valor = DB.ExecuteScalar("select replace('"+ valor.ToString() + "',',','.') as valor from dual")

#Validação de lançamentos anteriores, evitando duplicação de abertura
contInterfaceAP = DB.ExecuteScalar("select COUNT(1) as CONTINSERIDAS from XXBBTSGATE.VW_BBTS_AP_INVOICES_INTERFACE where source LIKE '%SUPRAVIZIO%' AND invoice_num = '"+nota+""+OrdemServico.Numero.ToString() + "'")
    
contInterfaceGL = DB.ExecuteScalar("SELECT COUNT(1) as CONTINSERIDAS FROM XXBBTSGATE.VW_BBTS_GL_INTERFACE WHERE USER_JE_SOURCE_NAME = 'Supravizio' AND REFERENCE10 LIKE '%"+nota+""+OrdemServico.Numero.ToString() + "%'")

contAP = DB.ExecuteScalar("select COUNT(1) as CONTINSERIDAS from AP_INVOICES_ALL where source LIKE '%SUPRAVIZIO%' AND invoice_num = '"+nota+""+OrdemServico.Numero.ToString() + "'")
    
contGL = DB.ExecuteScalar("SELECT COUNT(1) as CONTINSERIDAS FROM VW_BBTS_GL_INTERFACE_SV_PROCES WHERE DESCRIPTION2 LIKE '%"+nota+""+OrdemServico.Numero.ToString() + "%'")


#----- insert no GL PÀRA CONTABILIZAÇÃO (CONTABIL)

if contInterfaceGL.ToString()=='0' and contGL.ToString()=='0':
    if String.IsNullOrEmpty(OrdemServico.GetCustom("LOG_API")):
    
        #Procedure para débito GL
        OrdemServico.AdicionaComentario("Procedure para débito GL: call XXBBTSGATE.PR_BBTS_INSERT_GL_INTERFACE ('A','Locomoções', SYSDATE, '"+ conta +"', "+valor.ToString() +", 0, '"+ nota +""+ numero + "', '"+desc+ numero +"','"+desc+ numero +"') ", False)
        
        DB.ExecuteNonQuery(" call XXBBTSGATE.PR_BBTS_INSERT_GL_INTERFACE ('A','Locomoções', SYSDATE, '"+ conta +"', "+valor.ToString() +", 0, '"+ nota +""+ numero + "', '"+desc+ numero +"','"+desc+ numero +"') ")
        
        #Procedure para crédito GL
        OrdemServico.AdicionaComentario("Procedure para Credito GL: call XXBBTSGATE.PR_BBTS_INSERT_GL_INTERFACE ('A','Locomoções', SYSDATE, '"+ fornecedor +"', 0, "+valor.ToString() +", '"+ nota +""+ numero + "', '"+desc+ numero +"','"+desc+ numero +"') ", False)
        
        DB.ExecuteNonQuery(" call XXBBTSGATE.PR_BBTS_INSERT_GL_INTERFACE ('A','Locomoções', SYSDATE, '"+ fornecedor +"', 0, "+valor.ToString() +", '"+ nota +""+ numero + "', '"+desc+ numero +"','"+desc+ numero +"') ")
    else:
        #Procedure para débito GL
        OrdemServico.AdicionaComentario("Procedure para débito GL: call XXBBTSGATE.PR_BBTS_INSERT_GL_INTERFACE ('A','Locomoções', SYSDATE, '"+ conta +"', "+valor.ToString() +", 0, '"+ nota +""+ numero + "', '"+desc+ numero +"','"+desc+ numero +"') ", False)
        
        DB.ExecuteNonQuery(" call XXBBTSGATE.PR_BBTS_INSERT_GL_INTERFACE ('A','Locomoções', SYSDATE, '"+ conta +"', "+valor.ToString() +", 0, '"+ nota +""+ numero + "', '"+desc+ numero +"','"+desc+ numero +"') ")
        
        #Procedure para crédito GL
        OrdemServico.AdicionaComentario("Procedure para Credito GL: call XXBBTSGATE.PR_BBTS_INSERT_GL_INTERFACE ('A','Locomoções', SYSDATE, '"+ fornecedor +"', 0, "+valor.ToString() +", '"+ nota +""+ numero + "', '"+desc+ numero +"','"+desc+ numero +"') ", False)
        
        DB.ExecuteNonQuery(" call XXBBTSGATE.PR_BBTS_INSERT_GL_INTERFACE ('A','Locomoções', SYSDATE, '"+ fornecedor +"', 0, "+valor.ToString() +", '"+ nota +""+ numero + "', '"+desc+ numero +"','"+desc+ numero +"') ")
else:
    OrdemServico.AdicionaComentario("TESTE1", False)

#----- insert no AP (PARA PAGAMENTO)
#verifica se houve os lançamentos anteriores no GL e não consta no AP
contInterfaceGL = DB.ExecuteScalar("SELECT COUNT(1) as CONTINSERIDAS FROM XXBBTSGATE.VW_BBTS_GL_INTERFACE WHERE USER_JE_SOURCE_NAME = 'Supravizio' AND REFERENCE10 LIKE '%"+nota+""+OrdemServico.Numero.ToString() + "%'")

contGL = DB.ExecuteScalar("SELECT COUNT(1) as CONTINSERIDAS FROM VW_BBTS_GL_INTERFACE_SV_PROCES WHERE DESCRIPTION2 LIKE '%"+nota+""+OrdemServico.Numero.ToString() + "%'")

#if (contInterfaceAP.ToString()=='0' and contAP.ToString()=='0' and (contInterfaceGL.ToString()>= '2' or contGL.ToString()>= '2') and (OrdemServico.Servico.Sigla == "CORRECAOPAGIUVP" or  OrdemServico.Servico.Sigla == "IUVPSERVICO")):
if (contInterfaceAP.ToString()=='0' and contAP.ToString()=='0' and (contInterfaceGL.ToString()>= '2' or contGL.ToString()>= '2')):
    #Procedure débito AP
    DB.ExecuteNonQuery(" call XXBBTSGATE.PR_BBTS_INSERT_AP_INTERFACE ('"+ nota +""+ numero + "', SYSDATE+1, '"+ matricula +"', "+valor.ToString() +", '"+ fornecedor +"', '"+ termo +"') ")
    OrdemServico.AdicionaComentario("Procedure AP: call XXBBTSGATE.PR_BBTS_INSERT_AP_INTERFACE ('"+ nota +""+ numero + "', SYSDATE+1, '"+ matricula +"', "+valor.ToString() +", '"+ fornecedor +"', '"+ termo +"')", False)
else:
    OrdemServico.AdicionaComentario("ERRO NUM2", True)
    
OrdemServico.Salva()
AvancaProximaAtividade = True
```
- Operação PR0001 Preencher Campos
  - VALOR_TOTAL_REEMBOLSO "Valor:" [TextBox Decimal → CP_ORDEM_SERVICO.VALOR_TOTAL_REEMBOLSO] obrigatório
  - SIGLA_SCR "Uor" [TextBox String → CP_ORDEM_SERVICO.SIGLA_SCR] obrigatório

### [411222] EventoFinal ""

### [411223] FimCancelamento ""

### [411224] EventoIntermediarioMensagem "Informe para o Funcionário e Gestor sobre o Processo"
Destinatário: Favorecido (papel 76)
ModeloComunicado: Informe para o funcionário e gestor sobre o processo
Corpo do comunicado: Prezado(a), 
Informamos que foi aberta a solicitação nº OrdemServico.Numero - Indenização pela Utilização de Veículo Próprio (IUVP), referente ao mês OrdemServico.Customizado.MES_REFERENCIA , conforme previsto na NI 1346. 
O valor a ser creditado em sua conta será de R$ OrdemServico.Customizado.VALOR_TOTAL_REEMBOLSO . 
Caso identifique alguma inconsistência, gentileza acionar o e-mail dires@bbts.com.br.
Atenciosamente,
CENTRAL DE SERVIÇOS

### [411225] Tarefa "Informar valor correspondente aos dias validados"
Responsável: Fila Dires (papel 1005)
- Operação PR0001 Preencher Campos
  - VALOR_TOTAL_REEMBOLSO "Valor Correspondente aos dias validados:" [TextBox Decimal → CP_ORDEM_SERVICO.VALOR_TOTAL_REEMBOLSO] obrigatório
  - FAVORECIDO_COBRA "Informe o Gerente Regional que irá aprovar a solicitação" [DropDownList String → CP_ORDEM_SERVICO.FAVORECIDO_COBRA] obrigatório
  - FAVORECIDO_TODOS "Informe o Superintendente que irá aproavar a solicitação" [DropDownList String → CP_ORDEM_SERVICO.FAVORECIDO_TODOS] obrigatório

### [411226] LinkInicial ""
Config: TipoMensagem=MensagemProcesso
**ScriptFormCarregado**
```python
Formulario['SIM_NAO_100'].Visivel = False
Formulario['SIM_NAO_100'].Habilitado = False
```
- Operação PR0001 Preencher Campos
  - SIM_NAO_100 "Validador" [DropDownList String(500) → CPE_CONTRATOS02.SIM_NAO_100] obrigatório
  - FAVORECIDO_TODOS "Favorecido" [DropDownList String → CP_ORDEM_SERVICO.FAVORECIDO_TODOS] obrigatório
**FAVORECIDO_TODOS.ScriptModificado**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
Formulario["MATRICULA"].Valor = ""

nomeFavorecido = ""
matricula = ""

if not String.IsNullOrEmpty(Formulario["FAVORECIDO_TODOS"].Valor):

    idFavorecidoCustom = Convert.ToInt32(Formulario["FAVORECIDO_TODOS"].Valor)
    favorecidoCustom = Pessoa.Carrega(idFavorecidoCustom)
    if favorecidoCustom != None:
        nomeFavorecido = favorecidoCustom.Nome
        orgaoFavorecido = favorecidoCustom.OrgaoId
    else:
        nomeFavorecido = OrdemServico.Favorecido.Nome
        orgaoFavorecido = OrdemServico.Favorecido.OrgaoId

    lista = Utils.ExecuteDataTable("SELECT C.NOME, C.FUNCAO_GRATIFICADA, C.DESC_COLABORADOR, C.MATRICULA, O.SIGLA SCR, SUBSTR(O.DESCRICAO,INSTR(O.DESCRICAO,'-')+1,LENGTH(O.DESCRICAO)) AS DESCRICAO, P.ID_ORGAO, P.TELEFONE TELEFONE, P.EMAIL EMAIL FROM PESSOA P INNER JOIN ORGAO O ON O.ID_ORGAO = P.ID_ORGAO INNER JOIN CAD_FUNCIONARIO_V C ON C.NOME = P.NOME AND LPAD(C.NUMERO_SUBCR_NIVEL1,5) = LPAD(O.SIGLA,5) AND DATA_DE_DEMISSAO IS NULL AND FIM_DATA_FUNCAO IS NULL AND P.NOME = '"+nomeFavorecido+"'" + " AND P.ID_ORGAO = '" + orgaoFavorecido.ToString() + "'" )
    
    for linha in lista.Rows:
        matricula = linha["MATRICULA"].ToString()
        
if matricula != "":
    Formulario["MATRICULA"].Valor = matricula
    Formulario["MATRICULA"].Visivel = True
    Formulario["MATRICULA"].Habilitado = False
```
  - MATRICULA "Matrícula" [TextBox Decimal → CP_ORDEM_SERVICO.MATRICULA] obrigatório
  - QTD_DIAS_HOMOL "Quantidade de Dias Úteis Validados para Pagamento" [TextBox Integer → CP_ORDEM_SERVICO.QTD_DIAS_HOMOL] obrigatório
  - VALOR_TOTAL_REEMBOLSO "Valor Total" [TextBox Decimal → CP_ORDEM_SERVICO.VALOR_TOTAL_REEMBOLSO] obrigatório
  - LOG_API "LOG API" [Memo String(2000) → CPE_DADOS.LOG_API] obrigatório
  - MES_REFERENCIA "Mês referência" [DropDownList String(2) → CPE_CSC.MES_REFERENCIA] obrigatório
  - ANO_REFERENCIA "Ano referência" [DropDownList String → CPE_CSC.ANO_REFERENCIA] obrigatório
- Associação de subprocesso: AssociacaoId=716; Nome=FERNANDO CAJANGO DIAS; FraseAssociacao=IUVP EM LOTE --> IUVP

### [411227] EventoInicial ""
Responsável: Pagamento IUVP  (papel 986)
Config: Configuracao={"ServicoIniciador":"<Nenhum>"}
TipoSolicitacao: Pagamento de IUVP Avulsa
**ScriptFormCarregado**
```python
if OrdemServico.Servico.Sigla == "IUVPSERVICO":
    Formulario['COMBOBOX_IUVP'].Visivel = True
else:
    Formulario['COMBOBOX_IUVP'].Visivel = False
```
- Operação PR0004 Associar Itens Configuração
  - anexo "E-mail com anuência de aprovação" classes: Anexo — RequeridoInicial=true
- Operação PR0001 Preencher Campos
  - FAVORECIDO_TODOS "Favorecido" [DropDownList String → CP_ORDEM_SERVICO.FAVORECIDO_TODOS] obrigatório
**FAVORECIDO_TODOS.ScriptModificado**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
Formulario["MATRICULA"].Valor = ""

nomeFavorecido = ""
matricula = ""

if not String.IsNullOrEmpty(Formulario["FAVORECIDO_TODOS"].Valor):

    idFavorecidoCustom = Convert.ToInt32(Formulario["FAVORECIDO_TODOS"].Valor)
    favorecidoCustom = Pessoa.Carrega(idFavorecidoCustom)
    if favorecidoCustom != None:
        nomeFavorecido = favorecidoCustom.Nome
        orgaoFavorecido = favorecidoCustom.OrgaoId
    else:
        nomeFavorecido = OrdemServico.Favorecido.Nome
        orgaoFavorecido = OrdemServico.Favorecido.OrgaoId

    lista = Utils.ExecuteDataTable("SELECT C.NOME, C.FUNCAO_GRATIFICADA, C.DESC_COLABORADOR, C.MATRICULA, O.SIGLA SCR, SUBSTR(O.DESCRICAO,INSTR(O.DESCRICAO,'-')+1,LENGTH(O.DESCRICAO)) AS DESCRICAO, P.ID_ORGAO, P.TELEFONE TELEFONE, P.EMAIL EMAIL FROM PESSOA P INNER JOIN ORGAO O ON O.ID_ORGAO = P.ID_ORGAO INNER JOIN CAD_FUNCIONARIO_V C ON C.NOME = P.NOME AND LPAD(C.NUMERO_SUBCR_NIVEL1,5) = LPAD(O.SIGLA,5) AND DATA_DE_DEMISSAO IS NULL AND FIM_DATA_FUNCAO IS NULL AND P.NOME = '"+nomeFavorecido+"'" + " AND P.ID_ORGAO = '" + orgaoFavorecido.ToString() + "'" )
    
    for linha in lista.Rows:
        matricula = linha["MATRICULA"].ToString()
        
if matricula != "":
    Formulario["MATRICULA"].Valor = matricula
    Formulario["MATRICULA"].Visivel = True
    Formulario["MATRICULA"].Habilitado = False
```
  - MATRICULA "Matrícula" [TextBox Decimal → CP_ORDEM_SERVICO.MATRICULA] obrigatório
  - QTD_DIAS_HOMOL "Quantidade de Dias Úteis Validados para Pagamento" [TextBox Integer → CP_ORDEM_SERVICO.QTD_DIAS_HOMOL] obrigatório
  - JUSTIFICATIVA "Justificativa" [TextBox String → CPE_CSC.JUSTIFICATIVA] obrigatório
  - COMBOBOX_IUVP "Tipo de Remoção" [DropDownList String → CPE_CONTRATOS.COMBOBOX_IUVP] obrigatório

### [411228] FimCancelamento ""

### [411229] Tarefa "Gestor do CAT aprova
"
Responsável: Gerente do Cliente (papel 10)
Config: Codigo=GERENTE
- Operação PR0002 Aprovar: MinimoAprovadores=1
  - (aprovação) QTD_DIAS_HOMOL "Quantidade de Dias Úteis Validados para Pagamento" [TextBox Integer → CP_ORDEM_SERVICO.QTD_DIAS_HOMOL]
  - item para aprovação "anexar FQ de remoção - FQ1343-006"
  - aprovador: Gerente Favorecido Todos (Unico)

### [411230] EventoFinal ""
Responsável: Favorecido (papel 76)
Config: TipoFinalizacao=NaoRealizado

## Papéis usados
### papel 10: Gerente do Cliente
Tipo=Script
**ScriptSelecaoAtores**
```python
from Venki.Supravizio.Processo.Custom import Ator
if OrdemServico.Cliente.Orgao.GestorId.ToString() == OrdemServico.ClienteId.ToString():
    Atores.Add(OrdemServico.Cliente.Orgao.OrgaoPai.Gestor)
else:
    Atores.Add(OrdemServico.Cliente.ObtemChefia(False))
```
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
### papel 385: Favorecido Todos
Tipo=Script
**ScriptSelecaoAtores**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
from Venki.Supravizio.Processo.Custom import Ator
if OrdemServico.GetCustom("FAVORECIDO_TODOS"):
    favorecido = Pessoa.Carrega(Convert.ToInt32(OrdemServico.GetCustom("FAVORECIDO_TODOS")))

    if favorecido != None:
        Atores.Adiciona(favorecido, "Favorecido")
```
### papel 550: Fila CSC - Financeiro
Tipo=RelacaoPessoas | pessoas: Fila CSC - Pagamentos
### papel 76: Favorecido
Tipo=PessoaOrdemServico; NomeCampoOcorrencia=Nativo.OrdemServico.Favorecido
**ScriptSelecaoAtores**
```python
from Venki.Supravizio.Processo.Custom import Ator
Atores.Adiciona(OrdemServico.Favorecido)
```
### papel 1005: Fila Dires
Tipo=RelacaoPessoas | pessoas: DANIELA CHAMPOSKI, FLAVIA BEATRIZ MARCOLINO DOS SANTOS, MIGUEL GILBERTO STUPKA, RODRIGO FLEURY DE PAULA, RAIANE MARIA FERREIRA LIMA, Fila DIRES
### papel 986: Pagamento IUVP 
Tipo=Script
**ScriptSelecaoAtores**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
from Venki.Supravizio.Processo.Custom import Ator
pessoas = DB.ExecuteDataTable("Select PESSOA.ID_PESSOA AS PESSOAS From PESSOA Where PESSOA.NOME In ('ROBERTO JUNIOR RIBEIRO', 'EDUARDO MASSAYUKI FUZYIRO', 'SANGELA DA SILVA MANUELA', 'MELISSA SANTANA VIEIRA', 'JULIO CESAR LUZ DOS SANTOS', 'RICARDO LENNO DOS SANTOS NAZARE', 'ANDERSON BODNAR', 'ANGELO RAFAEL ROSSETO', 'ERIKA SILVEIRA FREIRE MONTEIRO', 'DANIELLA FANHONI AVERSARI', 'FERNANDA APARECIDA MOTA', 'JURANDIR PAULO HALABURA', 'MOACIR PEREIRA DA SILVA FILHO', 'TAMIRES VICENTE MATEUS SANT ANA', 'CLEBER OLIVEIRA HENRIQUES JUNIOR', 'MARCELA ARAUJO DE OLIVEIRA DIAS MONTEIRO', 'EDER LUIZ ANTONIO JOIA', 'MARCOS ANTONIO SILVA DE MESQUITA', 'VANESSA SOARES ALCANTARA CABRAL', 'ELIEZER FEITOSA ARAGAO NETO', 'ANTONIO CARLOS BRAUN', 'CARLOS MAGNO LESSA GOMES', 'RAYONNIE SILVA DE FARIAS', 'LUCEMIR BOTELHO MALCHER JUNIOR', 'WELLINGTON NAZARENO DE SOUZA FERREIRA', 'MARCUS VINICIUS FOVALI MARSULO', 'UILIAN DA SILVA DE OLIVEIRA', 'ANTONIO CARLOS RODRIGUES FILHO', 'ANDRE AMADEU DE CARVALHO ANTUNES', 'JENNEFER FERREIRA DE SOUZA', 'DIETER ANDREI MARTEN', 'FLAVIO CELSO MACHADO', 'FRANCIVALDO OSTERNO DE SOUSA', 'RICARDO DE MORAES E SILVA', 'BERNARDETE DE LOURDES GUIZZARDI', 'MARCELO DE CASTRO STIVALETE', 'CAMILA MARCELINO SILVEIRA', 'JEFERSON SANTOS CAVALCANTE', 'FELIPE BARBOSA PALMA', 'CARLOS ALBERTO REZENDE SOUZA NETO', 'EMERSON MARTINS DOS SANTOS', 'VALMIR DAMBROS', 'IVANILSON AURELIO AMORIM DIAS', 'DIOGO TEIXEIRA JORGE', 'JANDERSON BALOTIN', 'ANA LUCIA VIEIRA DA SILVA', 'EDUARDO LUCAS OLINQUEVICZ TESSARO', 'FERNANDO AUGUSTO RODRIGUES BUENO', 'TATHIANA SCHMELZER SOARES', 'RENATO DA MOTA DIAS', 'SERGIO LUIZ CARDOSO', 'WALKIRIA ANTONELO', 'VAGNER LUIS MACHADO SOARES') AND PESSOA.ATIVO = 'Sim'")

for i in pessoas.Rows:
    pessoa = Pessoa.Carrega(i["PESSOAS"])
    Atores.Adiciona(pessoa)
```
### papel 237: Gerente Favorecido Todos
Tipo=Script
**ScriptSelecaoAtores**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
from Venki.Supravizio.Processo.Custom import Ator
if OrdemServico["FAVORECIDO_TODOS"]:
    favorecidoBBTec = Pessoa.Carrega(Convert.ToInt32(OrdemServico["FAVORECIDO_TODOS"]))
    gestor = favorecidoBBTec.ObtemChefia(False)
    if favorecidoBBTec == gestor:
        gestor = gestor.Orgao.OrgaoPai.Gestor
    Atores.Adiciona(gestor, "Gerente do Favorecido")
```

## Campos customizados usados (definição global)

### QTD_DIAS_HOMOL — Quatidade de dias úteis para homologação
TextBox Integer → CP_ORDEM_SERVICO.QTD_DIAS_HOMOL

### VALOR_TOTAL_REEMBOLSO — Valor Total
TextBox Decimal → CP_ORDEM_SERVICO.VALOR_TOTAL_REEMBOLSO

### SIGLA_SCR — Sigla do SCR
TextBox String → CP_ORDEM_SERVICO.SIGLA_SCR

### FAVORECIDO_COBRA — Colaborador BBTS
DropDownList String → CP_ORDEM_SERVICO.FAVORECIDO_COBRA
**LookupScript**
```python
Itens = DB.ExecuteDataTable("SELECT DISTINCT to_char(p.id_pessoa) as  id_pessoa, p.nome ||  ' (' || p.usuario_rede || ')' as nomemat FROM cp_pessoa cp inner join PESSOA P on cp.id_pessoa = p.id_pessoa WHERE 1=1 and (p.ativo = 'Sim' or p.ativo = 'Nao') order by nomemat")
```

### FAVORECIDO_TODOS — Favorecido
DropDownList String → CP_ORDEM_SERVICO.FAVORECIDO_TODOS
**LookupScript**
```python
Itens = DB.ExecuteDataTable("SELECT DISTINCT to_char(p.id_pessoa) as  id_pessoa,  p.nome ||  ' (' || p.usuario_rede || ') - '||f.status_matricula as nomemat FROM CAD_FUNCIONARIO_V F inner join cp_pessoa cp on f.matricula = CP.matricula inner join PESSOA P on cp.id_pessoa = p.id_pessoa order by nomemat")
```

### SIM_NAO_100 — Sim ou Não
DropDownList String(500) → CPE_CONTRATOS02.SIM_NAO_100
Itens: Sim;Não

### MATRICULA — Matrícula
TextBox Decimal → CP_ORDEM_SERVICO.MATRICULA

### LOG_API — LOG API
Memo String(2000) → CPE_DADOS.LOG_API

### MES_REFERENCIA — Mês referência
DropDownList String(2) → CPE_CSC.MES_REFERENCIA
Itens: 01;02;03;04;05;06;07;08;09;10;11;12

### ANO_REFERENCIA — Ano referência
DropDownList String → CPE_CSC.ANO_REFERENCIA

### JUSTIFICATIVA — Justificativa
TextBox String → CPE_CSC.JUSTIFICATIVA

### COMBOBOX_IUVP — Combobox IUVP
DropDownList String → CPE_CONTRATOS.COMBOBOX_IUVP
Itens: Desligamento; Adesão à Frota locada; Remoção a pedido do Funcionário; Remoção por Decisão Gerencial 
