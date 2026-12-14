# Fluxo:  Registrar apuração de indicador (RADI) — versão 2
Caminho: Fluxos > Programa de RVA Versão 2  Registrar apuração de indicador
XML: `XMLs para teste/Programa_de_RVA_Versão_2__Registrar_apuração_de_indicador.xml` | Supravizio 19.1.1 | SubProcessoId 28900 | DesenhoProcessoId 2771 | ProcessoId 216
Órgão dono: None | Responsável: None
Classe do subprocesso: Objetivo=Registrar apuração de indicador; DescricaoCliente=Registrar apuração de indicador; CriterioChargeBack=Nenhum; AcessoTotalAdmin=true; ReaberturaAutoAtendimento=true; VisibilidadeAutoAtendimento=Cliente; PublicarApontamentosAA=Nunca; ObjetivoPlano=Registrar apuração de indicador; PermiteVisualizacaoGestorSubNiveis=true
Serviços: Registro de Atividades Críticas (RAC)

## Grafo do fluxo
- [439991] Tarefa "Ajusta o Fluxo" {Cliente} → [439997] Aprovacao
- [439992] EventoIntermediarioMensagem "Justificativa da Reprovação " → [439991] Ajusta o Fluxo
- [439993] EventoIntermediarioMensagem "Destinatário" → [439995] Situação do chamado
- [439994] Tarefa "Consolidação a auditoria" {Favorecido Cobra} → [439996] 
- [439995] Tarefa "Situação do chamado" {Favorecido Cobra} → [439994] Consolidação a auditoria
- [439996] EventoFinal "" → (fim)
- [439997] Tarefa "Aprovacao" {Gerente Favorecido Cobra} → [G95220] Aprovado
- [439998] EventoInicial "" {Cliente} → [439997] Aprovacao
- [G95220] Gateway "Aprovado" → «Aprovado» [439993] Destinatário | «Reprovado» [439992] Justificativa da Reprovação 

## Gateways
### [G95220] Aprovado (DataBasedExclusiveDecision)
Codigo=APROVA
**ExpressaoComparacaoDecision**
```python
OrdemServico.PossuiAprovacao("APROVA")
```
- alternativa → [439993] Destinatário: OperadorDecision=Equal; ReferenciaDecision=Aprovado; SequenciaAvaliacao=0
**ValorComparacaoDecision**
```python
True
```
- alternativa → [439992] Justificativa da Reprovação : OperadorDecision=Equal; ReferenciaDecision=Reprovado; SequenciaAvaliacao=1
**ValorComparacaoDecision**
```python
False
```

## Atividades

### [439991] Tarefa "Ajusta o Fluxo"
Responsável: Cliente (papel 18)
**ScriptValidacao**
```python
if OrdemServico['ITEM_CHECKLIST_04'] == "Sim":
    if not OrdemServico.PossuiItem("ARQUIVO01"):
        Criticas.AdicionaPendencia("Por favor, anexar Documento de aprovação do ajuste")

if OrdemServico['ITEM_CHECKLIST_27'] == "IG-SEST":
    if not OrdemServico.PossuiItem("ARQUIVO04"):
        Criticas.AdicionaPendencia("Por favor, anexar Documento oficial")

if OrdemServico['ITEM_CHECKLIST_27'] == "Avaliação de Desempenho da Diretoria Executiva":
    if not OrdemServico.PossuiItem("ARQUIVO05"):
        Criticas.AdicionaPendencia("Por favor, anexar Documento da avaliação")

if OrdemServico['ITEM_CHECKLIST_27'] == "Ativação da PLR dos empregados":
    if not OrdemServico.PossuiItem("ARQUIVO02"):
        Criticas.AdicionaPendencia("Por favor, anexar Documento comprobatório")
```
**ScriptFormCarregado**
```python
#LABEL
Formulario['LABEL1'].Valor = "<div style='display: flex; justify-content: center; align-items: center;'><div style='display: flex; align-items: center; width: 100%; background: #0157C2; border-radius: 16px; padding: 2%;'><br><p style='flex: 1; text-align: center; color: white; font-weight: 600; font-size: 16px; font-family: Franklin Gothic Medium, Arial Narrow, Arial, sans-serif; margin: 0;'> Registrar apuração de indicador</p></div></div><br><br>";

Formulario['LABEL113'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> CAMPOS DA SOLICITAÇÃO </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

Formulario['LABEL11'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Unidade de Medida </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Itens
Formulario["ITEM_CHECKLIST_02"].Itens = "Pré-requisito;Módulo Base;Módulo Bônus"

Formulario["ITEM_CHECKLIST_03"].Itens = "Estimado; Realizado"

Formulario["ITEM_CHECKLIST_04"].Itens = "Sim; Não"

Formulario["ITEM_CHECKLIST_27"].Itens = "Lucro líquido contábil positivo;Ativação da PLR dos empregados;FCO ajustado / EBITDA;Retorno sobre o Patrimônio Líquido - RSPL;Índice de Eficiência Operacional;Índice de Perdas Operacionais;Impacto Social Positivo;Índice de Diversidade e Inclusão;IG-SEST;Avaliação de Desempenho da Diretoria Executiva;Lucro Líquido"

#Visivel
Formulario["DESCRICAO3"].Visivel = False
Formulario["DESCRICAO2"].Visivel = False
Formulario["AJUST_D_APROVACAO"].Visivel = False
Formulario["NUMERO14"].Visivel = False

#Habilitado
Formulario["ITEM_CHECKLIST_27"].Habilitado = False
Formulario["ITEM_CHECKLIST_46"].Habilitado = False

#Arquivo
Formulario["AJUST_OFICIAL"].Visivel = False
Formulario["AJUST_AVALIACAO"].Visivel = False
Formulario["AJUST_COMPROBATORIO"].Visivel = False

#Lucro líquido contábil positivo
Formulario["MOEDA4"].Visivel = False
Formulario["ITEM_CHECKLIST_153"].Visivel = False
Formulario["LABEL23"].Visivel = False
Formulario['LABEL23'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Lucro líquido contábil positivo </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'
Formulario["ITEM_CHECKLIST_153"].Itens = "Atendido; Não Atendido"

#Ativação da PLR dos empregados
Formulario["NUMERO9"].Visivel = False
Formulario["ITEM_CHECKLIST_07"].Visivel = False
Formulario["LABEL24"].Visivel = False
Formulario["DATA_ATIVIDADE"].Visivel = False
Formulario["AJUST_COMPROBATORIO"].Visivel = False
Formulario['LABEL24'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Ativação da PLR dos empregados </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'
Formulario["ITEM_CHECKLIST_07"].Itens = "Ativado; Não Ativado"

#FCO ajustado / EBITDA
Formulario["ITEM_CHECKLIST_119"].Itens = "Atendido;Não Atendido"
Formulario["MOEDA1"].Visivel = False
Formulario["LABEL18"].Visivel = False
Formulario["MOEDA2"].Visivel = False
Formulario["MOEDA3"].Visivel = False
Formulario["ITEM_CHECKLIST_119"].Visivel = False
Formulario["LABEL35"].Visivel = False
Formulario['LABEL18'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> FCO ajustado / EBITDA </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Retorno sobre o Patrimônio Líquido - RSPL
Formulario["NUMERO9"].Visivel = False
Formulario["MOEDA8"].Visivel = False
Formulario["MOEDA10"].Visivel = False
Formulario["LABEL36"].Visivel = False
Formulario["LABEL108"].Visivel = False
Formulario['LABEL108'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Retorno sobre o Patrimônio Líquido - RSPL </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Índice de Perdas Operacionais
Formulario["LABEL8"].Visivel = False
Formulario["LABEL28"].Visivel = False
Formulario["MOEDA11"].Visivel = False
Formulario["MOEDA12"].Visivel = False
Formulario["MOEDA13"].Visivel = False
Formulario['LABEL8'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Índice de Perdas Operacionais </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Impacto Social Positivo
Formulario["RVA_IMPACTO_SOCIAL"].Visivel = False
Formulario["LABEL112"].Visivel = False
Formulario['LABEL112'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Impacto Social Positivo </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Índice de Diversidade e Inclusão
Formulario["LABEL102"].Visivel = False
Formulario["NUMERO11"].Visivel = False
Formulario["NUMERO1"].Visivel = False
Formulario["NUMERO2"].Visivel = False
Formulario["NUMERO3"].Visivel = False
Formulario["NUMERO4"].Visivel = False
Formulario["NUMERO5"].Visivel = False
Formulario["NUMERO6"].Visivel = False
Formulario["NUMERO7"].Visivel = False
Formulario["NUMERO8"].Visivel = False
Formulario["ITEM_CHECKLIST_151"].Visivel = False
Formulario["DESCRICAO_UM"].Visivel = False
Formulario["NUMERO13"].Visivel = False
Formulario["ITEM_CHECKLIST_151"].Itens = "Sim;Não"
Formulario['LABEL102'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Índice de Diversidade e Inclusão </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#IG-SEST
Formulario["LABEL47"].Visivel = False
Formulario["NUMERO_FLOAT2"].Visivel = False
Formulario["OBS43"].Visivel = False
Formulario["DATA_ATIVIDADE5"].Visivel = False
Formulario['LABEL47'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> IG-SEST </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Avaliação de Desempenho da Diretoria Executiva
Formulario["LABEL110"].Visivel = False
Formulario["NUMERO10"].Visivel = False
Formulario["NUMERO_FLOAT3"].Visivel = False
Formulario["DATA_ATIVIDADE4"].Visivel = False
Formulario['LABEL110'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Avaliação de Desempenho da Diretoria Executiva </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Lucro Líquido
Formulario["LABEL75"].Visivel = False
Formulario["LABEL51"].Visivel = False
Formulario["MOEDA14"].Visivel = False
Formulario["MOEDA15"].Visivel = False
Formulario["NUMERO_FLOAT3"].Visivel = False
Formulario["MOEDA16"].Visivel = False
Formulario['LABEL75'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Lucro Líquido </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Índice de Eficiência Operacional
Formulario["LABEL39"].Visivel = False
Formulario["LABEL54"].Visivel = False
Formulario["MOEDA5"].Visivel = False
Formulario["MOEDA6"].Visivel = False
Formulario["MOEDA7"].Visivel = False
Formulario["MOEDA17"].Visivel = False
Formulario['LABEL39'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Índice de Eficiência Operacional </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Matriucla Automatica
Formulario["FAVORECIDO_COBRA"].Habilitado = True
Formulario["FAVORECIDO_COBRA"].Visivel = True

if OrdemServico.Servico is not None:
    OrdemServico.Assunto = OrdemServico.Servico.DescricaoCliente

# Preenche o cliente somente se ainda nao houver favorecido.
valorAtual = Formulario["FAVORECIDO_COBRA"].Valor

if valorAtual is None or Convert.ToString(valorAtual).strip() == "":
    idCliente = Convert.ToInt32(OrdemServico.ClienteId)

    favorecidoInicial = DB.ExecuteScalar(
        "SELECT TO_CHAR(p.id_pessoa) "
        "FROM pessoa p "
        "INNER JOIN cp_pessoa cp ON cp.id_pessoa = p.id_pessoa "
        "WHERE TIPO_COLABORADOR = 'Empregado' "
        "AND p.ativo = 'Sim' "
        "AND p.id_pessoa = " + str(idCliente)
    )

    if favorecidoInicial is not None:
        valorInicial = Convert.ToString(favorecidoInicial).strip()

        if valorInicial != "":
            Formulario["FAVORECIDO_COBRA"].Valor = valorInicial

# Atualiza matricula e cargo.
for campo in ["TE_MATRICULA", "TE_CARGO"]:
    Formulario[campo].Valor = ""
    Formulario[campo].Visivel = False
    Formulario[campo].Habilitado = False

valorFavorecido = Formulario["FAVORECIDO_COBRA"].Valor

if valorFavorecido is not None and Convert.ToString(valorFavorecido).strip() != "":
    idFavorecido = Convert.ToInt32(valorFavorecido)

    lista = Utils.ExecuteDataTable(
        "SELECT "
        "CASE "
        "WHEN p.cargo IS NOT NULL THEN p.cargo "
        "ELSE CAST(SUBSTR(C.CARGO, INSTR(C.CARGO,'|') + 1, "
        "LENGTH(C.CARGO)) AS NVARCHAR2(50)) "
        "END CARGO, "
        "CP.MATRICULA "
        "FROM PESSOA P "
        "INNER JOIN CP_PESSOA CP ON P.ID_PESSOA = CP.ID_PESSOA "
        "LEFT JOIN CAD_FUNCIONARIO_V C "
        "ON C.NOME = P.NOME AND C.DATA_DE_DEMISSAO IS NULL "
        "WHERE P.ID_PESSOA = " + str(idFavorecido)
    )

    if lista is not None and lista.Rows.Count > 0:
        for linha in lista.Rows:
            cargo = linha["CARGO"]
            matricula = linha["MATRICULA"]

            Formulario["TE_CARGO"].Valor = (
                "" if cargo is None else Convert.ToString(cargo)
            )
            Formulario["TE_MATRICULA"].Valor = (
                "" if matricula is None else Convert.ToString(matricula)
            )

        Formulario["TE_MATRICULA"].Visivel = True
        Formulario["TE_CARGO"].Visivel = True
```
- Operação PR0001 Preencher Campos
  - ITEM_CHECKLIST_46 "Área Responsável" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_46] obrigatório — Coluna=2
  - NUMERO2 "Percentual de Liderança Feminina" [TextBox String → CPE_TIP_SOL01.NUMERO2] obrigatório
