# Caso resolvido: aprovador errado por unidade e campo que não aparece (Impressão de Peça 3D, SIP3D v31)
Caminho: Guias > Casos resolvidos

**Resultado: sucesso.** O XML corrigido funcionou no teste do usuário [usuário, confirmado em 2026-12-05].
Fluxo: `fluxos/Base_de_Informações_Técnicas_Versão_31_Solicitação_de_Impressão_de_Peça_3D.md`.

> **É uma solução possível, não a única.** Um sintoma parecido pode ter outra causa. Usar este caso como ponto de partida e
> **sempre consultar também o restante do material** (fluxo em questão, `docs/`, `catalogo/`, outros guias) antes de concluir.

## Quando reaproveitar este caso
- "As solicitações da unidade / área X estão indo para a pessoa errada" (responsável ou aprovador).
- "O campo preenchido no formulário não aparece para quem recebe o chamado" ou "não está registrando".
- Algumas opções de um combo não preenchem responsável, UOR ou outro campo automático.

## Pedido original (palavras da cliente)
"Fluxo está apresentando falhas, não registra e não aparece a quantidade solicitada do formulário para quem recebe o chamado.
Outro erro: solicitações da unidade CAR estão indo para Carla quando deveriam ir para o Acyr."

## Passo a passo do raciocínio

### Preparar
1. Copiar o XML para `XMLs para teste/`, rodar `fluxo.py resumir`, `guias.py`, `mascarar.py`, `indexar.py`.
2. Ler o resumo: grafo, depois atividades, scripts e papéis. Separar o pedido em problemas independentes.

### Problema "vai para a pessoa errada"
1. Achar no resumo a opção citada ('CAR') nos scripts e papéis.
2. Seguir a cadeia inteira até o destinatário: combo da unidade (`ITEM_CHECKLIST_159`) → Script Modificado carrega a pessoa por ID
   e grava `TE_UOR` com a UOR dela → papel 1123 "Gestor Gurep Aprova" escolhe o aprovador pela UOR. **O erro pode estar em
   qualquer elo**; aqui era a lista do script do combo, não o papel.
3. Descobrir quem é cada ID: `catalogo/papeis_scripts.md` tinha outro papel com variáveis nomeadas por ID.
4. Confirmar no banco antes de afirmar:
```sql
SELECT P.ID_PESSOA, P.NOME, P.ATIVO, O.SIGLA FROM PESSOA P INNER JOIN ORGAO O ON O.ID_ORGAO = P.ID_ORGAO WHERE P.ID_PESSOA IN (25347, 11622)
```
   Conferir também se a UOR da pessoa certa está mapeada no papel (se não estiver, o papel muda junto).
5. Mover a opção de uma lista para a outra: `['CENTRAL', 'RIO', 'CAR']` e `['UBE', 'BEL', 'VIT']`.
6. Ler as listas vizinhas do mesmo script: faltava a vírgula em `'PAM' 'POV'` (o Python junta em `'PAMPOV'`, sem erro).

### Problema "o campo não aparece / não registra"
1. Achar o nome técnico pelo rótulo: "Quantidade de peças impressas em 3D" = `JUSTIFICATIVA` (campo reaproveitado).
2. Conferir tabela e coluna em `catalogo/campos_banco.tsv` (`CPE_CSC.JUSTIFICATIVA`).
3. Conferir se o campo está em **todas** as telas: Entrada de Dados da abertura e das tarefas, e campos da aprovação.
4. Procurar script que esconda, desabilite ou grave por cima, e a marca Obrigatório de cada tela (no XML: `<Obrigatorio>`).
5. Separar "não grava" de "não exibe" com os dados (trocar a sigla do fluxo e a tabela do campo):
```sql
SELECT O.NUMERO, O.SITUACAO, O.DATA_HORA_CRIACAO, O.ID_DESENHO_PROCESSO, C.JUSTIFICATIVA
FROM OCORRENCIA O
INNER JOIN CLASSE_SUB_PROCESSO CS ON CS.ID_CLASSE_SUB_PROCESSO = O.ID_CLASSE_SUB_PROC
LEFT JOIN CPE_CSC C ON C.ID_OCORRENCIA = O.ID_OCORRENCIA
WHERE CS.ID_DOMAIN = 1 AND CS.SIGLA = 'SIP3D'
ORDER BY O.DATA_HORA_CRIACAO DESC
FETCH FIRST 30 ROWS ONLY
```
   `ID_DESENHO_PROCESSO` igual ao `DesenhoProcessoId` do XML confirma que o XML é a versão em uso.
6. Resultado: gravava em várias OS e estava vazio em outras; o campo era opcional na abertura. Correção: obrigatório na abertura.
   A causa foi tratada como hipótese: não houve exemplo de OS preenchida em que o valor sumisse da tela.

### Entregar
1. Copiar o XML original para `XMLs corrigidos/` e alterar só os trechos necessários, nos bytes (sem reescrever o XML),
   preservando BOM e quebras de linha (`guias/xml-fluxo.md`).
2. Cada trecho aparece repetido: aqui o script, 9 vezes (3 atividades x 3 cópias); o `Obrigatorio` do campo na abertura, 3.
   Contar antes de substituir e parar se a contagem não bater.
3. Comparar elemento a elemento com o original (só `ScriptModificado` e `Obrigatorio` mudaram) e checar a sintaxe do script.
4. Passar o roteiro de teste: importar em nova versão; abrir pela unidade corrigida e conferir responsável e aprovador; testar as
   opções da vírgula; tentar abrir sem a quantidade; conferir o valor em cada tarefa.

## Cuidados e pendências conhecidas
- OS já abertas mantêm a UOR gravada; mudar o script não as corrige.
- Observado e não alterado: `Itens` de `ITEM_CHECKLIST_159` e `ITEM_CHECKLIST_133` só são definidos no Script Formulário
  carregado da abertura; nas tarefas seguintes o combo pode aparecer vazio (não testado).
