# Fluxo: Pagamento de IUVP em Lote (IUVPEMLOTE) — versão 6
Caminho: Fluxos > Manutenção Preventiva de Veículos Versão 6 Pagamento de IUVP em Lote 1
XML: `XMLs para teste/Manutenção_Preventiva_de_Veículos_Versão_6_Pagamento_de_IUVP_em_Lote_1.xml` | Supravizio 19.1.1 | SubProcessoId 26807 | DesenhoProcessoId 2635 | ProcessoId 190
Órgão dono: None | Responsável: None
Classe do subprocesso: CriterioChargeBack=Nenhum; AcessoTotalAdmin=true; ReaberturaAutoAtendimento=true; VisibilidadeAutoAtendimento=Cliente; PublicarApontamentosAA=Nunca; PermiteVisualizacaoGestorSubNiveis=true
Serviços: Correção de Pagamento (CORRECAOPAGIUVP)

## Grafo do fluxo
- [411205] EventoInicial "Pagamento de IUVP em Lote" {Cliente} → [411207] 
- [411207] SubProcesso "" {Responsável atual} → [411208] Confirmar Pagamentos e Informações dos Subchamados
- [411208] Tarefa "Confirmar Pagamentos e Informações dos Subchamados" {Cliente} → [411206] 
- [411206] EventoFinal "" → (fim)

## Atividades

### [411205] EventoInicial "Pagamento de IUVP em Lote"
Responsável: Cliente (papel 18)
TipoSolicitacao: Pagamento de IUVP Avulsa
**ScriptValidacao**
```python
grid = OrdemServico.GetCustom('PAG_IUVP_LOTE')
matricula = ''

for i in grid.Rows:
    matricula = i['MATRICULA'].ToString()
    mes = i['MES_REFERENCIA'].ToString()
    ano = i['ANO_REFERENCIA'].ToString()
    id_func = Convert.ToInt32(i['ID_FUNCIONARIO'])
    
    query = DB.ExecuteDataTable("Select CP_PESSOA.MATRICULA, PESSOA.NOME From CP_PESSOA Inner Join PESSOA On CP_PESSOA.ID_PESSOA = PESSOA.ID_PESSOA Where CP_PESSOA.MATRICULA = '"+ matricula +"' AND PESSOA.ATIVO = 'Sim'")
    
    if query.Rows.Count == 0 or query.Rows.Count == None:
        Criticas.AdicionaPendencia("ATENCÃO!\nA MATRICULA {} NÃO É VALIDA. POR FAVOR, REVISE.".format(matricula.ToString()))
        
        
    if "Inativo" in i['FUNCIONARIO'].ToString():
        Criticas.AdicionaPendencia("Existem funcionários Inativos na planilha que você anexou. Por favor, revise no Peoplesoft a situação desse funcionário e se a matrícula do mesmo está correta.\nSe necessário, abra um chamado avulsa para esse funcionário.")
        
    numero = "0" if OrdemServico.Numero.ToString()!= "" else OrdemServico.Numero.ToString()
        
#    sql = " SELECT COUNT(DISTINCT O.NUMERO) AS CONTADOR, MIN(O.NUMERO) AS NUMERO, F.NOME " \
#        + " FROM OCORRENCIA O " \
#        + " INNER JOIN ORDEM_SERVICO OS ON (O.ID_OCORRENCIA = OS.ID_OCORRENCIA) " \
#        + " INNER JOIN SERVICO S ON (OS.ID_SERVICO = S.ID_SERVICO) " \
#        + " INNER JOIN CP_ORDEM_SERVICO CPOS ON (O.ID_OCORRENCIA = CPOS.ID_OCORRENCIA) " \
#        + " INNER JOIN PESSOA F ON (O.ID_CLIENTE = F.ID_PESSOA) " \
#        + " WHERE S.ID_SERVICO = '" + 1632 + "' " \
#        + " AND (O.SITUACAO = 'Aberto' OR O.SITUACAO = 'FinalizadaSucesso') " \
#        + " AND O.NUMERO <> '" + numero + "' " \
#        + " AND F.ID_PESSOA = '" + id_func.ToString() + "' " \
#        + " AND OS.MES_REF = '" + mes + "' " \
#        + " AND OS.ANO_REF = '" + ano + "' "
#
#    lista = Utils.ExecuteDataTable(sql)
#
#    numeroRegistro = 0
#    osNumero = 0
#
#    for linha in lista.Rows:
#        numeroRegistro = linha["CONTADOR"]
#        osNumero = linha["NUMERO"]
#        nome = linha["NOME"]
#
#    if (numeroRegistro >= 1):
#        Criticas.AdicionaPendencia("Já existe um chamado aberto para o(a) Funcionário(a) {0} no Mês e Ano especificado.\nNúmero da OS em questão: {1}").format(str(nome, osNumero))
```
- Operação PR0001 Preencher Campos: RotuloPreenchimento=GRID
  - CHECKBOX2 "Clique aqui para carregar os dados da Planillha" [CheckBox Boolean → CPE_PESSOAS.CHECKBOX2] obrigatório