**NUMERO2.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - NUMERO3 " Pessoas pretas, pardas e indígenas em liderança" [TextBox String → CPE_TIP_SOL01.NUMERO3] obrigatório — Coluna=2
**NUMERO3.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO3"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO3"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - NUMERO4 "Pessoas com deficiência em liderança" [TextBox String → CPE_TIP_SOL01.NUMERO4] obrigatório
**NUMERO4.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO4"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO4"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - NUMERO5 "Pessoas presentes em mais de um grupo" [TextBox String → CPE_TIP_SOL01.NUMERO5] obrigatório — Coluna=2
**NUMERO5.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO5"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO5"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - NUMERO7 "Percentual de Liderança Diversidade" [TextBox String → CPE_TIP_SOL01.NUMERO7] obrigatório — Coluna=2
**NUMERO7.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - NUMERO8 "Resultado antes da trava" [TextBox String → CPE_TIP_SOL01.NUMERO8] obrigatório
**NUMERO8.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - NUMERO6 "Quantidade consolidada da Liderança Diversidade" [TextBox String → CPE_TIP_SOL01.NUMERO6] obrigatório
**NUMERO6.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO6"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO6"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - ITEM_CHECKLIST_151 " Aplicação da trava" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_151] obrigatório — Coluna=2
**ITEM_CHECKLIST_151.ScriptModificado**
```python
Formulario["DESCRICAO_UM"].Visivel = False

if Formulario["ITEM_CHECKLIST_151"].Valor == "Sim":
    Formulario["DESCRICAO_UM"].Visivel = True
```
  - DESCRICAO_UM "Justificativa da aplicação da trava" [Memo String(2000) → CPE_CSC.DESCRICAO_UM] obrigatório
  - NUMERO13 "Resultado final do indicador" [TextBox String → CPE_TIP_SOL01.NUMERO13] obrigatório
**NUMERO13.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - LABEL47 "LABEL47" [Label String(2000) → CPE_PDCI2019.LABEL47] obrigatório
  - NUMERO_FLOAT2 "Pontuação alcançada" [TextBox Decimal → CPE_CSC.NUMERO_FLOAT2] obrigatório
**NUMERO_FLOAT2.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo

valor = Formulario["NUMERO_FLOAT2"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        try:
            numero = Convert.ToDecimal(
                valor,
                CultureInfo("pt-BR")
            )

            FormularioRegistro["NUMERO_FLOAT2"].Valor = numero

        except:
            FormularioRegistro["NUMERO_FLOAT2"].Valor = None
            Formulario.ExibeMensagem(
                "Informe um número válido, como 10,50."
            )
```
  - OBS43 "Versão da metodologia" [Memo String(900) → CPE_CSC.OBS43] obrigatório
  - DATA_ATIVIDADE5 "Data de divulgação da metodologia" [DatePicker DateTime → CPE_PESSOAS.DATA_ATIVIDADE5] obrigatório
  - LABEL110 "LABEL110" [Label String(2000) → CPE_CONTRATOS.LABEL110] obrigatório
  - NUMERO10 "Quantidade de avaliações considerados" [TextBox String → CPE_TIP_SOL01.NUMERO10] obrigatório
**NUMERO10.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO10"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO10"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - NUMERO_FLOAT3 "Média final das avaliações" [TextBox Decimal → CPE_CSC.NUMERO_FLOAT3] obrigatório — Coluna=2
**NUMERO_FLOAT3.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo

valor = Formulario["NUMERO_FLOAT3"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        try:
            numero = Convert.ToDecimal(
                valor,
                CultureInfo("pt-BR")
            )

            Formulario["NUMERO_FLOAT3"].Valor = numero

        except:
            Formulario["NUMERO_FLOAT3"].Valor = None
            Formulario.ExibeMensagem(
                "Informe um número válido, como 10,50."
            )
```
  - DATA_ATIVIDADE4 "Data da avaliação" [DatePicker DateTime → CPE_PESSOAS.DATA_ATIVIDADE4] obrigatório
  - LABEL75 "LABEL75" [Label String(2000) → CPE_CONTRATOS.LABEL75] obrigatório
  - LABEL51 "<br><br>Positivo<br><br>" [Label String(1000) → CPE_PDCI2019.LABEL51] obrigatório
  - MOEDA14 "Receita total" [TextBox String → CPE_TIP_SOL01.MOEDA14] obrigatório
**MOEDA14.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA15 "Gasto total" [TextBox String → CPE_TIP_SOL01.MOEDA15] obrigatório — Coluna=2
**MOEDA15.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA16 "Lucro Líquido apurado" [TextBox String → CPE_TIP_SOL01.MOEDA16] obrigatório
**MOEDA16.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - LABEL11 "Unidade de medida" [Label String(2000) → CPE_PDCI2019.LABEL11] obrigatório
  - JUSTIFICATIVA4 "Fonte dos dados" [Memo String → CPE_CONTRATOS.JUSTIFICATIVA4] obrigatório
  - JUSTIFICATIVA2 "Descrição resumida da origem e do método utilizado." [Memo String → CPE_CONTRATOS.JUSTIFICATIVA2] obrigatório
  - JUSTIFICATIVA3 "Informações complementares" [Memo String → CPE_CONTRATOS.JUSTIFICATIVA3]
  - ITEM_CHECKLIST_04 "Houve efeito extraordinário?" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_04] obrigatório
**ITEM_CHECKLIST_04.ScriptModificado**
```python
Formulario ["DESCRICAO3"].Visivel = False
Formulario ["DESCRICAO2"].Visivel = False
Formulario["D_APROVACAO"].Visivel = False
Formulario["NUMERO14"].Visivel = False

if Formulario["ITEM_CHECKLIST_04"].Valor == "Sim":
    Formulario ["DESCRICAO3"].Visivel = True
    Formulario ["DESCRICAO2"].Visivel = True
    Formulario["D_APROVACAO"].Visivel = True
    Formulario["NUMERO14"].Visivel = True
```
  - DESCRICAO3 "Descrição do efeito extraordinário" [Memo String(500) → CP_ORDEM_SERVICO.DESCRICAO3] obrigatório
  - DESCRICAO2 "Valor antes do ajuste" [Memo String(2000) → CP_ORDEM_SERVICO.DESCRICAO2] obrigatório
**DESCRICAO2.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - NUMERO14 "Valor depois do ajuste" [TextBox String → CPE_TIP_SOL01.NUMERO14] obrigatório — Coluna=2
**NUMERO14.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - LABEL1 "Texto Informativo" [Label String(2000) → CP_ORDEM_SERVICO.LABEL1] obrigatório
  - ITEM_CHECKLIST_27 "Tipo do Indicador" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_27] obrigatório
**ITEM_CHECKLIST_27.ScriptModificado**
```python
Formulario["MOEDA4"].Visivel = False
Formulario["ITEM_CHECKLIST_153"].Visivel = False
Formulario["LABEL23"].Visivel = False
Formulario["ITEM_CHECKLIST_07"].Visivel = False
Formulario["LABEL24"].Visivel = False
Formulario["DATA_ATIVIDADE"].Visivel = False
Formulario["AJUST_COMPROBATORIO"].Visivel = False
Formulario["MOEDA1"].Visivel = False
Formulario["LABEL18"].Visivel = False
Formulario["MOEDA2"].Visivel = False
Formulario["MOEDA3"].Visivel = False
Formulario["ITEM_CHECKLIST_119"].Visivel = False
Formulario["LABEL35"].Visivel = False
Formulario["MOEDA8"].Visivel = False
Formulario["MOEDA10"].Visivel = False
Formulario["LABEL36"].Visivel = False
Formulario["LABEL108"].Visivel = False
Formulario["LABEL39"].Visivel = False
Formulario["LABEL54"].Visivel = False
Formulario["MOEDA5"].Visivel = False
Formulario["MOEDA6"].Visivel = False
Formulario["MOEDA7"].Visivel = False
Formulario["LABEL8"].Visivel = False
Formulario["LABEL28"].Visivel = False
Formulario["MOEDA11"].Visivel = False
Formulario["MOEDA12"].Visivel = False
Formulario["MOEDA13"].Visivel = False
Formulario["RVA_IMPACTO_SOCIAL"].Visivel = False
Formulario["LABEL112"].Visivel = False
Formulario["LABEL102"].Visivel = False
Formulario["NUMERO1"].Visivel = False
Formulario["NUMERO2"].Visivel = False
Formulario["NUMERO3"].Visivel = False
Formulario["NUMERO4"].Visivel = False
Formulario["NUMERO5"].Visivel = False
Formulario["NUMERO6"].Visivel = False
Formulario["NUMERO7"].Visivel = False
Formulario["NUMERO8"].Visivel = False
Formulario["ITEM_CHECKLIST_151"].Visivel = False
Formulario["LABEL110"].Visivel = False
Formulario["NUMERO10"].Visivel = False
Formulario["LABEL23"].Visivel = False
Formulario["NUMERO_FLOAT3"].Visivel = False
Formulario["DATA_ATIVIDADE4"].Visivel = False
Formulario["AJUST_OFICIAL"].Visivel = False
Formulario["COMPROBATORIO"].Visivel = False
Formulario["AJUST_AVALIACAO"].Visivel = False
Formulario["NUMERO9"].Visivel = False
Formulario["NUMERO11"].Visivel = False
Formulario["MOEDA17"].Visivel = False
Formulario["DESCRICAO_UM"].Visivel = False
Formulario["LABEL47"].Visivel = False
Formulario["NUMERO_FLOAT2"].Visivel = False
Formulario["OBS43"].Visivel = False
Formulario["DATA_ATIVIDADE5"].Visivel = False

if Formulario["ITEM_CHECKLIST_27"].Valor == "Lucro líquido contábil positivo":
    Formulario["MOEDA4"].Visivel = True
    Formulario["ITEM_CHECKLIST_153"].Visivel = True
    Formulario["LABEL23"].Visivel = True
    
if Formulario["ITEM_CHECKLIST_27"].Valor == "Ativação da PLR dos empregados":
    Formulario["ITEM_CHECKLIST_07"].Visivel = True
    Formulario["LABEL24"].Visivel = True
    Formulario["DATA_ATIVIDADE"].Visivel = True
    Formulario["COMPROBATORIO"].Visivel = True
    Formulario["COMPROBATORIO"].Visivel = True
    Formulario["NUMERO9"].Visivel = True
    
if Formulario["ITEM_CHECKLIST_27"].Valor == "FCO ajustado / EBITDA":
    Formulario["MOEDA1"].Visivel = True
    Formulario["LABEL18"].Visivel = True
    Formulario["MOEDA2"].Visivel = True
    Formulario["MOEDA3"].Visivel = True
    Formulario["ITEM_CHECKLIST_119"].Visivel = True
    Formulario["LABEL35"].Visivel = True
    
if Formulario["ITEM_CHECKLIST_27"].Valor == "Retorno sobre o Patrimônio Líquido - RSPL":
    Formulario["MOEDA8"].Visivel = True
    Formulario["MOEDA10"].Visivel = True
    Formulario["LABEL36"].Visivel = True
    Formulario["LABEL108"].Visivel = True
    
if Formulario["ITEM_CHECKLIST_27"].Valor == "Índice de Eficiência Operacional":
    Formulario["LABEL39"].Visivel = True
    Formulario["LABEL54"].Visivel = True
    Formulario["MOEDA5"].Visivel = True
    Formulario["MOEDA6"].Visivel = True
    Formulario["MOEDA7"].Visivel = True
    Formulario["MOEDA17"].Visivel = True

if Formulario["ITEM_CHECKLIST_27"].Valor == "Índice de Perdas Operacionais":
    Formulario["LABEL8"].Visivel = True
    Formulario["LABEL28"].Visivel = True
    Formulario["MOEDA11"].Visivel = True
    Formulario["MOEDA12"].Visivel = True
    Formulario["MOEDA13"].Visivel = True
    
if Formulario["ITEM_CHECKLIST_27"].Valor == "Impacto Social Positivo":
    Formulario["RVA_IMPACTO_SOCIAL"].Visivel = True
    Formulario["LABEL112"].Visivel = True

if Formulario["ITEM_CHECKLIST_27"].Valor == "Índice de Diversidade e Inclusão":
    Formulario["NUMERO1"].Visivel = True
    Formulario["NUMERO2"].Visivel = True
    Formulario["NUMERO3"].Visivel = True
    Formulario["NUMERO4"].Visivel = True
    Formulario["NUMERO5"].Visivel = True
    Formulario["NUMERO6"].Visivel = True
    Formulario["NUMERO7"].Visivel = True
    Formulario["NUMERO8"].Visivel = True
    Formulario["ITEM_CHECKLIST_151"].Visivel = True
    Formulario["NUMERO13"].Visivel = True
    Formulario["LABEL102"].Visivel = True
    Formulario["NUMERO11"].Visivel = True

if Formulario["ITEM_CHECKLIST_27"].Valor == "Avaliação de Desempenho da Diretoria Executiva":
    Formulario["LABEL110"].Visivel = True
    Formulario["NUMERO10"].Visivel = True    
    Formulario["NUMERO_FLOAT3"].Visivel = True
    Formulario["DATA_ATIVIDADE4"].Visivel = True
    Formulario["AJUST_AVALIACAO"].Visivel = True

if Formulario["ITEM_CHECKLIST_27"].Valor == "IG-SEST":
    Formulario["LABEL47"].Visivel = True
    Formulario["NUMERO_FLOAT2"].Visivel = True
    Formulario["OBS43"].Visivel = True
    Formulario["DATA_ATIVIDADE5"].Visivel = True
    Formulario["AJUST_OFICIAL"].Visivel = True
    
if Formulario["ITEM_CHECKLIST_27"].Valor in [
    "Índice de Eficiência Operacional",
    "Retorno sobre o Patrimônio Líquido - RSPL",
    "FCO ajustado / EBITDA",
    "Lucro líquido contábil positivo"
]:
    Formulario["DESCRICAO_RESUMIDA"].Valor = "GECON"

elif Formulario["ITEM_CHECKLIST_27"].Valor == "Índice de Perdas Operacionais":
    Formulario["DESCRICAO_RESUMIDA"].Valor = "GERIC"

elif Formulario["ITEM_CHECKLIST_27"].Valor in [
    "Impacto Social Positivo",
    "IG-SEST",
    "Avaliação de Desempenho da Diretoria Executiva"
]:
    Formulario["DESCRICAO_RESUMIDA"].Valor = "GEEMP"

elif Formulario["ITEM_CHECKLIST_27"].Valor == "Ativação da PLR dos empregados":
    Formulario["DESCRICAO_RESUMIDA"].Valor = "GEPES"
```
  - DATA_RI "Data-base da apuração" [DatePicker DateTime → CPE_CSC.DATA_RI] obrigatório — Coluna=2
  - ITEM_CHECKLIST_03 "Situação do resultado" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_03] obrigatório
  - FAVORECIDO_COBRA "Colaborador BBTS" [DropDownList String → CP_ORDEM_SERVICO.FAVORECIDO_COBRA] obrigatório
