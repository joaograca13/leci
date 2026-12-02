# README - Informações sobre o trabalho

Este ficheiro tem a identificação do grupo e instruções e informações
necessárias para os utilizadores testarem e avaliarem o trabalho.

GRUPO: P12J

## Informações Gerais (NÃO ALTERAR)

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).


## Instalação

Não é necessário instalar nenhum módulo externo. O programa usa apenas Python 3
base e o módulo standard sys.


## Executar o programa

Para correr o programa usando o ficheiro ementa.txt e promocoes.txt que estão na
mesma pasta:

    python3 prog.py

Para correr o programa com outro ficheiro de ementa passado na linha de comando:

    python3 prog.py outra_ementa.txt

Também é possível passar opcionalmente um segundo argumento caso se pretenda
testar outro ficheiro de promoções:

    python3 prog.py outra_ementa.txt outras_promocoes.txt


## Funcionalidades base

Todas as funcionalidades base pedidas no enunciado foram implementadas na
totalidade:

- Ler a ementa (Completa): Lê os dados de ementa.txt ou do ficheiro indicado na
  linha de comando, ignorando o cabeçalho e verificando eventuais erros no
  ficheiro ou linhas mal preenchidas.

- Consultar a ementa (Completa): Permite ver a tabela completa de artigos ou
  configurar uma pesquisa filtrada (por categoria, preço máximo, apenas artigos
  com doses disponíveis, procura por palavra no nome e ordenação por preço).

- Adicionar artigo ao pedido (Completa): Permite adicionar artigos através do
  código (aceita maiúsculas ou minúsculas, como E01 ou e01), validando se o
  código existe, se a quantidade é um inteiro positivo e se o total acumulado no
  pedido não ultrapassa o número de doses disponíveis.

- Consultar o pedido (Completa): Mostra os artigos presentes no pedido, as
  quantidades pedidas, os descontos promocionais aplicáveis e o total a pagar.

- Aplicar descontos por categoria (Completa): Lê automaticamente o ficheiro
  promocoes.txt no arranque do programa e aplica os descontos respetivos sempre
  que são calculados preços totais (consulta do pedido e emissão da fatura).

- Pagar e emitir fatura (Completa): Apresenta a fatura formatada em tabela, com
  os artigos agrupados por categoria (entrada, prato, sobremesa e bebida),
  mostrando quantidades, preços unitários, subtotais, descontos e valor final.
  No fim, desconta as doses vendidas na ementa e limpa o pedido atual.

- Terminar e guardar as doses disponíveis (Completa): Ao escolher terminar (opção
  0), grava as doses atualizadas no ficheiro original (basta carregar em Enter)
  ou num novo ficheiro indicado pelo utilizador, mantendo exatamente o mesmo
  formato.


## Funcionalidades extra

1. Alterar ou remover artigos do pedido (Opção 4 do menu):
   Permite corrigir a quantidade de um artigo que já esteja no pedido (validando
   sempre o stock disponível), remover um artigo indicando a quantidade 0, ou
   cancelar/limpar o pedido inteiro escrevendo CANCELAR.

2. Filtros combináveis e ordenação na ementa (Opção 1 -> 2):
   O utilizador pode combinar vários filtros ao mesmo tempo ou carregar apenas em
   Enter nos filtros que não quiser usar. Aceita também vírgula ou ponto nas
   casas decimais do preço máximo e permite ordenar do artigo mais barato para o
   mais caro.

3. Nome, número de contribuinte (NIF) e gravação da fatura em ficheiro (Opção 5):
   Antes de emitir a fatura, permite indicar opcionalmente o nome do cliente e o
   NIF (validando se tem 9 dígitos). Depois de emitida no ecrã, pergunta se o
   utilizador pretende guardá-la num ficheiro de texto (ex.: fatura_1.txt).

4. Resumo de vendas da sessão (Opção 6) e aviso de pedido pendente:
   Permite consultar quantos pedidos já foram faturados desde que o programa foi
   iniciado, o valor total descontado em promoções e o total faturado. Além
   disso, se o utilizador tentar sair do programa na opção 0 com um pedido ainda
   por pagar, o programa pede confirmação antes de descartar o pedido.


## Casos de teste

1. Artigo sem doses disponíveis (S04 - Leite-Creme tem 0 doses):
   - Ir à opção 2 e tentar adicionar o código S04 -> o programa avisa que está
     esgotado e não adiciona.
   - Ir à opção 1 -> 2 e escolher mostrar apenas disponíveis ("s") -> confirmar
     que o artigo S04 não aparece na listagem.

2. Limite de doses acumuladas no mesmo pedido (P06 tem 5 doses):
   - Na opção 2, adicionar 3 doses de P06 (é aceite).
   - Voltar a escolher P06 e tentar adicionar mais 3 doses -> o programa impede
     e informa que só é possível adicionar mais 2 doses.

3. Cálculo automático das promoções (entrada com 20% e sobremesa com 10%):
   - Adicionar 1x E01 (2.80€, desconto de 0.56€, fica a 2.24€), 1x P01 (11.50€,
     sem desconto) e 1x S02 (3.20€, desconto de 0.32€, fica a 2.88€).
   - Consultar o pedido na opção 3 e verificar que o total sem descontos é
     17.50€, os descontos somam -0.88€ e o total a pagar é 16.62€.

4. Emissão de fatura e gravação das doses para a execução seguinte:
   - Pagar o pedido anterior na opção 5 -> verificar que os artigos aparecem
     separados por ENTRADA, PRATO e SOBREMESA, que o pedido fica vazio e que as
     doses de E01, P01 e S02 baixaram 1 unidade na ementa.
   - Escolher a opção 0, gravar num ficheiro novo (ex.: teste_ementa.txt) e
     voltar a correr "python3 prog.py teste_ementa.txt" para confirmar que as
     doses atualizadas se mantêm.

5. Entradas inválidas do utilizador:
   - Escrever texto onde são pedidos números (opções do menu, quantidades ou
     preços), quantidades negativas ou nulas, códigos inexistentes (ex.: X99) ou
     correr o programa com um nome de ficheiro que não existe.