**CHECKBOX2.ScriptModificado**
```python
if Controle.Valor == True:
    if OrdemServico.PossuiItem("ARQUIVO"):

        import clr
        import System
        clr.AddReference("System.Data")
        from System.Data import DataSet
        from System.Data.OleDb import OleDbConnection, OleDbDataAdapter
        from System import String, DBNull

        def readExcel(nomesCampos, nomeGrid):

            repositorio = Utils.ExecuteScalar("select FILES_PATH from SERVICES_PARAM")
            anexo = OrdemServico.ObtemItem("ARQUIVO")
            _Arquivo = repositorio + "\\" + anexo.Localizacao

            _StringConexao = String.Format(
                "Provider=Microsoft.ACE.OLEDB.12.0;Data Source={0};Extended Properties='Excel 12.0 Xml;HDR=YES;ReadOnly=False';",
                _Arquivo
            )

            conexao = OleDbConnection(_StringConexao)

            cmd_text = ("SELECT [FUNCIONARIO],[CIDADE], [CATEGORIA],[UF DA CIDADE],[MÊS REFERENCIA],[ANO REFERENCIA] FROM [BASE$] WHERE [FUNCIONARIO] IS NOT NULL AND [CIDADE] IS NOT NULL AND [CATEGORIA] IS NOT NULL AND [UF DA CIDADE] IS NOT NULL AND [MÊS REFERENCIA] IS NOT NULL AND [ANO REFERENCIA] IS NOT NULL")
            adapter = OleDbDataAdapter(cmd_text, conexao)

            ds = DataSet()
            conexao.Open()
            adapter.Fill(ds)
            
            total_linhas = 0
            adicionadas = 0
            sem_match = 0
            erros = 0

            tbl = ds.Tables[0]

            for linha in tbl.Rows:
                total_linhas += 1

                def get_val(row, col):
                    try:
                        if row.IsNull(col):
                            return None
                        return str(row[col]).strip()
                    except:
                        return None

            
                favorecido =    get_val(linha, "FUNCIONARIO")
                cidade =        get_val(linha, "CIDADE")
                categoria =     get_val(linha, "CATEGORIA")
                uf =            get_val(linha, "UF DA CIDADE")
                mes =           get_val(linha, "MÊS REFERENCIA")
                ano =           get_val(linha, "ANO REFERENCIA")

                nome_fav = (favorecido or "").split('(')[0].strip()
                nome_like = nome_fav.replace("'", "''") + "%"

                sql = ("Select Distinct To_Char(p.ID_PESSOA) As ID_PESSOA, p.NOME || ' (' || p.USUARIO_REDE || ') - ' || f.status_matricula As nomemat, ORGAO.DESCRICAO, cp.MATRICULA, p.ATIVO From CAD_FUNCIONARIO_V f Inner Join CP_PESSOA cp On f.matricula = cp.matricula Inner Join PESSOA p On cp.ID_PESSOA = p.id_pessoa Inner Join ORGAO On p.ID_ORGAO = ORGAO.ID_ORGAO Where Upper(p.NOME) LIKE UPPER('" + nome_like + "') And p.ATIVO = 'Sim' Order By nomemat")

                try:
                    dados = DB.ExecuteDataTable(sql)

                    if dados.Rows.Count > 0:
                        row = dados.Rows[0]
                        id = row['ID_PESSOA'].ToString()
                        matricula = row['MATRICULA'].ToString()

                        valores = [id, matricula, favorecido, cidade, uf, categoria, mes, ano]
                        OrdemServico.AdicionaLinhaRegistro(nomeGrid, nomesCampos, valores)
                        adicionadas += 1
                    else:
                        sem_match += 1

                except Exception as ex:
                    erros += 1
                    continue

            conexao.Close()

            qtd = 0
            try:
                qtd = OrdemServico.GetCustom(nomeGrid).Rows.Count
            except:
                pass

            resumo = (
                "Importação concluída!\n\n"
                "Linhas lidas: {0}\n"
                "Adicionadas: {1}\n"
                "Funcionário ou Base não encontrada: {2}\n"
                "Erros: {3}\n"
                "Total na GRID agora: {4}"
            ).format(total_linhas, adicionadas, sem_match, erros, qtd)

            Formulario.ExibeMensagem(resumo)
            Formulario["CHECKBOX2"].Habilitado = False

        readExcel(
            ["ID_FUNCIONARIO", "MATRICULA", "FUNCIONARIO", "CIDADE", "UF","CATEGORIA", "MES_REFERENCIA", "ANO_REFERENCIA"],
            "PAG_IUVP_LOTE"
        )
    else:
        Formulario.ExibeMensagem("Não tem Arquivo anexado para importação.")
        Controle.Valor = False
```
  - LABEL_500 "<b style="color: red;"><a href="https://bbtecno-my.sharepoint.com/:x:/g/personal/ext-douglas_moura_bbts_com_br/IQA_caZ-CucpQJrAefFykTfAASQjH0uvlC8PhcdYVVYcVUw?download=1" style="text-decoration: none;"> Clique AQUI para baixar o modelo de planilha desse fluxo </a> </b>" [Label String(1000) → CPE_BOOTCAMP.LABEL_500] obrigatório
  - PAG_IUVP_LOTE "Pag. IUVP Lote" [DataGrid RecordList → Z_00143_PAG_IUVP_LOTE.PAG_IUVP_LOTE] obrigatório
    - coluna CIDADE obrigatório
    - coluna CATEGORIA obrigatório
    - coluna BASE obrigatório
    - coluna MES_REFERENCIA obrigatório
    - coluna ANO_REFERENCIA obrigatório
    - coluna ID_FUNCIONARIO obrigatório