**FAVORECIDO_COBRA.ScriptModificado**
```python
Formulario["FAVORECIDO_COBRA"].Habilitado = True
Formulario["FAVORECIDO_COBRA"].Visivel = True

if OrdemServico.Servico is not None:
    OrdemServico.Assunto = OrdemServico.Servico.DescricaoCliente

# Preenche o cliente somente se ainda nao houver favorecido.
valorAtual = Formulario["FAVORECIDO_COBRA"].Valor

if valorAtual is None or Convert.ToString(valorAtual).strip() == "":
    idCliente = Convert.ToInt32(OrdemServico.ClienteId)

    favorecidoInicial = DB.ExecuteScalar(
        "SELECT TO_CHAR(p.id_pessoa) "
        "FROM pessoa p "
        "INNER JOIN cp_pessoa cp ON cp.id_pessoa = p.id_pessoa "
        "WHERE TIPO_COLABORADOR = 'Empregado' "
        "AND p.ativo = 'Sim' "
        "AND p.id_pessoa = " + str(idCliente)
    )

    if favorecidoInicial is not None:
        valorInicial = Convert.ToString(favorecidoInicial).strip()

        if valorInicial != "":
            Formulario["FAVORECIDO_COBRA"].Valor = valorInicial

# Atualiza matricula e cargo.
for campo in ["TE_MATRICULA", "TE_CARGO"]:
    Formulario[campo].Valor = ""
    Formulario[campo].Visivel = False
    Formulario[campo].Habilitado = False

valorFavorecido = Formulario["FAVORECIDO_COBRA"].Valor

if valorFavorecido is not None and Convert.ToString(valorFavorecido).strip() != "":
    idFavorecido = Convert.ToInt32(valorFavorecido)

    lista = Utils.ExecuteDataTable(
        "SELECT "
        "CASE "
        "WHEN p.cargo IS NOT NULL THEN p.cargo "
        "ELSE CAST(SUBSTR(C.CARGO, INSTR(C.CARGO,'|') + 1, "
        "LENGTH(C.CARGO)) AS NVARCHAR2(50)) "
        "END CARGO, "
        "CP.MATRICULA "
        "FROM PESSOA P "
        "INNER JOIN CP_PESSOA CP ON P.ID_PESSOA = CP.ID_PESSOA "
        "LEFT JOIN CAD_FUNCIONARIO_V C "
        "ON C.NOME = P.NOME AND C.DATA_DE_DEMISSAO IS NULL "
        "WHERE P.ID_PESSOA = " + str(idFavorecido)
    )

    if lista is not None and lista.Rows.Count > 0:
        for linha in lista.Rows:
            cargo = linha["CARGO"]
            matricula = linha["MATRICULA"]

            Formulario["TE_CARGO"].Valor = (
                "" if cargo is None else Convert.ToString(cargo)
            )
            Formulario["TE_MATRICULA"].Valor = (
                "" if matricula is None else Convert.ToString(matricula)
            )

        Formulario["TE_MATRICULA"].Visivel = True
        Formulario["TE_CARGO"].Visivel = True
```
  - TE_MATRICULA "Matrícula" [TextBox String → CPE_CSC.TE_MATRICULA] obrigatório — Coluna=2
  - TE_CARGO "Cargo" [TextBox String → CPE_CSC.TE_CARGO] obrigatório
  - LABEL113 "LABEL113" [Label String(1000) → CPE_CONTRATOS02.LABEL113] obrigatório
  - ANO "Exercício da RVA (Ex.. 2026)" [TextBox Integer → CP_ORDEM_SERVICO.ANO] obrigatório
    - coluna NUMERO obrigatório
    - coluna NUMERONF obrigatório
  - ITEM_CHECKLIST_02 "Tipo de informação" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_02] obrigatório — Coluna=2
**ITEM_CHECKLIST_02.ScriptModificado**
```python
Formulario["ITEM_CHECKLIST_27"].Habilitado = False
Formulario["LABEL51"].Visivel = False
Formulario["MOEDA14"].Visivel = False
Formulario["MOEDA15"].Visivel = False
Formulario["NUMERO_FLOAT3"].Visivel = False
Formulario["MOEDA16"].Visivel = False
Formulario["LABEL75"].Visivel = False

if Formulario["ITEM_CHECKLIST_02"].Valor == "Pré-requisito":
    Formulario["ITEM_CHECKLIST_27"].Habilitado = True
    Formulario["ITEM_CHECKLIST_27"].Visivel = True
    Formulario["ITEM_CHECKLIST_27"].Itens = "Lucro líquido contábil positivo;Ativação da PLR dos empregados;FCO ajustado / EBITDA"

if Formulario["ITEM_CHECKLIST_02"].Valor == "Módulo Base":
    Formulario["ITEM_CHECKLIST_27"].Habilitado = True
    Formulario["ITEM_CHECKLIST_27"].Visivel = True
    Formulario["ITEM_CHECKLIST_27"].Itens = "Retorno sobre o Patrimônio Líquido - RSPL;Índice de Eficiência Operacional;Índice de Perdas Operacionais;Impacto Social Positivo;Índice de Diversidade e Inclusão;IG-SEST;Avaliação de Desempenho da Diretoria Executiva"
    

if Formulario["ITEM_CHECKLIST_02"].Valor == "Módulo Bônus":
    Formulario["ITEM_CHECKLIST_27"].Visivel = False
    Formulario["LABEL75"].Visivel = True
    Formulario["LABEL51"].Visivel = True
    Formulario["MOEDA14"].Visivel = True
    Formulario["MOEDA15"].Visivel = True
    Formulario["MOEDA16"].Visivel = True
```
  - LABEL23 "LABEL23" [Label String(500) → CPE_PDCI2019.LABEL23] obrigatório
  - MOEDA4 "Lucro líquido contábil apurado" [TextBox String → CPE_TIP_SOL01.MOEDA4] obrigatório
**MOEDA4.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - ITEM_CHECKLIST_153 "Situação do pré-requisito" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_153] obrigatório — Coluna=2
  - LABEL24 "LABEL24" [Label String(500) → CPE_PDCI2019.LABEL24] obrigatório
  - ITEM_CHECKLIST_07 "Situação da PLR" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_07] obrigatório
  - DATA_ATIVIDADE "Data da confirmação" [DatePicker DateTime → CP_ORDEM_SERVICO.DATA_ATIVIDADE] obrigatório — Coluna=2
  - LABEL18 "LABEL18" [Label String(1000) → CP_ORDEM_SERVICO.LABEL18] obrigatório
  - LABEL35 "<br><br><br>Referência regulamentar: Superior a 30%<br><br>" [Label String → CPE_PDCI2019.LABEL35] obrigatório
  - MOEDA1 "FCO ajustado" [TextBox String → CPE_TIP_SOL01.MOEDA1] obrigatório
**MOEDA1.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA2 "EBITDA" [TextBox String → CPE_TIP_SOL01.MOEDA2] obrigatório — Coluna=2
**MOEDA2.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA3 "Resultado percentual" [TextBox String → CPE_TIP_SOL01.MOEDA3] obrigatório
**MOEDA3.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - ITEM_CHECKLIST_119 "Situação do pré-requisito" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_119] obrigatório — Coluna=2
  - LABEL108 "LABEL108" [Label String(500) → CPE_CONTRATOS.LABEL108] obrigatório
  - LABEL36 "<br><br><br>Positivo<br><br>" [Label String → CPE_PDCI2019.LABEL36] obrigatório
  - MOEDA8 "Lucro Líquido do exercício Corrente" [TextBox String → CPE_TIP_SOL01.MOEDA8] obrigatório
**MOEDA8.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - NUMERO9 "Patrimônio Líquido do exercício anterior" [TextBox String → CPE_TIP_SOL01.NUMERO9] obrigatório — Coluna=2
**NUMERO9.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA10 "Resultado apurado" [TextBox String → CPE_TIP_SOL01.MOEDA10] obrigatório
**MOEDA10.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - LABEL39 "LABEL39" [Label String(2000) → CPE_PDCI2019.LABEL39] obrigatório
  - LABEL54 "<br><br>Negativo<br><br>" [Label String(1000) → CPE_PDCI2019.LABEL54] obrigatório
  - MOEDA5 "Custos totais" [TextBox String → CPE_TIP_SOL01.MOEDA5] obrigatório
**MOEDA5.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA6 "Despesas administrativas" [TextBox String → CPE_TIP_SOL01.MOEDA6] obrigatório — Coluna=2
**MOEDA6.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA7 "Receita Operacional Líquida - ROL" [TextBox String → CPE_TIP_SOL01.MOEDA7] obrigatório
**MOEDA7.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA17 "Resultado apurado" [TextBox String → CPE_TIP_SOL01.MOEDA17] obrigatório — Coluna=2
**MOEDA17.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - LABEL8 "LABEL8" [Label String(2000) → CPE_PDCI2019.LABEL8] obrigatório
  - LABEL28 "<br><br>Negativo<br><br>" [Label String(500) → CPE_PDCI2019.LABEL28] obrigatório
  - MOEDA11 "Perdas operacionais realizadas" [TextBox String → CPE_TIP_SOL01.MOEDA11] obrigatório
**MOEDA11.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA12 "Receita Operacional Bruta - ROB" [TextBox String → CPE_TIP_SOL01.MOEDA12] obrigatório — Coluna=2
**MOEDA12.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA13 "Resultado apurado" [TextBox String → CPE_TIP_SOL01.MOEDA13] obrigatório
**MOEDA13.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - LABEL112 "LABEL112" [Label String(500) → CPE_CONTRATOS.LABEL112] obrigatório
  - RVA_IMPACTO_SOCIAL "Impacto Social Positivo" [DataGrid RecordList → Z_00143_RVA_IMPACTO_SOCIAL.RVA_IMPACTO_SOCIAL] obrigatório
**RVA_IMPACTO_SOCIAL.ScriptModificado**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
if FormularioRegistro is not None:
    regras = {
        "Programa de dignidade menstrual": (
            "Número de pessoas atendidas",
            "Pessoas",
            "1 pessoa = 1 beneficiário"
        ),
        "Distribuição de alimentos": (
            "Quantidade distribuída",
            "kg",
            "Beneficiários = kg / 10"
        ),
        "Distribuição de água potável": (
            "Quantidade distribuída",
            "Litros",
            "Beneficiários = litros / 60"
        ),
        "Material escolar": (
            "Kits entregues",
            "Kits",
            "1 kit = 1 beneficiário"
        ),
        "Projeto Vôlei BSB Tec": (
            "Participantes nas atividades",
            "Participantes",
            "1 participante = 1 beneficiário"
        ),
        "Campanha Abrace": (
            "Tickets vendidos, atendimentos ou benefícios viabilizados",
            "Quantidade",
            "1 ticket/atendimento = 1 beneficiário"
        )
    }

    iniciativa = FormularioRegistro["INICIATIVA"].Valor
    dados = regras.get(iniciativa, ("", "", ""))

    FormularioRegistro["METRICA"].Valor = dados[0]
    FormularioRegistro["UNIDADE"].Valor = dados[1]
    FormularioRegistro["FATOR"].Valor = dados[2]

    FormularioRegistro["METRICA"].Habilitado = False
    FormularioRegistro["UNIDADE"].Habilitado = False
    FormularioRegistro["FATOR"].Habilitado = False