**PAG_IUVP_LOTE.ID_FUNCIONARIO.ScriptModificado**
```python
mat = DB.ExecuteDataTable("Select CP_PESSOA.MATRICULA From PESSOA Inner Join CP_PESSOA On CP_PESSOA.ID_PESSOA = PESSOA.ID_PESSOA WHERE PESSOA.ID_PESSOA = '"+ FormularioRegistro['ID_FUNCIONARIO'].Valor.ToString() +"'")
```
    - coluna MATRICULA obrigatório
    - coluna FUNCIONARIO obrigatório
    - coluna TIPO_BASE obrigatório
    - coluna CLASSIFICACAO obrigatório
    - coluna UF obrigatório
- Operação PR0004 Associar Itens Configuração
  - anexo "Planilha da Base Destacada Preenchida" classes: Arquivo — RequeridoInicial=true
- ClientesAutorizados:
  - PapelProcessoId=67624; PapelAutorizado=Dires

### [411207] SubProcesso ""
Responsável: Responsável atual (papel 36)
Config: AssociacaoId=716
**ScriptInicio**
```python
from Venki.Supravizio.Recurso.Custom import Feriado
from Venki.Supravizio.Recurso.Custom import Pessoa
from Venki.Supravizio.Processo.Custom import Categoria
import peopleSoft
import TOA_Douglas
# Fim do cabeçalho de importações de scripts. Para adicionar uma nova referência de script utilize o comando 'Importar bibliotecas de scripts'.


# ========================= SCRIPT PRINCIPAL =========================
grid = OrdemServico.GetCustom('PAG_IUVP_LOTE')
for i in grid.Rows:
    funcionario = safe_row_str(i, 'FUNCIONARIO')
    base = safe_row_str(i, 'CIDADE')
    uf = safe_row_str(i, 'UF')
    mes = safe_row_int(i, 'MES_REFERENCIA', 0)
    ano = safe_row_int(i, 'ANO_REFERENCIA', 0)
    id = safe_row_int(i, 'ID_FUNCIONARIO', 0)
    categoria = safe_row_str(i, 'CATEGORIA')
    matricula = safe_row_str(i, 'MATRICULA')

    teste = "==== RELATÓRIO DE LOTAÇÃO ¿ LOG ====\n\n"
    teste += "Colaborador : {0}\n".format(funcionario)
    teste += "Matrícula : {0}\n".format(matricula)
    teste += "Base/Grid : {0}/{1}\n".format(base, uf)
    teste += "Mês/Ano : {0}/{1}\n".format(str(mes).zfill(2), ano)
    teste += "Categoria: {0}\n".format(categoria)

    if mes <= 0 or mes > 12 or ano <= 0:
        OrdemServico.AdicionaComentario((teste + "ERRO: Mês/Ano inválidos na GRID.")[:LOG_MAX], True)
        continue
    if id <= 0:
        OrdemServico.AdicionaComentario((teste + "ERRO: ID_FUNCIONARIO inválido/nulo na GRID.")[:LOG_MAX], True)
        continue
    if is_null_or_empty(matricula):
        OrdemServico.AdicionaComentario((teste + "ERRO: MATRÍCULA vazia/nula na GRID.")[:LOG_MAX], True)
        continue

    # -------- AUSÊNCIAS PEOPLESOFT --------
    ausencias = []
    erro_ps = ""
    dataInicio = ''
    dataFim = ''
    tipo = ''
    duracao = ''
    diasDuracao = ''
    try:
        ausencias = consulta_ausencias_peoplesoft(matricula, ano, mes)
    except Exception as ex_ps:
        erro_ps = to_str(ex_ps)
        ausencias = []

    if len(ausencias) > 0:
        ausencia_escolhida = None
        maior_dias = -1
        for a in ausencias:
            try:
                dias = to_int_safe(a['nrDiasDuracao'], 0)
            except:
                dias = 0
            if dias > maior_dias:
                maior_dias = dias
                ausencia_escolhida = a
        if ausencia_escolhida is not None:
            try: dataInicio = to_str(ausencia_escolhida.get('dtInicio', '')) if hasattr(ausencia_escolhida, 'get') else to_str(ausencia_escolhida['dtInicio'])
            except: dataInicio = ''
            try: dataFim = to_str(ausencia_escolhida.get('dtFim', '')) if hasattr(ausencia_escolhida, 'get') else to_str(ausencia_escolhida['dtFim'])
            except: dataFim = ''
            try: tipo = to_str(ausencia_escolhida.get('nmTipoAbs', '')) if hasattr(ausencia_escolhida, 'get') else to_str(ausencia_escolhida['nmTipoAbs'])
            except: tipo = ''
            try: duracao = to_str(ausencia_escolhida.get('nrDuracaoAbs', '')) if hasattr(ausencia_escolhida, 'get') else to_str(ausencia_escolhida['nrDuracaoAbs'])
            except: duracao = ''
            try: diasDuracao = to_str(ausencia_escolhida.get('nrDiasDuracao', '')) if hasattr(ausencia_escolhida, 'get') else to_str(ausencia_escolhida['nrDiasDuracao'])
            except: diasDuracao = ''

    teste += "------------------------------------------------------------------\n"
    teste += "AUSÊNCIAS ENCONTRADAS NO PEOPLESOFT\n"
    teste += " ¿ Registros retornados: {0}\n".format(len(ausencias))
    teste += " ¿ Maior ausência: {0} a {1} | {2} | {3} dia(s)\n".format(dataInicio, dataFim, tipo, diasDuracao)
    if not is_null_or_empty(erro_ps):
        teste += " ¿ Erro PeopleSoft: {0}\n".format(erro_ps)

    # -------- CÁLCULO DE DIAS ÚTEIS / AUSÊNCIAS / FERIADOS --------
    dias_uteis_set = set()
    dias_no_mes = DateTime.DaysInMonth(ano, mes)
    for dia in range(1, dias_no_mes + 1):
        d = DateTime(ano, mes, dia)
        if d.DayOfWeek != DayOfWeek.Saturday and d.DayOfWeek != DayOfWeek.Sunday:
            dias_uteis_set.add(d.Date)

    dias_ausentes_set = set()
    ausencias_lista_para_log = []
    for a in ausencias:
        try:
            di = ParseDateSafe(to_str(a["dtInicio"]))
            df = ParseDateSafe(to_str(a["dtFim"]))
            dias_periodo = periodo_para_dias_uteis_no_mes(di, df, ano, mes)
            dias_ausentes_set = dias_ausentes_set | dias_periodo
            ausencias_lista_para_log.append(
                "Início: {0} | Fim: {1} | Tipo: {2} | Dias úteis no mês: {3}".format(
                    to_str(a.get("dtInicio") if hasattr(a, "get") else a["dtInicio"]),
                    to_str(a.get("dtFim") if hasattr(a, "get") else a["dtFim"]),
                    to_str(a.get("nmTipoAbs") if hasattr(a, "get") else a["nmTipoAbs"]),
                    to_str(a.get("nrDiasDuracao") if hasattr(a, "get") else a["nrDiasDuracao"])
                )
            )
        except:
            pass

    feriados_set = set()
    feriados_municipais_log = []
    feriados_nacionais_log = []
    erro_fer = ""
    try:
        feriados_set, feriados_municipais_log, feriados_nacionais_log = consulta_feriados_tabela(base, uf, ano, mes)
    except Exception as ex_fer:
        erro_fer = to_str(ex_fer)

    qtd_ausentes_uteis = len(dias_ausentes_set)
    qtd_feriados = len(feriados_set)
    qtd_overlap = len(dias_ausentes_set & feriados_set)
    total_uteis = len(dias_uteis_set) - qtd_feriados
    if total_uteis < 0:
        total_uteis = 0

    dias_uteis_reais_set = dias_uteis_set - (dias_ausentes_set | feriados_set)

    # -------- VALIDAÇÃO TOA ROUTES --------
    limite_toa = DateTime.Today.Date.AddDays(-90)
    dias_confirmados_toa_set = set()
    dias_sem_demanda_set = set()
    dias_fora_janela_toa_set = set()
    dias_erro_toa_set = set()
    log_toa_validados = []
    log_toa_sem_demanda = []
    log_toa_fora_janela = []
    log_toa_erro = []
    erro_toa_json = ""

    for dt in set_to_sorted_dates(dias_uteis_reais_set):
        try:
            if dt < limite_toa:
                dias_fora_janela_toa_set.add(dt)
                log_toa_fora_janela.append(dt.ToString("dd/MM/yyyy"))
                if POLITICA_TOA_MAIS_90_DIAS == "MANTER":
                    dias_confirmados_toa_set.add(dt)
                continue

            rota = consulta_rota_toa(matricula, dt)
            if rota["teveDemanda"]:
                dias_confirmados_toa_set.add(dt)
                detalhe = ", ".join(rota["detalhes"]) if len(rota["detalhes"]) > 0 else "demanda elegível confirmada"
                log_toa_validados.append("{0} => {1} item(ns) elegível(is) | {2}".format(dt.ToString("dd/MM/yyyy"), rota["totalDemandasElegiveis"], detalhe))
            else:
                dias_sem_demanda_set.add(dt)
                log_toa_sem_demanda.append(dt.ToString("dd/MM/yyyy"))

            if TOA_DEBUG_SALVAR_JSON_CRU and not is_null_or_empty(rota.get("jsonRaw", "")):
                erro_toa_json = rota["jsonRaw"]
        except Exception as ex_toa:
            dias_erro_toa_set.add(dt)
            log_toa_erro.append("{0} => {1}".format(dt.ToString("dd/MM/yyyy"), to_str(ex_toa)))
            # por segurança, erro de TOA não aprova o dia automaticamente
            pass

    dias_uteis_trabalhados_reais_set = dias_confirmados_toa_set
    total_finais = len(dias_uteis_trabalhados_reais_set)

    # -------- LOG DETALHADO --------
    teste += "\nAUSÊNCIAS (NO MÊS DA SOLICITAÇÃO)\n\n"
    if len(ausencias_lista_para_log) > 0:
        teste += " ¿ Registros:\n - " + "\n - ".join(ausencias_lista_para_log) + "\n"
    else:
        teste += " ¿ Registros: Nenhuma ausência encontrada para o mês da solicitação\n"

    teste += "\nFERIADOS ({0}/{1})\n\n".format(str(mes).zfill(2), ano)
    if len(feriados_municipais_log) > 0:
        teste += " ¿ Municipais/Estaduais ({0}): {1}\n".format(len(feriados_municipais_log), "; ".join(feriados_municipais_log))
    else:
        teste += " ¿ Municipais/Estaduais: nenhum\n"
    if len(feriados_nacionais_log) > 0:
        teste += " ¿ Nacionais ({0}): {1}\n".format(len(feriados_nacionais_log), ", ".join(feriados_nacionais_log))
    else:
        teste += " ¿ Nacionais: nenhum\n"
    if not is_null_or_empty(erro_fer):
        teste += " ¿ Erro tabela feriados: {0}\n".format(erro_fer)

    teste += "\n==== ETAPA 1 - DIAS ÚTEIS REAIS APÓS PEOPLESOFT + FERIADOS ====\n\n"
    teste += "Dias úteis do mês: {0}\n".format(len(dias_uteis_set))
    teste += "(-) Feriados considerados: {0}\n".format(qtd_feriados)
    teste += "(-) Ausências úteis (PeopleSoft): {0}\n".format(qtd_ausentes_uteis)
    teste += "(+) Sobreposição ausência x feriado: {0}\n".format(qtd_overlap)
    teste += "(=) Dias úteis reais para validar no TOA: {0}\n".format(len(dias_uteis_reais_set))
    dias_reais_lista = set_to_sorted_str_list(dias_uteis_reais_set)
    teste += "Datas-base validadas no TOA: {0}\n".format("; ".join(dias_reais_lista) if len(dias_reais_lista) > 0 else "nenhuma")

    teste += "\n==== ETAPA 2 - VALIDAÇÃO DE DEMANDA NO TOA (routes/{data}) ====\n\n"
    teste += " ¿ Dias confirmados com demanda: {0}\n".format(len(dias_confirmados_toa_set))
    teste += " ¿ Dias sem demanda: {0}\n".format(len(dias_sem_demanda_set))
    teste += " ¿ Dias fora da janela TOA (>90 dias): {0}\n".format(len(dias_fora_janela_toa_set))
    teste += " ¿ Dias com erro na consulta TOA: {0}\n".format(len(dias_erro_toa_set))

    linhas_toa = []
    datas_sem_demanda = set_to_sorted_str_list(dias_sem_demanda_set)
    
    if len(datas_sem_demanda) > 0:
        linhas_toa.append("Datas sem demanda: " + "; ".join(datas_sem_demanda))
    else:
        linhas_toa.append("Datas sem demanda: nenhuma")
        
        
    if len(log_toa_sem_demanda) > 0:
        linhas_toa.append("Dias sem demanda:")
        for ln in log_toa_sem_demanda:
            linhas_toa.append(" - " + ln)
            
            
    if len(log_toa_fora_janela) > 0:
        linhas_toa.append("Dias fora da janela TOA (>90 dias): " + "; ".join(log_toa_fora_janela))
        linhas_toa.append("Política aplicada: " + POLITICA_TOA_MAIS_90_DIAS)
        
        
    if len(log_toa_erro) > 0:
        linhas_toa.append("Dias com erro na consulta TOA:")
        for ln in log_toa_erro:
            linhas_toa.append(" - " + ln)

    bloco_toa = "\n".join(linhas_toa)

    resumo = (
        "\n==== RESUMO FINAL ({mm}/{aa}) ====\n\n"
        "Dias úteis do mês: {uteis}\n"
        "Dias úteis (descontando feriados): {uteis_fer}\n"
        "Dias de ausência (PeopleSoft / úteis): {aus}\n"
        "Feriados considerados: {fer}\n"
        "Interseção (ausência ¿ feriado): {ov}\n"
        "Dias úteis reais antes do TOA: {base_toa}\n"
        "Dias sem demanda no TOA: {sem_demanda}\n"
        "Dias pagos (demanda confirmada / política >90 dias): {final}\n"
    ).format(
        uteis=str(len(dias_uteis_set)),
        mm=str(mes).zfill(2),
        aa=ano,
        uteis_fer=total_uteis,
        aus=qtd_ausentes_uteis,
        fer=qtd_feriados,
        ov=qtd_overlap,
        base_toa=len(dias_uteis_reais_set),
        sem_demanda=len(dias_sem_demanda_set),
        final=total_finais
    )
    teste += resumo

    
    # -------- CÁLCULO DO VALOR --------
    
    dias_uteis_trabalhados = total_finais
    valor_diaria = 47.7 if categoria == "A" else 53.67

    if dias_uteis_trabalhados <= 0 or total_uteis <= 0:
        dias_tabela_decimal = 0.0
        dias_tabela = 0
        valor_lavagem = 0.0
        valor_proporcional = 0.0
    else:
        dias_tabela_decimal = (float(dias_uteis_trabalhados) / float(total_uteis)) * 30.0
        parte_inteira = int(dias_tabela_decimal)
        parte_decimal = dias_tabela_decimal - parte_inteira

        if parte_decimal >= 0.5:
            dias_tabela = parte_inteira + 1
        else:
            dias_tabela = parte_inteira

        if dias_tabela <= 15:
            valor_lavagem = 33.12
        else:
            valor_lavagem = 66.25

        valor_proporcional = (valor_diaria * dias_tabela) + valor_lavagem



    valor_final_log = Convert.ToDecimal(valor_proporcional)
    
    formula_valor = (
        "\n==== CÁLCULO DO VALOR ====\n\n"
        "Dias reais trabalhados: {0}\n"
        "Dias úteis do mês: {1}\n"
        "Dias da tabela = ({0} / {1}) x 30 = {2:.2f} -> arredondado para {3}\n"
        "Fórmula: ({4:.2f} x {3}) + {5:.2f}\n"
        "Resultado: R$ {6:.2f}\n"
    ).format(
        dias_uteis_trabalhados,
        total_uteis,
        dias_tabela_decimal,
        dias_tabela,
        valor_diaria,
        valor_lavagem,
        valor_proporcional
    )


    log_final = teste
    if bloco_toa.strip() != "":
        log_final += "\n" + bloco_toa + "\n"
    log_final += formula_valor

    # -------- SUBPROCESSO / CAMPOS --------
    try:
        sub = OrdemServico.IniciaSubProcesso(OrdemServico.Atividade)
        if sub is None:
            OrdemServico.AdicionaComentario((teste + "\nERRO: IniciaSubProcesso retornou nulo.")[:LOG_MAX], True)
            continue

        cliente = Pessoa.Carrega(id)
        if cliente is None:
            OrdemServico.AdicionaComentario((teste + "\nERRO: Pessoa.Carrega(id) retornou nulo.")[:LOG_MAX], True)
            continue

        sub.Cliente = cliente
        sub.Assunto = "Pagamento de IUVP Avulsa - Abertura em Lote"
        sub["FAVORECIDO_TODOS"] = id
        sub["MATRICULA"] = matricula if not is_null_or_empty(matricula) else ""
        sub["DIAS_DE_TRA"] = to_int_safe(total_finais, 0)
        sub["VALOR_TOTAL_REEMBOLSO"] = valor_final_log
        sub['QTD_DIAS_HOMOL'] = to_int_safe(dias_uteis_trabalhados, 0)
        sub['SIM_NAO_100'] = 'Sim'
        sub["LOG_API"] = log_final[:LOG_MAX]
        sub['MES_REFERENCIA'] = mes
        sub['ANO_REFERENCIA'] = ano
        sub.Salva()
        sub.AvancaAtividade()

        # Se não coube tudo no LOG_API, publica complemento em comentário
        if len(log_final) > LOG_MAX:
            excedente = log_final[LOG_MAX:]
            linhas = excedente.split("\n")
            partes = chunk_text_lines(linhas, 1800)
            idx = 1
            for parte in partes:
                OrdemServico.AdicionaComentario(("COMPLEMENTO LOG_API ({0}/{1})\n\n".format(idx, len(partes)) + parte), True)
                idx += 1
    except Exception as ex_sub:
        OrdemServico.AdicionaComentario((teste + "\nERRO NO SUBPROCESSO/CAMPOS: " + to_str(ex_sub))[:LOG_MAX], True)
        continue

AvancaProximaAtividade = True
```
- Associação: Ativo=true; FraseAssociacao=IUVP EM LOTE --> IUVP; FraseInversaAssociacao=IUVP --> IUVP EM LOTE; CardinalidadeFonte=ZeroOrOne; CardinalidadeAlvo=ZeroOrOne; Nome=IUVPEMLOTEPARAIUVP; SeparadorSequencial=. | fonte: Pagamento de IUVP em Lote → alvo: Pagamento de IUVP Avulsa Assistência Técnica

### [411208] Tarefa "Confirmar Pagamentos e Informações dos Subchamados"
Responsável: Cliente (papel 18)

### [411206] EventoFinal ""

## Papéis usados
### papel 18: Cliente
Tipo=PessoaOrdemServico; NomeCampoOcorrencia=Nativo.OrdemServico.Cliente
**ScriptSelecaoAtores**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
from Venki.Supravizio.Processo.Custom import Ator
Atores.Adiciona(OrdemServico.Cliente, "Pessoa informada como Cliente na Ordem de Serviço")
```
### papel 36: Responsável atual
Tipo=PessoaOrdemServico; NomeCampoOcorrencia=Nativo.OrdemServico.Responsável
**ScriptSelecaoAtores**
```python
from Venki.Supravizio.Recurso.Custom import Pessoa
from Venki.Supravizio.Processo.Custom import Ator
# adiciona o responsável pela OS na lista de atores do papel
Atores.Adiciona(OrdemServico.Responsavel, "Pessoa identificada como responsável na Ordem de Serviço")
```

## Campos customizados usados (definição global)

### CHECKBOX2 — Checkbox2
CheckBox Boolean → CPE_PESSOAS.CHECKBOX2

### LABEL_500 — LABEL_500
Label String(1000) → CPE_BOOTCAMP.LABEL_500

### PAG_IUVP_LOTE — Pag. IUVP Lote
DataGrid RecordList → Z_00143_PAG_IUVP_LOTE.PAG_IUVP_LOTE
Colunas do registro:
- FUNCIONARIO "Funcionário" [TextBox String]
- ID_FUNCIONARIO "ID Funcionário" [TextBox String]
- MATRICULA "MATRICULA" [TextBox String]
- CIDADE "CIDADE" [DropDownList String]
**CIDADE.LookupScript**
```python
#
```
- UF "UF" [TextBox String]
- CATEGORIA "CATEGORIA A/B" [TextBox String]
- MES_REFERENCIA "Mês Referência" [TextBox String]
- ANO_REFERENCIA "Ano Referência" [TextBox String]

## Biblioteca de scripts referenciada
TOA_Douglas, peopleSoft
(fonte em catalogo/biblioteca/<Nome>.py)