```
    - coluna METRICA obrigatório
    - coluna UNIDADE obrigatório
    - coluna FATOR obrigatório
    - coluna BENEFICIARIOS obrigatório
    - coluna QUANTIDADE obrigatório
    - coluna INICIATIVA obrigatório
  - LABEL102 "LABEL102" [Label String(1500) → CPE_CONTRATOS.LABEL102] obrigatório
  - NUMERO11 "Total de pessoas em cargos de Liderança" [TextBox String → CPE_TIP_SOL01.NUMERO11] obrigatório
**NUMERO11.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO11"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO11"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - NUMERO1 "Mulheres em cargos de liderança" [TextBox String → CPE_TIP_SOL01.NUMERO1] obrigatório — Coluna=2
**NUMERO1.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO1"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO1"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
- Operação PR0004 Associar Itens Configuração: Nome=AJUST_COMPROBATORIO
  - anexo "Documento comprobatório" classes: Arquivo 02 — RequeridoInicial=true
- Operação PR0004 Associar Itens Configuração: Nome=AJUST_D_APROVACAO
  - anexo "Documento de aprovação do ajuste" classes: Arquivo 01 — RequeridoInicial=true; PermiteMultiplosItens=true
- Operação PR0004 Associar Itens Configuração: Nome=AJUST_AVALIACAO
  - anexo "Documento da avaliação" classes: Arquivo 05 — RequeridoInicial=true
- Operação PR0004 Associar Itens Configuração: Nome=AJUST_OFICIAL
  - anexo "Documento oficial" classes: Arquivo 04 — RequeridoInicial=true
- Operação PR0004 Associar Itens Configuração
  - anexo "Memória de cálculo / evidência" classes: Arquivo — RequeridoInicial=true; PermiteMultiplosItens=true

### [439992] EventoIntermediarioMensagem "Justificativa da Reprovação "
Destinatário: Favorecido Cobra (papel 277)
ModeloComunicado: Aviso Reprovação -  Registrar apuração de indicador
Corpo do comunicado: Prezado(A)
Sua solicitação foi reprovada na Ordem Servico OrdemServico 
 Motivo da Reprovação: OrdemServico.Customizado.JUSTIFICATIVA8 
Atenciosamente,
Central de Serviços

### [439993] EventoIntermediarioMensagem "Destinatário"
Config: ListaDestinatarios=reconhecimentodepessoal@bbts.com.br
ModeloComunicado: Aviso Aprovação -  Registrar apuração de indicador
Corpo do comunicado: Prezado(A)
Prezados,
Encaminhamos, para conhecimento e consolidação do Programa RVA,
a apuração abaixo, aprovada pelo gestor responsável.
Número do chamado: OrdemServico.Numero
Exercício da RVA: OrdemServico.Customizado.ANO
Tipo de informação: OrdemServico.Customizado.ITEM_CHECKLIST_02
Data-base da apuração: OrdemServico.Customizado.DATA_RI 
Indicador: OrdemServico.Customizado.ITEM_CHECKLIST_27
Área responsável: OrdemServico.Customizado.ITEM_CHECKLIST_46 
Solicitante: OrdemServico.Cliente.Nome
Matrícula: OrdemServico.Customizado.TE_MATRICULA
Resultado informado: OrdemServico.Customizado.NUMERO_1
Data-base da apuração: OrdemServico.Customizado.DATA_INICIO
Fonte dos dados: OrdemServico.Customi…

### [439994] Tarefa "Consolidação a auditoria"
Responsável: Favorecido Cobra (papel 277)
Config: ScriptFormCarregado=# -*- coding: utf-8 -*-
# Consolidação a auditoria > Script Formulário Carregado.
# Consulta somente. Não incrementa versão nem sobrescreve histórico.
from Syst…
- Operação PR0001 Preencher Campos
  - LABEL90 "Versão do registro" [Label String(1300) → CPE_HOMOLOGACAO.LABEL90]
  - LABEL91 "Histórico de alterações do registro" [Label String(1300) → CPE_HOMOLOGACAO.LABEL91] — Coluna=2
  - LABEL92 "Versão da aprovação" [Label String(1300) → CPE_HOMOLOGACAO.LABEL92]
  - LABEL93 "Histórico da aprovação gerencial (resumo)" [Label String(1300) → CPE_HOMOLOGACAO.LABEL93] — Coluna=2
  - LABEL94 "Itens anexados à OS (resumo)" [Label String(1300) → CPE_HOMOLOGACAO.LABEL94]

### [439995] Tarefa "Situação do chamado"
Responsável: Favorecido Cobra (papel 277)
Config: ScriptFormCarregado=# -*- coding: utf-8 -*-
# Situação do chamado > Script Formulário Carregado.
# Leitura de dados nativos. Não envia mensagens nem altera a responsabilidade.
from…
- Operação PR0001 Preencher Campos
  - LABEL80 "Número do chamado" [Label String → CPE_CONTRATOS.LABEL80]
  - LABEL81 "Data e hora da abertura" [Label String → CPE_CONTRATOS.LABEL81] — Coluna=2
  - LABEL82 "Situação do chamado" [Label String → CPE_CONTRATOS.LABEL82]
  - LABEL83 "Decisão do gestor" [Label String → CPE_CONTRATOS.LABEL83] — Coluna=2
  - LABEL84 "Justificativa do gestor" [Label String → CPE_CONTRATOS.LABEL84]
  - LABEL85 "Data e hora da decisão" [Label String(500) → CPE_CONTRATOS.LABEL85] — Coluna=2
  - LABEL86 "Gestor que decidiu" [Label String → CPE_CONTRATOS.LABEL86]
  - LABEL87 "Destinatário configurado no evento" [Label String → CPE_CONTRATOS.LABEL87] — Coluna=2
  - LABEL88 "Data e hora do envio" [Label String → CPE_CONTRATOS.LABEL88]
  - LABEL89 "Situação do envio" [Label String → CPE_CONTRATOS.LABEL89] — Coluna=2

### [439996] EventoFinal ""

### [439997] Tarefa "Aprovacao"
Responsável: Gerente Favorecido Cobra (papel 278)
Config: Codigo=APROVA
- Operação PR0002 Aprovar: MinimoAprovadores=1; ReprovarImediato=true; ObrigatoriedadeMotivo=Nenhuma
  - (aprovação) MOEDA2 "EBITDA" [TextBox String → CPE_TIP_SOL01.MOEDA2]
  - (aprovação) MOEDA6 "Despesas administrativas" [TextBox String → CPE_TIP_SOL01.MOEDA6]
  - (aprovação) MOEDA7 "Receita Operacional Líquida - ROL" [TextBox String → CPE_TIP_SOL01.MOEDA7]
  - (aprovação) MOEDA13 "Resultado apurado" [TextBox String → CPE_TIP_SOL01.MOEDA13]
  - (aprovação) NUMERO4 "Pessoas com deficiência em liderança" [TextBox String → CPE_TIP_SOL01.NUMERO4]
  - (aprovação) DESCRICAO_UM "Justificativa da aplicação da trava" [Memo String(2000) → CPE_CSC.DESCRICAO_UM]
  - (aprovação) DATA_ATIVIDADE4 "Data da avaliação" [DatePicker DateTime → CPE_PESSOAS.DATA_ATIVIDADE4]
  - (aprovação) MOEDA14 "Receita total" [TextBox String → CPE_TIP_SOL01.MOEDA14]
  - (aprovação) ITEM_CHECKLIST_02 "Tipo de informação" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_02]
  - (aprovação) ITEM_CHECKLIST_27 "Tipo do Indicador" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_27]
  - (aprovação) ITEM_CHECKLIST_07 "Situação da PLR" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_07]
  - (aprovação) TE_NOME_EMPREGADO "Nome do empregado" [DropDownList String → CPE_CSC.TE_NOME_EMPREGADO]
  - (aprovação) MOEDA1 "FCO ajustado" [TextBox String → CPE_TIP_SOL01.MOEDA1]
  - (aprovação) OBS43 "Versão da metodologia" [Memo String(900) → CPE_CSC.OBS43]
  - (aprovação) DESCRICAO2 "Valor antes do ajuste" [Memo String(2000) → CP_ORDEM_SERVICO.DESCRICAO2]
  - (aprovação) ANO "Exercício da RVA (Ex.. 2026)" [TextBox Integer → CP_ORDEM_SERVICO.ANO]
  - (aprovação) ITEM_CHECKLIST_03 "Situação do resultado" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_03]
  - (aprovação) ITEM_CHECKLIST_46 "Área Responsável" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_46]
  - (aprovação) MOEDA4 "Lucro líquido contábil apurado" [TextBox String → CPE_TIP_SOL01.MOEDA4]
  - (aprovação) MOEDA8 "Lucro Líquido do exercício Corrente" [TextBox String → CPE_TIP_SOL01.MOEDA8]
  - (aprovação) NUMERO9 "Patrimônio Líquido do exercício anterior" [TextBox String → CPE_TIP_SOL01.NUMERO9]
  - (aprovação) MOEDA5 "Custos totais" [TextBox String → CPE_TIP_SOL01.MOEDA5]
  - (aprovação) MOEDA11 "Perdas operacionais realizadas" [TextBox String → CPE_TIP_SOL01.MOEDA11]
  - (aprovação) RVA_IMPACTO_SOCIAL "Impacto Social Positivo" [DataGrid RecordList → Z_00143_RVA_IMPACTO_SOCIAL.RVA_IMPACTO_SOCIAL]
  - (aprovação) NUMERO11 "Total de pessoas em cargos de Liderança" [TextBox String → CPE_TIP_SOL01.NUMERO11]
  - (aprovação) NUMERO7 "Percentual de Liderança Diversidade" [TextBox String → CPE_TIP_SOL01.NUMERO7]
  - (aprovação) NUMERO_FLOAT2 "Pontuação alcançada" [TextBox Decimal → CPE_CSC.NUMERO_FLOAT2]
  - (aprovação) JUSTIFICATIVA2 "Descrição resumida da origem e do método utilizado." [Memo String → CPE_CONTRATOS.JUSTIFICATIVA2]
  - (aprovação) DATA_ATIVIDADE "Data da confirmação" [DatePicker DateTime → CP_ORDEM_SERVICO.DATA_ATIVIDADE]
  - (aprovação) NUMERO3 "Pessoas pretas, pardas e indígenas em liderança" [TextBox String → CPE_TIP_SOL01.NUMERO3]
  - (aprovação) NUMERO5 "Pessoas presentes em mais de um grupo" [TextBox String → CPE_TIP_SOL01.NUMERO5]
  - (aprovação) ITEM_CHECKLIST_151 "Aplicação da trava" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_151]
  - (aprovação) NUMERO_FLOAT3 "Média final das avaliações" [TextBox Decimal → CPE_CSC.NUMERO_FLOAT3]
  - (aprovação) JUSTIFICATIVA3 "Informações complementares" [Memo String → CPE_CONTRATOS.JUSTIFICATIVA3]
  - (aprovação) DESCRICAO3 "Descrição do efeito extraordinário" [Memo String(500) → CP_ORDEM_SERVICO.DESCRICAO3]
  - (aprovação) ITEM_CHECKLIST_153 "Situação do pré-requisito" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_153]
  - (aprovação) ITEM_CHECKLIST_119 "Situação do pré-requisito" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_119]
  - (aprovação) MOEDA12 "Receita Operacional Bruta - ROB" [TextBox String → CPE_TIP_SOL01.MOEDA12]
  - (aprovação) NUMERO14 "Valor depois do ajuste" [TextBox String → CPE_TIP_SOL01.NUMERO14]
  - (aprovação) NUMERO2 "Percentual de Liderança Feminina" [TextBox String → CPE_TIP_SOL01.NUMERO2]
  - (aprovação) MOEDA3 "Resultado percentual" [TextBox String → CPE_TIP_SOL01.MOEDA3]
  - (aprovação) MOEDA17 "Resultado apurado" [TextBox String → CPE_TIP_SOL01.MOEDA17]
  - (aprovação) NUMERO8 "Resultado antes da trava" [TextBox String → CPE_TIP_SOL01.NUMERO8]
  - (aprovação) JUSTIFICATIVA4 "Fonte dos dados" [Memo String → CPE_CONTRATOS.JUSTIFICATIVA4]
  - (aprovação) ITEM_CHECKLIST_04 "Houve efeito extraordinário?" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_04]
  - (aprovação) TE_MATRICULA "Matrícula" [TextBox String → CPE_CSC.TE_MATRICULA]
  - (aprovação) TE_CARGO "Cargo" [TextBox String → CPE_CSC.TE_CARGO]
  - (aprovação) DATA_RI "Data-base da apuração" [DatePicker DateTime → CPE_CSC.DATA_RI]
  - (aprovação) MOEDA10 "Resultado apurado" [TextBox String → CPE_TIP_SOL01.MOEDA10]
  - (aprovação) NUMERO13 "Resultado final do indicador" [TextBox String → CPE_TIP_SOL01.NUMERO13]
  - (aprovação) DATA_ATIVIDADE5 "Data de divulgação da metodologia" [DatePicker DateTime → CPE_PESSOAS.DATA_ATIVIDADE5]
  - (aprovação) MOEDA15 "Gasto total" [TextBox String → CPE_TIP_SOL01.MOEDA15]
  - (aprovação) MOEDA16 "Lucro Líquido apurado" [TextBox String → CPE_TIP_SOL01.MOEDA16]
  - (aprovação) NUMERO1 "Mulheres em cargos de liderança" [TextBox String → CPE_TIP_SOL01.NUMERO1]
  - (aprovação) NUMERO6 "Quantidade consolidada da Liderança Diversidade" [TextBox String → CPE_TIP_SOL01.NUMERO6]
  - (aprovação) NUMERO10 "Quantidade de avaliações considerados" [TextBox String → CPE_TIP_SOL01.NUMERO10]
  - (aprovação) JUSTIFICATIVA8 "Motivo da Reprovação" [Memo String → CPE_CONTRATOS.JUSTIFICATIVA8] — Obrigatoriedade=Reprovacao
  - item para aprovação "Documento de aprovação do ajuste"
  - item para aprovação "Memória de cálculo / evidência"
  - item para aprovação "Documento comprobatório"
  - item para aprovação " Documento oficial"
  - item para aprovação "Documento da avaliação"
  - aprovador: Gerente Favorecido Cobra (Unico)

### [439998] EventoInicial ""
Responsável: Cliente (papel 18)
TipoSolicitacao:  Registrar apuração de indicador
**ScriptValidacao**
```python
if OrdemServico['ITEM_CHECKLIST_04'] == "Sim":
    if not OrdemServico.PossuiItem("ARQUIVO01"):
        Criticas.AdicionaPendencia("Por favor, anexar Documento de aprovação do ajuste")

if OrdemServico['ITEM_CHECKLIST_27'] == "IG-SEST":
    if not OrdemServico.PossuiItem("ARQUIVO04"):
        Criticas.AdicionaPendencia("Por favor, anexar Documento oficial")

if OrdemServico['ITEM_CHECKLIST_27'] == "Avaliação de Desempenho da Diretoria Executiva":
    if not OrdemServico.PossuiItem("ARQUIVO05"):
        Criticas.AdicionaPendencia("Por favor, anexar Documento da avaliação")

if OrdemServico['ITEM_CHECKLIST_27'] == "Ativação da PLR dos empregados":
    if not OrdemServico.PossuiItem("ARQUIVO02"):
        Criticas.AdicionaPendencia("Por favor, anexar Documento comprobatório")
```
**ScriptFormCarregado**
```python
#LABEL
Formulario['LABEL113'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> CAMPOS DA SOLICITAÇÃO </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

Formulario['LABEL11'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Unidade de Medida </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Itens
Formulario["ITEM_CHECKLIST_02"].Itens = "Pré-requisito;Módulo Base;Módulo Bônus"

Formulario["ITEM_CHECKLIST_03"].Itens = "Estimado; Realizado"

Formulario["ITEM_CHECKLIST_04"].Itens = "Sim; Não"

Formulario["ITEM_CHECKLIST_27"].Itens = "Lucro líquido contábil positivo;Ativação da PLR dos empregados;FCO ajustado / EBITDA;Retorno sobre o Patrimônio Líquido - RSPL;Índice de Eficiência Operacional;Índice de Perdas Operacionais;Impacto Social Positivo;Índice de Diversidade e Inclusão;IG-SEST;Avaliação de Desempenho da Diretoria Executiva;Lucro Líquido"

#Visivel
Formulario["DESCRICAO3"].Visivel = False
Formulario["DESCRICAO2"].Visivel = False
Formulario["D_APROVACAO"].Visivel = False
Formulario["NUMERO14"].Visivel = False

#Habilitado
Formulario["ITEM_CHECKLIST_27"].Habilitado = False
Formulario["ITEM_CHECKLIST_46"].Habilitado = False


#Arquivo
Formulario["OFICIAL"].Visivel = False
Formulario["AVALIACAO"].Visivel = False
Formulario["COMPROBATORIO"].Visivel = False

#Lucro líquido contábil positivo
Formulario["MOEDA4"].Visivel = False
Formulario["ITEM_CHECKLIST_153"].Visivel = False
Formulario["LABEL23"].Visivel = False
Formulario['LABEL23'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Lucro líquido contábil positivo </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'
Formulario["ITEM_CHECKLIST_153"].Itens = "Atendido; Não Atendido"

#Ativação da PLR dos empregados
Formulario["NUMERO9"].Visivel = False
Formulario["ITEM_CHECKLIST_07"].Visivel = False
Formulario["LABEL24"].Visivel = False
Formulario["DATA_ATIVIDADE"].Visivel = False
Formulario["COMPROBATORIO"].Visivel = False
Formulario['LABEL24'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Ativação da PLR dos empregados </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'
Formulario["ITEM_CHECKLIST_07"].Itens = "Ativado; Não Ativado"

#FCO ajustado / EBITDA
Formulario["ITEM_CHECKLIST_119"].Itens = "Atendido;Não Atendido"
Formulario["MOEDA1"].Visivel = False
Formulario["LABEL18"].Visivel = False
Formulario["MOEDA2"].Visivel = False
Formulario["MOEDA3"].Visivel = False
Formulario["ITEM_CHECKLIST_119"].Visivel = False
Formulario["LABEL35"].Visivel = False
Formulario['LABEL18'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> FCO ajustado / EBITDA </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Retorno sobre o Patrimônio Líquido - RSPL
Formulario["NUMERO9"].Visivel = False
Formulario["MOEDA8"].Visivel = False
Formulario["MOEDA10"].Visivel = False
Formulario["LABEL36"].Visivel = False
Formulario["LABEL108"].Visivel = False
Formulario['LABEL108'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Retorno sobre o Patrimônio Líquido - RSPL </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Índice de Perdas Operacionais
Formulario["LABEL8"].Visivel = False
Formulario["LABEL28"].Visivel = False
Formulario["MOEDA11"].Visivel = False
Formulario["MOEDA12"].Visivel = False
Formulario["MOEDA13"].Visivel = False
Formulario['LABEL8'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Índice de Perdas Operacionais </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Impacto Social Positivo
Formulario["RVA_IMPACTO_SOCIAL"].Visivel = False
Formulario["LABEL112"].Visivel = False
Formulario['LABEL112'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Impacto Social Positivo </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Índice de Diversidade e Inclusão
Formulario["LABEL102"].Visivel = False
Formulario["NUMERO11"].Visivel = False
Formulario["NUMERO1"].Visivel = False
Formulario["NUMERO2"].Visivel = False
Formulario["NUMERO3"].Visivel = False
Formulario["NUMERO4"].Visivel = False
Formulario["NUMERO5"].Visivel = False
Formulario["NUMERO6"].Visivel = False
Formulario["NUMERO7"].Visivel = False
Formulario["NUMERO8"].Visivel = False
Formulario["ITEM_CHECKLIST_151"].Visivel = False
Formulario["DESCRICAO_UM"].Visivel = False
Formulario["NUMERO13"].Visivel = False
Formulario["ITEM_CHECKLIST_151"].Itens = "Sim;Não"
Formulario['LABEL102'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Índice de Diversidade e Inclusão </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#IG-SEST
Formulario["LABEL47"].Visivel = False
Formulario["NUMERO_FLOAT2"].Visivel = False
Formulario["OBS43"].Visivel = False
Formulario["DATA_ATIVIDADE5"].Visivel = False
Formulario['LABEL47'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> IG-SEST </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Avaliação de Desempenho da Diretoria Executiva
Formulario["LABEL110"].Visivel = False
Formulario["NUMERO10"].Visivel = False
Formulario["NUMERO_FLOAT3"].Visivel = False
Formulario["DATA_ATIVIDADE4"].Visivel = False
Formulario['LABEL110'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Avaliação de Desempenho da Diretoria Executiva </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Lucro Líquido
Formulario["LABEL75"].Visivel = False
Formulario["LABEL51"].Visivel = False
Formulario["MOEDA14"].Visivel = False
Formulario["MOEDA15"].Visivel = False
Formulario["NUMERO_FLOAT3"].Visivel = False
Formulario["MOEDA16"].Visivel = False
Formulario['LABEL75'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Lucro Líquido </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Índice de Eficiência Operacional
Formulario["LABEL39"].Visivel = False
Formulario["LABEL54"].Visivel = False
Formulario["MOEDA5"].Visivel = False
Formulario["MOEDA6"].Visivel = False
Formulario["MOEDA7"].Visivel = False
Formulario["MOEDA17"].Visivel = False
Formulario['LABEL39'].Valor = '<br><br><div style="display: flex; align-items: center; text-align: center;"><span style="flex: 1; border-bottom: 1px solid blue; margin-right: .25em; margin: 0 5%;"></span> <span style="font-size: 16px; color: red; margin: 0 15px; font-weight: 800;"> Índice de Eficiência Operacional </span>  <span style="flex: 1; border-bottom: 1px solid blue; margin-left: .25em; margin: 0 5%;"></span></div><br><br>'

#Matriucla Automatica
Formulario["FAVORECIDO_COBRA"].Habilitado = True
Formulario["FAVORECIDO_COBRA"].Visivel = True

if OrdemServico.Servico is not None:
    OrdemServico.Assunto = OrdemServico.Servico.DescricaoCliente

# Preenche o cliente somente se ainda nao houver favorecido.
valorAtual = Formulario["FAVORECIDO_COBRA"].Valor

if valorAtual is None or Convert.ToString(valorAtual).strip() == "":
    idCliente = Convert.ToInt32(OrdemServico.ClienteId)

    favorecidoInicial = DB.ExecuteScalar(
        "SELECT TO_CHAR(p.id_pessoa) "
        "FROM pessoa p "
        "INNER JOIN cp_pessoa cp ON cp.id_pessoa = p.id_pessoa "
        "WHERE TIPO_COLABORADOR = 'Empregado' "
        "AND p.ativo = 'Sim' "
        "AND p.id_pessoa = " + str(idCliente)
    )

    if favorecidoInicial is not None:
        valorInicial = Convert.ToString(favorecidoInicial).strip()

        if valorInicial != "":
            Formulario["FAVORECIDO_COBRA"].Valor = valorInicial

# Atualiza matricula e cargo.
for campo in ["TE_MATRICULA", "TE_CARGO"]:
    Formulario[campo].Valor = ""
    Formulario[campo].Visivel = False
    Formulario[campo].Habilitado = False

valorFavorecido = Formulario["FAVORECIDO_COBRA"].Valor

if valorFavorecido is not None and Convert.ToString(valorFavorecido).strip() != "":
    idFavorecido = Convert.ToInt32(valorFavorecido)

    lista = Utils.ExecuteDataTable(
        "SELECT "
        "CASE "
        "WHEN p.cargo IS NOT NULL THEN p.cargo "
        "ELSE CAST(SUBSTR(C.CARGO, INSTR(C.CARGO,'|') + 1, "
        "LENGTH(C.CARGO)) AS NVARCHAR2(50)) "
        "END CARGO, "
        "CP.MATRICULA "
        "FROM PESSOA P "
        "INNER JOIN CP_PESSOA CP ON P.ID_PESSOA = CP.ID_PESSOA "
        "LEFT JOIN CAD_FUNCIONARIO_V C "
        "ON C.NOME = P.NOME AND C.DATA_DE_DEMISSAO IS NULL "
        "WHERE P.ID_PESSOA = " + str(idFavorecido)
    )

    if lista is not None and lista.Rows.Count > 0:
        for linha in lista.Rows:
            cargo = linha["CARGO"]
            matricula = linha["MATRICULA"]

            Formulario["TE_CARGO"].Valor = (
                "" if cargo is None else Convert.ToString(cargo)
            )
            Formulario["TE_MATRICULA"].Valor = (
                "" if matricula is None else Convert.ToString(matricula)
            )

        Formulario["TE_MATRICULA"].Visivel = True
        Formulario["TE_CARGO"].Visivel = True
```
- Operação PR0001 Preencher Campos
  - MOEDA2 "EBITDA" [TextBox String → CPE_TIP_SOL01.MOEDA2] obrigatório — Coluna=2
**MOEDA2.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA3 "Resultado percentual" [TextBox String → CPE_TIP_SOL01.MOEDA3] obrigatório
**MOEDA3.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - ITEM_CHECKLIST_119 "Situação do pré-requisito" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_119] obrigatório — Coluna=2
  - LABEL108 "LABEL108" [Label String(500) → CPE_CONTRATOS.LABEL108] obrigatório
  - LABEL36 "<br><br><br>Positivo<br><br>" [Label String → CPE_PDCI2019.LABEL36] obrigatório
  - MOEDA8 "Lucro Líquido do exercício Corrente" [TextBox String → CPE_TIP_SOL01.MOEDA8] obrigatório
**MOEDA8.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - NUMERO9 "Patrimônio Líquido do exercício anterior" [TextBox String → CPE_TIP_SOL01.NUMERO9] obrigatório — Coluna=2
**NUMERO9.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA10 "Resultado apurado" [TextBox String → CPE_TIP_SOL01.MOEDA10] obrigatório
**MOEDA10.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - LABEL39 "LABEL39" [Label String(2000) → CPE_PDCI2019.LABEL39] obrigatório
  - LABEL54 "<br><br>Negativo<br><br>" [Label String(1000) → CPE_PDCI2019.LABEL54] obrigatório
  - MOEDA5 "Custos totais" [TextBox String → CPE_TIP_SOL01.MOEDA5] obrigatório
**MOEDA5.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA6 "Despesas administrativas" [TextBox String → CPE_TIP_SOL01.MOEDA6] obrigatório — Coluna=2
**MOEDA6.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA7 "Receita Operacional Líquida - ROL" [TextBox String → CPE_TIP_SOL01.MOEDA7] obrigatório
**MOEDA7.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA17 "Resultado apurado" [TextBox String → CPE_TIP_SOL01.MOEDA17] obrigatório — Coluna=2
**MOEDA17.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - LABEL8 "LABEL8" [Label String(2000) → CPE_PDCI2019.LABEL8] obrigatório
  - LABEL28 "<br><br>Negativo<br><br>" [Label String(500) → CPE_PDCI2019.LABEL28] obrigatório
  - MOEDA11 "Perdas operacionais realizadas" [TextBox String → CPE_TIP_SOL01.MOEDA11] obrigatório
**MOEDA11.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA12 "Receita Operacional Bruta - ROB" [TextBox String → CPE_TIP_SOL01.MOEDA12] obrigatório — Coluna=2
**MOEDA12.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA13 "Resultado apurado" [TextBox String → CPE_TIP_SOL01.MOEDA13] obrigatório
**MOEDA13.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - LABEL112 "LABEL112" [Label String(500) → CPE_CONTRATOS.LABEL112] obrigatório
  - RVA_IMPACTO_SOCIAL "Impacto Social Positivo" [DataGrid RecordList → Z_00143_RVA_IMPACTO_SOCIAL.RVA_IMPACTO_SOCIAL] obrigatório
**RVA_IMPACTO_SOCIAL.ScriptModificado**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
if FormularioRegistro is not None:
    regras = {
        "Programa de dignidade menstrual": (
            "Número de pessoas atendidas",
            "Pessoas",
            "1 pessoa = 1 beneficiário"
        ),
        "Distribuição de alimentos": (
            "Quantidade distribuída",
            "kg",
            "Beneficiários = kg / 10"
        ),
        "Distribuição de água potável": (
            "Quantidade distribuída",
            "Litros",
            "Beneficiários = litros / 60"
        ),
        "Material escolar": (
            "Kits entregues",
            "Kits",
            "1 kit = 1 beneficiário"
        ),
        "Projeto Vôlei BSB Tec": (
            "Participantes nas atividades",
            "Participantes",
            "1 participante = 1 beneficiário"
        ),
        "Campanha Abrace": (
            "Tickets vendidos, atendimentos ou benefícios viabilizados",
            "Quantidade",
            "1 ticket/atendimento = 1 beneficiário"
        )
    }

    iniciativa = FormularioRegistro["INICIATIVA"].Valor
    dados = regras.get(iniciativa, ("", "", ""))

    FormularioRegistro["METRICA"].Valor = dados[0]
    FormularioRegistro["UNIDADE"].Valor = dados[1]
    FormularioRegistro["FATOR"].Valor = dados[2]

    FormularioRegistro["METRICA"].Habilitado = False
    FormularioRegistro["UNIDADE"].Habilitado = False
    FormularioRegistro["FATOR"].Habilitado = False
```
    - coluna METRICA obrigatório
    - coluna UNIDADE obrigatório
    - coluna FATOR obrigatório
    - coluna BENEFICIARIOS obrigatório
    - coluna QUANTIDADE obrigatório
    - coluna INICIATIVA obrigatório
  - LABEL102 "LABEL102" [Label String(1500) → CPE_CONTRATOS.LABEL102] obrigatório
  - NUMERO11 "Total de pessoas em cargos de Liderança" [TextBox String → CPE_TIP_SOL01.NUMERO11] obrigatório
**NUMERO11.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO11"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO11"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - NUMERO1 "Mulheres em cargos de liderança" [TextBox String → CPE_TIP_SOL01.NUMERO1] obrigatório — Coluna=2
**NUMERO1.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO1"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO1"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - NUMERO2 "Percentual de Liderança Feminina" [TextBox String → CPE_TIP_SOL01.NUMERO2] obrigatório
**NUMERO2.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - NUMERO3 " Pessoas pretas, pardas e indígenas em liderança" [TextBox String → CPE_TIP_SOL01.NUMERO3] obrigatório — Coluna=2
**NUMERO3.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO3"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO3"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - NUMERO4 "Pessoas com deficiência em liderança" [TextBox String → CPE_TIP_SOL01.NUMERO4] obrigatório
**NUMERO4.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO4"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO4"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - NUMERO5 "Pessoas presentes em mais de um grupo" [TextBox String → CPE_TIP_SOL01.NUMERO5] obrigatório — Coluna=2
**NUMERO5.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO5"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO5"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - NUMERO6 "Quantidade consolidada da Liderança Diversidade" [TextBox String → CPE_TIP_SOL01.NUMERO6] obrigatório
**NUMERO6.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO6"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO6"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - NUMERO7 "Percentual de Liderança Diversidade" [TextBox String → CPE_TIP_SOL01.NUMERO7] obrigatório — Coluna=2
**NUMERO7.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - NUMERO8 "Resultado antes da trava" [TextBox String → CPE_TIP_SOL01.NUMERO8] obrigatório
**NUMERO8.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - ITEM_CHECKLIST_151 " Aplicação da trava" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_151] obrigatório — Coluna=2
**ITEM_CHECKLIST_151.ScriptModificado**
```python
Formulario["DESCRICAO_UM"].Visivel = False

if Formulario["ITEM_CHECKLIST_151"].Valor == "Sim":
    Formulario["DESCRICAO_UM"].Visivel = True
```
  - DESCRICAO_UM "Justificativa da aplicação da trava" [Memo String(2000) → CPE_CSC.DESCRICAO_UM] obrigatório
  - NUMERO13 "Resultado final do indicador" [TextBox String → CPE_TIP_SOL01.NUMERO13] obrigatório
**NUMERO13.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("%", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("N2", cultura) + "%"

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um percentual como 20 ou 20,50."
            )
```
  - LABEL47 "LABEL47" [Label String(2000) → CPE_PDCI2019.LABEL47] obrigatório
  - NUMERO_FLOAT2 "Pontuação alcançada" [TextBox Decimal → CPE_CSC.NUMERO_FLOAT2] obrigatório
**NUMERO_FLOAT2.ScriptModificado**
```python
from System import Convert

try:
    valor = Convert.ToDecimal(
        str(Formulario["NUMERO_FLOAT2"].Valor).replace(".", ",")
    )

    if valor <= 0:
        Formulario.ExibeMensagem(
            "O valor deve ser maior que zero."
        )
        Formulario["NUMERO_FLOAT2"].Valor = None

except:
    Formulario.ExibeMensagem(
        "Informe um valor numérico válido."
    )
    Formulario["NUMERO_FLOAT2"].Valor = None
```
  - OBS43 "Versão da metodologia" [Memo String(900) → CPE_CSC.OBS43] obrigatório
  - DATA_ATIVIDADE5 "Data de divulgação da metodologia" [DatePicker DateTime → CPE_PESSOAS.DATA_ATIVIDADE5] obrigatório
  - LABEL110 "LABEL110" [Label String(2000) → CPE_CONTRATOS.LABEL110] obrigatório
  - NUMERO10 "Quantidade de avaliações considerados" [TextBox String → CPE_TIP_SOL01.NUMERO10] obrigatório
**NUMERO10.ScriptModificado**
```python
from System import Convert, Decimal, DBNull

valor = Formulario["NUMERO10"].Valor

if valor is not None and valor != DBNull.Value:
    if Convert.ToString(valor).strip() != "":
        valido = False

        try:
            numero = Convert.ToDecimal(valor)
            valido = numero == Decimal.Truncate(numero)
        except:
            valido = False

        if not valido:
            Formulario["NUMERO10"].Valor = None
            Formulario.ExibeMensagem(
                "Informe somente números inteiros, sem parte decimal."
            )
```
  - NUMERO_FLOAT3 "Média final das avaliações" [TextBox Decimal → CPE_CSC.NUMERO_FLOAT3] obrigatório — Coluna=2
**NUMERO_FLOAT3.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo

valor = Formulario["NUMERO_FLOAT2"].Valor

if valor is not None and valor != DBNull.Value:
    if str(valor).strip() != "":
        try:
            numero = Convert.ToDecimal(
                str(valor),
                CultureInfo.GetCultureInfo("pt-BR")
            )

            Formulario["NUMERO_FLOAT2"].Valor = numero

        except:
            Formulario["NUMERO_FLOAT2"].Valor = None
            Formulario.ExibeMensagem(
                "Informe um número válido, como 10,50."
            )
```
  - DATA_ATIVIDADE4 "Data da avaliação" [DatePicker DateTime → CPE_PESSOAS.DATA_ATIVIDADE4] obrigatório
  - LABEL75 "LABEL75" [Label String(2000) → CPE_CONTRATOS.LABEL75] obrigatório
  - LABEL51 "<br><br>Positivo<br><br>" [Label String(1000) → CPE_PDCI2019.LABEL51] obrigatório
  - MOEDA14 "Receita total" [TextBox String → CPE_TIP_SOL01.MOEDA14] obrigatório
**MOEDA14.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA15 "Gasto total" [TextBox String → CPE_TIP_SOL01.MOEDA15] obrigatório — Coluna=2
**MOEDA15.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - MOEDA16 "Lucro Líquido apurado" [TextBox String → CPE_TIP_SOL01.MOEDA16] obrigatório
**MOEDA16.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - LABEL11 "Unidade de medida" [Label String(2000) → CPE_PDCI2019.LABEL11] obrigatório
  - JUSTIFICATIVA4 "Fonte dos dados" [Memo String → CPE_CONTRATOS.JUSTIFICATIVA4] obrigatório
  - JUSTIFICATIVA2 "Descrição resumida da origem e do método utilizado." [Memo String → CPE_CONTRATOS.JUSTIFICATIVA2] obrigatório
  - JUSTIFICATIVA3 "Informações complementares" [Memo String → CPE_CONTRATOS.JUSTIFICATIVA3]
  - ITEM_CHECKLIST_04 "Houve efeito extraordinário?" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_04] obrigatório
**ITEM_CHECKLIST_04.ScriptModificado**
```python
Formulario ["DESCRICAO3"].Visivel = False
Formulario ["DESCRICAO2"].Visivel = False
Formulario["D_APROVACAO"].Visivel = False
Formulario["NUMERO14"].Visivel = False

if Formulario["ITEM_CHECKLIST_04"].Valor == "Sim":
    Formulario ["DESCRICAO3"].Visivel = True
    Formulario ["DESCRICAO2"].Visivel = True
    Formulario["D_APROVACAO"].Visivel = True
    Formulario["NUMERO14"].Visivel = True
```
  - DESCRICAO3 "Descrição do efeito extraordinário" [Memo String(500) → CP_ORDEM_SERVICO.DESCRICAO3] obrigatório
  - DESCRICAO2 "Valor antes do ajuste" [Memo String(2000) → CP_ORDEM_SERVICO.DESCRICAO2] obrigatório
**DESCRICAO2.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - NUMERO14 "Valor depois do ajuste" [TextBox String → CPE_TIP_SOL01.NUMERO14] obrigatório — Coluna=2
**NUMERO14.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - FAVORECIDO_COBRA "Colaborador BBTS" [DropDownList String → CP_ORDEM_SERVICO.FAVORECIDO_COBRA] obrigatório
**FAVORECIDO_COBRA.ScriptModificado**
```python
Formulario["FAVORECIDO_COBRA"].Habilitado = True
Formulario["FAVORECIDO_COBRA"].Visivel = True

if OrdemServico.Servico is not None:
    OrdemServico.Assunto = OrdemServico.Servico.DescricaoCliente

# Preenche o cliente somente se ainda nao houver favorecido.
valorAtual = Formulario["FAVORECIDO_COBRA"].Valor

if valorAtual is None or Convert.ToString(valorAtual).strip() == "":
    idCliente = Convert.ToInt32(OrdemServico.ClienteId)

    favorecidoInicial = DB.ExecuteScalar(
        "SELECT TO_CHAR(p.id_pessoa) "
        "FROM pessoa p "
        "INNER JOIN cp_pessoa cp ON cp.id_pessoa = p.id_pessoa "
        "WHERE TIPO_COLABORADOR = 'Empregado' "
        "AND p.ativo = 'Sim' "
        "AND p.id_pessoa = " + str(idCliente)
    )

    if favorecidoInicial is not None:
        valorInicial = Convert.ToString(favorecidoInicial).strip()

        if valorInicial != "":
            Formulario["FAVORECIDO_COBRA"].Valor = valorInicial

# Atualiza matricula e cargo.
for campo in ["TE_MATRICULA", "TE_CARGO"]:
    Formulario[campo].Valor = ""
    Formulario[campo].Visivel = False
    Formulario[campo].Habilitado = False

valorFavorecido = Formulario["FAVORECIDO_COBRA"].Valor

if valorFavorecido is not None and Convert.ToString(valorFavorecido).strip() != "":
    idFavorecido = Convert.ToInt32(valorFavorecido)

    lista = Utils.ExecuteDataTable(
        "SELECT "
        "CASE "
        "WHEN p.cargo IS NOT NULL THEN p.cargo "
        "ELSE CAST(SUBSTR(C.CARGO, INSTR(C.CARGO,'|') + 1, "
        "LENGTH(C.CARGO)) AS NVARCHAR2(50)) "
        "END CARGO, "
        "CP.MATRICULA "
        "FROM PESSOA P "
        "INNER JOIN CP_PESSOA CP ON P.ID_PESSOA = CP.ID_PESSOA "
        "LEFT JOIN CAD_FUNCIONARIO_V C "
        "ON C.NOME = P.NOME AND C.DATA_DE_DEMISSAO IS NULL "
        "WHERE P.ID_PESSOA = " + str(idFavorecido)
    )

    if lista is not None and lista.Rows.Count > 0:
        for linha in lista.Rows:
            cargo = linha["CARGO"]
            matricula = linha["MATRICULA"]

            Formulario["TE_CARGO"].Valor = (
                "" if cargo is None else Convert.ToString(cargo)
            )
            Formulario["TE_MATRICULA"].Valor = (
                "" if matricula is None else Convert.ToString(matricula)
            )

        Formulario["TE_MATRICULA"].Visivel = True
        Formulario["TE_CARGO"].Visivel = True
```
  - TE_MATRICULA "Matrícula" [TextBox String → CPE_CSC.TE_MATRICULA] obrigatório — Coluna=2
  - TE_CARGO "Cargo" [TextBox String → CPE_CSC.TE_CARGO] obrigatório
  - LABEL113 "LABEL113" [Label String(1000) → CPE_CONTRATOS02.LABEL113] obrigatório
  - ANO "Exercício da RVA (Ex.. 2026)" [TextBox Integer → CP_ORDEM_SERVICO.ANO] obrigatório
    - coluna NUMERO obrigatório
    - coluna NUMERONF obrigatório
  - ITEM_CHECKLIST_02 "Tipo de informação" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_02] obrigatório — Coluna=2
**ITEM_CHECKLIST_02.ScriptModificado**
```python
Formulario["ITEM_CHECKLIST_27"].Habilitado = False
Formulario["LABEL51"].Visivel = False
Formulario["MOEDA14"].Visivel = False
Formulario["MOEDA15"].Visivel = False
Formulario["NUMERO_FLOAT3"].Visivel = False
Formulario["MOEDA16"].Visivel = False
Formulario["LABEL75"].Visivel = False

if Formulario["ITEM_CHECKLIST_02"].Valor == "Pré-requisito":
    Formulario["ITEM_CHECKLIST_27"].Habilitado = True
    Formulario["ITEM_CHECKLIST_27"].Visivel = True
    Formulario["ITEM_CHECKLIST_27"].Itens = "Lucro líquido contábil positivo;Ativação da PLR dos empregados;FCO ajustado / EBITDA"

if Formulario["ITEM_CHECKLIST_02"].Valor == "Módulo Base":
    Formulario["ITEM_CHECKLIST_27"].Habilitado = True
    Formulario["ITEM_CHECKLIST_27"].Visivel = True
    Formulario["ITEM_CHECKLIST_27"].Itens = "Retorno sobre o Patrimônio Líquido - RSPL;Índice de Eficiência Operacional;Índice de Perdas Operacionais;Impacto Social Positivo;Índice de Diversidade e Inclusão;IG-SEST;Avaliação de Desempenho da Diretoria Executiva"
    

if Formulario["ITEM_CHECKLIST_02"].Valor == "Módulo Bônus":
    Formulario["ITEM_CHECKLIST_27"].Visivel = False
    Formulario["LABEL75"].Visivel = True
    Formulario["LABEL51"].Visivel = True
    Formulario["MOEDA14"].Visivel = True
    Formulario["MOEDA15"].Visivel = True
    Formulario["MOEDA16"].Visivel = True
    Formulario["ITEM_CHECKLIST_46"].Valor = "GECON"
```
  - ITEM_CHECKLIST_27 "Tipo do Indicador" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_27] obrigatório
**ITEM_CHECKLIST_27.ScriptModificado**
```python
Formulario["MOEDA4"].Visivel = False
Formulario["ITEM_CHECKLIST_153"].Visivel = False
Formulario["LABEL23"].Visivel = False
Formulario["ITEM_CHECKLIST_07"].Visivel = False
Formulario["LABEL24"].Visivel = False
Formulario["DATA_ATIVIDADE"].Visivel = False
Formulario["COMPROBATORIO"].Visivel = False
Formulario["MOEDA1"].Visivel = False
Formulario["LABEL18"].Visivel = False
Formulario["MOEDA2"].Visivel = False
Formulario["MOEDA3"].Visivel = False
Formulario["ITEM_CHECKLIST_119"].Visivel = False
Formulario["LABEL35"].Visivel = False
Formulario["MOEDA8"].Visivel = False
Formulario["MOEDA10"].Visivel = False
Formulario["LABEL36"].Visivel = False
Formulario["LABEL108"].Visivel = False
Formulario["LABEL39"].Visivel = False
Formulario["LABEL54"].Visivel = False
Formulario["MOEDA5"].Visivel = False
Formulario["MOEDA6"].Visivel = False
Formulario["MOEDA7"].Visivel = False
Formulario["LABEL8"].Visivel = False
Formulario["LABEL28"].Visivel = False
Formulario["MOEDA11"].Visivel = False
Formulario["MOEDA12"].Visivel = False
Formulario["MOEDA13"].Visivel = False
Formulario["RVA_IMPACTO_SOCIAL"].Visivel = False
Formulario["LABEL112"].Visivel = False
Formulario["LABEL102"].Visivel = False
Formulario["NUMERO1"].Visivel = False
Formulario["NUMERO2"].Visivel = False
Formulario["NUMERO3"].Visivel = False
Formulario["NUMERO4"].Visivel = False
Formulario["NUMERO5"].Visivel = False
Formulario["NUMERO6"].Visivel = False
Formulario["NUMERO7"].Visivel = False
Formulario["NUMERO8"].Visivel = False
Formulario["ITEM_CHECKLIST_151"].Visivel = False
Formulario["LABEL110"].Visivel = False
Formulario["NUMERO10"].Visivel = False
Formulario["LABEL23"].Visivel = False
Formulario["NUMERO_FLOAT3"].Visivel = False
Formulario["DATA_ATIVIDADE4"].Visivel = False
Formulario["OFICIAL"].Visivel = False
Formulario["COMPROBATORIO"].Visivel = False
Formulario["AVALIACAO"].Visivel = False
Formulario["NUMERO9"].Visivel = False
Formulario["NUMERO11"].Visivel = False
Formulario["MOEDA17"].Visivel = False
Formulario["DESCRICAO_UM"].Visivel = False
Formulario["LABEL47"].Visivel = False
Formulario["NUMERO_FLOAT2"].Visivel = False
Formulario["OBS43"].Visivel = False
Formulario["DATA_ATIVIDADE5"].Visivel = False
Formulario["OFICIAL"].Visivel = False

if Formulario["ITEM_CHECKLIST_27"].Valor == "Lucro líquido contábil positivo":
    Formulario["MOEDA4"].Visivel = True
    Formulario["ITEM_CHECKLIST_153"].Visivel = True
    Formulario["LABEL23"].Visivel = True
    
if Formulario["ITEM_CHECKLIST_27"].Valor == "Ativação da PLR dos empregados":
    Formulario["ITEM_CHECKLIST_07"].Visivel = True
    Formulario["LABEL24"].Visivel = True
    Formulario["DATA_ATIVIDADE"].Visivel = True
    Formulario["COMPROBATORIO"].Visivel = True
    Formulario["COMPROBATORIO"].Visivel = True
    Formulario["NUMERO9"].Visivel = True
    
if Formulario["ITEM_CHECKLIST_27"].Valor == "FCO ajustado / EBITDA":
    Formulario["MOEDA1"].Visivel = True
    Formulario["LABEL18"].Visivel = True
    Formulario["MOEDA2"].Visivel = True
    Formulario["MOEDA3"].Visivel = True
    Formulario["ITEM_CHECKLIST_119"].Visivel = True
    Formulario["LABEL35"].Visivel = True
    
if Formulario["ITEM_CHECKLIST_27"].Valor == "Retorno sobre o Patrimônio Líquido - RSPL":
    Formulario["MOEDA8"].Visivel = True
    Formulario["MOEDA10"].Visivel = True
    Formulario["LABEL36"].Visivel = True
    Formulario["LABEL108"].Visivel = True
    
if Formulario["ITEM_CHECKLIST_27"].Valor == "Índice de Eficiência Operacional":
    Formulario["LABEL39"].Visivel = True
    Formulario["LABEL54"].Visivel = True
    Formulario["MOEDA5"].Visivel = True
    Formulario["MOEDA6"].Visivel = True
    Formulario["MOEDA7"].Visivel = True
    Formulario["MOEDA17"].Visivel = True

if Formulario["ITEM_CHECKLIST_27"].Valor == "Índice de Perdas Operacionais":
    Formulario["LABEL8"].Visivel = True
    Formulario["LABEL28"].Visivel = True
    Formulario["MOEDA11"].Visivel = True
    Formulario["MOEDA12"].Visivel = True
    Formulario["MOEDA13"].Visivel = True
    
if Formulario["ITEM_CHECKLIST_27"].Valor == "Impacto Social Positivo":
    Formulario["RVA_IMPACTO_SOCIAL"].Visivel = True
    Formulario["LABEL112"].Visivel = True

if Formulario["ITEM_CHECKLIST_27"].Valor == "Índice de Diversidade e Inclusão":
    Formulario["NUMERO1"].Visivel = True
    Formulario["NUMERO2"].Visivel = True
    Formulario["NUMERO3"].Visivel = True
    Formulario["NUMERO4"].Visivel = True
    Formulario["NUMERO5"].Visivel = True
    Formulario["NUMERO6"].Visivel = True
    Formulario["NUMERO7"].Visivel = True
    Formulario["NUMERO8"].Visivel = True
    Formulario["ITEM_CHECKLIST_151"].Visivel = True
    Formulario["NUMERO13"].Visivel = True
    Formulario["LABEL102"].Visivel = True
    Formulario["NUMERO11"].Visivel = True

if Formulario["ITEM_CHECKLIST_27"].Valor == "Avaliação de Desempenho da Diretoria Executiva":
    Formulario["LABEL110"].Visivel = True
    Formulario["NUMERO10"].Visivel = True    
    Formulario["NUMERO_FLOAT3"].Visivel = True
    Formulario["DATA_ATIVIDADE4"].Visivel = True
    Formulario["AVALIACAO"].Visivel = True

if Formulario["ITEM_CHECKLIST_27"].Valor == "IG-SEST":
    Formulario["LABEL47"].Visivel = True
    Formulario["NUMERO_FLOAT2"].Visivel = True
    Formulario["OBS43"].Visivel = True
    Formulario["DATA_ATIVIDADE5"].Visivel = True
    Formulario["OFICIAL"].Visivel = True
    
indicador = Formulario["ITEM_CHECKLIST_27"].Valor

if indicador in ["Índice de Eficiência Operacional", "Retorno sobre o Patrimônio Líquido - RSPL", "FCO ajustado / EBITDA", "Lucro líquido contábil positivo"]:
    Formulario["ITEM_CHECKLIST_46"].Valor = "GECON"

elif indicador == "Índice de Perdas Operacionais":
    Formulario["ITEM_CHECKLIST_46"].Valor = "Geric"

elif indicador in ["Impacto Social Positivo", "IG-SEST", "Avaliação de Desempenho da Diretoria Executiva"]:
    Formulario["ITEM_CHECKLIST_46"].Valor = "GEEMP"

elif indicador == "Ativação da PLR dos empregados":
    Formulario["ITEM_CHECKLIST_46"].Valor = "GEPES"

else:
    Formulario["ITEM_CHECKLIST_46"].Valor = ""
    
#Formulario["ITEM_CHECKLIST_27"].Itens = "Lucro líquido contábil positivo;Ativação da PLR dos empregados;FCO ajustado / EBITDA;Retorno sobre o Patrimônio Líquido - RSPL;Índice de Eficiência Operacional;Índice de Perdas Operacionais;Impacto Social Positivo;Índice de Diversidade e Inclusão;IG-SEST;Avaliação de Desempenho da Diretoria Executiva;Lucro Líquido"
```
  - DATA_RI "Data-base da apuração" [DatePicker DateTime → CPE_CSC.DATA_RI] obrigatório — Coluna=2
  - ITEM_CHECKLIST_03 "Situação do resultado" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_03] obrigatório
  - ITEM_CHECKLIST_46 "Área Responsável" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_46] obrigatório — Coluna=2
  - LABEL23 "LABEL23" [Label String(500) → CPE_PDCI2019.LABEL23] obrigatório
  - MOEDA4 "Lucro líquido contábil apurado" [TextBox String → CPE_TIP_SOL01.MOEDA4] obrigatório
**MOEDA4.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
  - ITEM_CHECKLIST_153 "Situação do pré-requisito" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_153] obrigatório — Coluna=2
  - LABEL24 "LABEL24" [Label String(500) → CPE_PDCI2019.LABEL24] obrigatório
  - ITEM_CHECKLIST_07 "Situação da PLR" [DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_07] obrigatório
  - DATA_ATIVIDADE "Data da confirmação" [DatePicker DateTime → CP_ORDEM_SERVICO.DATA_ATIVIDADE] obrigatório — Coluna=2
  - LABEL18 "LABEL18" [Label String(1000) → CP_ORDEM_SERVICO.LABEL18] obrigatório
  - LABEL35 "<br><br><br>Referência regulamentar: Superior a 30%<br><br>" [Label String → CPE_PDCI2019.LABEL35] obrigatório
  - MOEDA1 "FCO ajustado" [TextBox String → CPE_TIP_SOL01.MOEDA1] obrigatório
**MOEDA1.ScriptModificado**
```python
from Venki.Services.Dictionary.Custom import Culture
from System import Convert, DBNull
from System.Globalization import CultureInfo
import re

cultura = CultureInfo("pt-BR")
valor = Controle.Valor

if valor is not None and valor != DBNull.Value:
    entrada = Convert.ToString(valor).strip()

    if entrada != "":
        texto = entrada.replace("R$", "").strip()

        if re.match(r"^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?$", texto):
            numero = Convert.ToDecimal(texto, cultura)
            formatado = numero.ToString("C2", cultura)

            if entrada != formatado:
                Controle.Valor = formatado
        else:
            Formulario.ExibeMensagem(
                "Informe um valor como 1000,50 ou 1.000,50."
            )
```
- Operação PR0004 Associar Itens Configuração: Nome=D_APROVACAO
  - anexo "Documento de aprovação do ajuste" classes: Arquivo 01 — RequeridoInicial=true; PermiteMultiplosItens=true
- Operação PR0004 Associar Itens Configuração: Nome=OFICIAL
  - anexo "Documento oficial" classes: Arquivo 04 — RequeridoInicial=true
- Operação PR0004 Associar Itens Configuração: Nome=COMPROBATORIO
  - anexo "Documento comprobatório" classes: Arquivo 02 — RequeridoInicial=true
- Operação PR0004 Associar Itens Configuração
  - anexo "Memória de cálculo / evidência" classes: Arquivo — RequeridoInicial=true; PermiteMultiplosItens=true
- Operação PR0004 Associar Itens Configuração: Nome=AVALIACAO
  - anexo "Documento da avaliação" classes: Arquivo 05 — RequeridoInicial=true

## Papéis usados
### papel 18: Cliente
Tipo=PessoaOrdemServico; NomeCampoOcorrencia=Nativo.OrdemServico.Cliente
**ScriptSelecaoAtores**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
from Venki.Supravizio.Processo.Custom import Ator
Atores.Adiciona(OrdemServico.Cliente, "Pessoa informada como Cliente na Ordem de Serviço")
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
### papel 278: Gerente Favorecido Cobra
Tipo=Script
**ScriptSelecaoAtores**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
from Venki.Supravizio.Processo.Custom import Ator
favorecidoBBTec = Pessoa.Carrega(Convert.ToInt32(OrdemServico.GetCustom("FAVORECIDO_COBRA")))
gestor = Pessoa.Carrega(Convert.ToInt32(DB.ExecuteScalar("select ID_PESSOA FROM CP_PESSOA WHERE MATRICULA = '"+favorecidoBBTec["GESTOR_POSICAO"].ToString()+"'")))
#gestor = favorecidoBBTec.ObtemChefia(False)

#if favorecidoBBTec == gestor:
#    gestor = gestor.Orgao.OrgaoPai.Gestor

Atores.Adiciona(gestor, "Gerente do Favorecido")
```

## Campos customizados usados (definição global)

### ITEM_CHECKLIST_46 — Item para checklist 46
DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_46
Itens: Sim;
Não;Não se aplica

### NUMERO2 — numero
TextBox String → CPE_TIP_SOL01.NUMERO2

### NUMERO3 — numero
TextBox String → CPE_TIP_SOL01.NUMERO3

### NUMERO4 — numero
TextBox String → CPE_TIP_SOL01.NUMERO4

### NUMERO5 — numero
TextBox String → CPE_TIP_SOL01.NUMERO5

### NUMERO7 — numero
TextBox String → CPE_TIP_SOL01.NUMERO7

### NUMERO8 — numero
TextBox String → CPE_TIP_SOL01.NUMERO8

### NUMERO6 — numero
TextBox String → CPE_TIP_SOL01.NUMERO6

### ITEM_CHECKLIST_151 — Item para checklist 151
DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_151
Itens: Sim;
Não;Não se aplica

### DESCRICAO_UM — Descrições gerais
Memo String(2000) → CPE_CSC.DESCRICAO_UM

### NUMERO13 — NUMERO13
TextBox String → CPE_TIP_SOL01.NUMERO13

### LABEL47 — LABEL47
Label String(2000) → CPE_PDCI2019.LABEL47

### NUMERO_FLOAT2 — NUMERO_FLOAT2
TextBox Decimal → CPE_CSC.NUMERO_FLOAT2

### OBS43 — Observação43
Memo String(900) → CPE_CSC.OBS43

### DATA_ATIVIDADE5 — Data da atividade
DatePicker DateTime → CPE_PESSOAS.DATA_ATIVIDADE5

### LABEL110 — LABEL110
Label String(2000) → CPE_CONTRATOS.LABEL110

### NUMERO10 — numero
TextBox String → CPE_TIP_SOL01.NUMERO10

### NUMERO_FLOAT3 — NUMERO_FLOAT3
TextBox Decimal → CPE_CSC.NUMERO_FLOAT3

### DATA_ATIVIDADE4 — Data da atividade
DatePicker DateTime → CPE_PESSOAS.DATA_ATIVIDADE4

### LABEL75 — LABEL75
Label String(2000) → CPE_CONTRATOS.LABEL75

### LABEL51 — LABEL51
Label String(1000) → CPE_PDCI2019.LABEL51

### MOEDA14 — moeda
TextBox String → CPE_TIP_SOL01.MOEDA14

### MOEDA15 — moeda
TextBox String → CPE_TIP_SOL01.MOEDA15

### MOEDA16 — moeda
TextBox String → CPE_TIP_SOL01.MOEDA16

### LABEL11 — LABEL11
Label String(2000) → CPE_PDCI2019.LABEL11

### JUSTIFICATIVA4 — Justificativa
Memo String → CPE_CONTRATOS.JUSTIFICATIVA4

### JUSTIFICATIVA2 — Justificativa
Memo String → CPE_CONTRATOS.JUSTIFICATIVA2

### JUSTIFICATIVA3 — Justificativa
Memo String → CPE_CONTRATOS.JUSTIFICATIVA3

### ITEM_CHECKLIST_04 — Item para checklist 04
DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_04
Itens: Sim;Não

### DESCRICAO3 — Razoabilidade do prazo
Memo String(500) → CP_ORDEM_SERVICO.DESCRICAO3
Descrição: Informar o motivo pelo qual o novo prazo é o ideal para que a recomendação seja implementada sem a necessidade de nova reprogramação, considerando o risco envolvido.

### DESCRICAO2 — Continuação da Análise Audit
Memo String(2000) → CP_ORDEM_SERVICO.DESCRICAO2

### NUMERO14 — NUMERO14
TextBox String → CPE_TIP_SOL01.NUMERO14

### LABEL1 — Texto Informativo
Label String(2000) → CP_ORDEM_SERVICO.LABEL1

### ITEM_CHECKLIST_27 — Item para checklist 27
DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_27
Itens: Sim;
Não;Não se aplica

### DATA_RI — DATA do RI
DatePicker DateTime → CPE_CSC.DATA_RI
Descrição: Data RI

### ITEM_CHECKLIST_03 — Item para checklist 03
DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_03
Itens: Ok;Com Defeito

### FAVORECIDO_COBRA — Colaborador BBTS
DropDownList String → CP_ORDEM_SERVICO.FAVORECIDO_COBRA
**LookupScript**
```python
Itens = DB.ExecuteDataTable("SELECT DISTINCT to_char(p.id_pessoa) as  id_pessoa, p.nome ||  ' (' || p.usuario_rede || ')' as nomemat FROM cp_pessoa cp inner join PESSOA P on cp.id_pessoa = p.id_pessoa WHERE 1=1 and (p.ativo = 'Sim' or p.ativo = 'Nao') order by nomemat")
```

### TE_MATRICULA — Matrícula
TextBox String → CPE_CSC.TE_MATRICULA

### TE_CARGO — Cargo
TextBox String → CPE_CSC.TE_CARGO

### LABEL113 — LABEL113
Label String(1000) → CPE_CONTRATOS02.LABEL113

### ANO — Ano
TextBox Integer → CP_ORDEM_SERVICO.ANO

### ITEM_CHECKLIST_02 — Item para checklist 02
DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_02
Itens: CAT-AND;CAT-BAR;CAT-BEL;CAT-BAU;CAT-BEM;CAT-BRA;CAT-CAM;CAT-CAR;CAT-CGR;CAT-CUI;CAT-CUR;CAT-FLO;CAT-FOR;CAT-GOI;CAT-JOI;CAT-JPA;CAT-LON;CAT-MAC;CAT-MAN;CAT-NAT;CAT-PAF;CAT-PAL;CAT-PAM;CAT-PLP;CAT-POV;CAT-PTA;CAT-REC;CAT-RIO;CAT-RIP;CAT-SAL;CAT-SLU;CAT-SPO;CAT-TER;CAT-UBE;CAT-VIT;CEEST;Gurep BAR;Gurep BEL;Gurep BRA;Gurep CENTRAL;Gurep REC;Gurep CUR;Nulog SP;Nulog REC;Outra

### LABEL23 — LABEL23
Label String(500) → CPE_PDCI2019.LABEL23

### MOEDA4 — Moeda
TextBox String → CPE_TIP_SOL01.MOEDA4

### ITEM_CHECKLIST_153 — Item para checklist 153
DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_153
Itens: 3CP TECNOLOGIA & SERVICOS EM INFORMATICA LTDA;AVANZZU COMERCIO, REPARACAO E MANUTENCAO LTDA;BKN BRASIL TECNOLOGIA LTDA;CLASSE A MAQUINAS;CONCEICAO INACIO SUPORTE TECNICO LTDA;CROMP SERVICE ELETRONICA LTDA;ELETROFORMA RJ;ELETROFORMA SP;GERTEC BRASIL LTDA;HS INFORMATICA COMÉRCIO E MANUTENÇÃO;IMA MANUTENCÃO E INSTALACÃO;J NOGUEIRA FILHO;LEGACY TECNOLOGIA DA INFORMACAO;LOGICTEL S.A;LOGICTEL S.A RJ;NCR BRASIL;NOVA ERA INDUSTRIA, COMERCIO E SERVICOS LTDA;PERTO S A PERIFERICOS;POTTER INDUSTRIA E COMERCIO;PRESERV MANUTENCAO ELETRONICA LTDA EPP;PROCOMP INDUSTRIA ELETRONICA LTDA;REDSIS BRASIL LTDA;S I S…

### LABEL24 — LABEL24
Label String(500) → CPE_PDCI2019.LABEL24

### ITEM_CHECKLIST_07 — Item para checklist 07
DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_07
Itens: CAT-AND;CAT-BAR;CAT-BEL;CAT-BAU;CAT-BEM;CAT-BRA;CAT-CAM;CAT-CAR;CAT-CGR;CAT-CUI;CAT-CUR;CAT-FLO;CAT-FOR;CAT-GOI;CAT-JOI;CAT-JPA;CAT-LON;CAT-MAC;CAT-MAN;CAT-NAT;CAT-PAF;CAT-PAL;CAT-PAM;CAT-PLP;CAT-POV;CAT-PTA;CAT-REC;CAT-RIO;CAT-RIP;CAT-SAL;CAT-SLU;CAT-SPO;CAT-TER;CAT-UBE;CAT-VIT;ESTOQUE CENTRAL;Gurep BAR;Gurep BEL;Gurep BRA;Gurep RIO;Gurep REC;Gurep CUR;Nulog SP;Nulog REC;Outra

### DATA_ATIVIDADE — Data da atividade
DatePicker DateTime → CP_ORDEM_SERVICO.DATA_ATIVIDADE

### LABEL18 — LABEL18
Label String(1000) → CP_ORDEM_SERVICO.LABEL18

### LABEL35 — LABEL35
Label String → CPE_PDCI2019.LABEL35

### MOEDA1 — moeda
TextBox String → CPE_TIP_SOL01.MOEDA1

### MOEDA2 — Moeda
TextBox String → CPE_TIP_SOL01.MOEDA2

### MOEDA3 — Moeda
TextBox String → CPE_TIP_SOL01.MOEDA3

### ITEM_CHECKLIST_119 — Item para checklist 119
DropDownList String → CPE_CONTRATOS.ITEM_CHECKLIST_119
Itens: Sim;
Não;Não se aplica

### LABEL108 — LABEL108
Label String(500) → CPE_CONTRATOS.LABEL108

### LABEL36 — LABEL36
Label String → CPE_PDCI2019.LABEL36

### MOEDA8 — Moeda
TextBox String → CPE_TIP_SOL01.MOEDA8

### NUMERO9 — numero
TextBox String → CPE_TIP_SOL01.NUMERO9

### MOEDA10 — moeda
TextBox String → CPE_TIP_SOL01.MOEDA10

### LABEL39 — LABEL39
Label String(2000) → CPE_PDCI2019.LABEL39

### LABEL54 — LABEL54
Label String(1000) → CPE_PDCI2019.LABEL54

### MOEDA5 — Moeda
TextBox String → CPE_TIP_SOL01.MOEDA5

### MOEDA6 — Moeda
TextBox String → CPE_TIP_SOL01.MOEDA6

### MOEDA7 — Moeda
TextBox String → CPE_TIP_SOL01.MOEDA7

### MOEDA17 — moeda17
TextBox String → CPE_TIP_SOL01.MOEDA17

### LABEL8 — LABEL8
Label String(2000) → CPE_PDCI2019.LABEL8

### LABEL28 — LABEL28
Label String(500) → CPE_PDCI2019.LABEL28

### MOEDA11 — moeda
TextBox String → CPE_TIP_SOL01.MOEDA11
Descrição: Moeda

### MOEDA12 — moeda
TextBox String → CPE_TIP_SOL01.MOEDA12

### MOEDA13 — moeda
TextBox String → CPE_TIP_SOL01.MOEDA13

### LABEL112 — LABEL112
Label String(500) → CPE_CONTRATOS.LABEL112

### RVA_IMPACTO_SOCIAL — Impacto Social Positivo
DataGrid RecordList → Z_00143_RVA_IMPACTO_SOCIAL.RVA_IMPACTO_SOCIAL
Colunas do registro:
- INICIATIVA "Iniciativa" [DropDownList String] itens: Programa de dignidade menstrual;Distribuição de alimentos;Distribuição de água potável;Material escolar;Projeto Vôlei BSB Tec;Campanha Abrace
- METRICA "Métrica" [TextBox String]
- UNIDADE "Unidade de Medida" [TextBox String]
- FATOR "Fator de conversão" [TextBox String]
- BENEFICIARIOS "Beneficiários apurados pela área" [TextBox Decimal]
- QUANTIDADE "Quantidade realizada" [TextBox Decimal]

### LABEL102 — LABEL102
Label String(1500) → CPE_CONTRATOS.LABEL102

### NUMERO11 — NUMERO11
TextBox String → CPE_TIP_SOL01.NUMERO11

### NUMERO1 — numero
TextBox String → CPE_TIP_SOL01.NUMERO1

### LABEL90 — LABEL90
Label String(1300) → CPE_HOMOLOGACAO.LABEL90

### LABEL91 — LABEL91
Label String(1300) → CPE_HOMOLOGACAO.LABEL91

### LABEL92 — LABEL92
Label String(1300) → CPE_HOMOLOGACAO.LABEL92

### LABEL93 — LABEL93
Label String(1300) → CPE_HOMOLOGACAO.LABEL93

### LABEL94 — LABEL94
Label String(1300) → CPE_HOMOLOGACAO.LABEL94

### LABEL80 — LABEL80
Label String → CPE_CONTRATOS.LABEL80

### LABEL81 — LABEL81
Label String → CPE_CONTRATOS.LABEL81

### LABEL82 — LABEL82
Label String → CPE_CONTRATOS.LABEL82

### LABEL83 — LABEL83
Label String → CPE_CONTRATOS.LABEL83

### LABEL84 — LABEL84
Label String → CPE_CONTRATOS.LABEL84

### LABEL85 — LABEL85
Label String(500) → CPE_CONTRATOS.LABEL85

### LABEL86 — LABEL86
Label String → CPE_CONTRATOS.LABEL86

### LABEL87 — LABEL87
Label String → CPE_CONTRATOS.LABEL87

### LABEL88 — LABEL88
Label String → CPE_CONTRATOS.LABEL88

### LABEL89 — LABEL89
Label String → CPE_CONTRATOS.LABEL89

### TE_NOME_EMPREGADO — Nome do empregado
DropDownList String → CPE_CSC.TE_NOME_EMPREGADO
**LookupScript**
```python
Itens = DB.ExecuteDataTable("SELECT DISTINCT to_char(p.id_pessoa) as  id_pessoa,  p.nome ||  ' (' || p.usuario_rede || ') - '||f.status_matricula as nomemat FROM CAD_FUNCIONARIO_V F inner join cp_pessoa cp on f.matricula = CP.matricula inner join PESSOA P on cp.id_pessoa = p.id_pessoa order by nomemat")
```

### JUSTIFICATIVA8 — Justificativa8
Memo String → CPE_CONTRATOS.JUSTIFICATIVA8
