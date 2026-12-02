# GRUPO: P12J

import sys


# Lê o ficheiro da ementa e devolve um dicionário com os artigos
def ler_ementa(nome_ficheiro):
    ementa = {}
    try:
        with open(nome_ficheiro, "r", encoding="utf-8") as f:
            cabecalho = f.readline()
            if cabecalho == "":
                print(f"Erro: O ficheiro '{nome_ficheiro}' está vazio.")
                return None

            num_linha = 1
            for linha in f:
                num_linha += 1
                linha = linha.strip()
                if linha == "":
                    continue

                partes = linha.split(";")
                if len(partes) != 5:
                    print(f"Aviso: A linha {num_linha} da ementa está mal formatada e foi ignorada.")
                    continue

                codigo = partes[0].strip().upper()
                nome = partes[1].strip()
                categoria = partes[2].strip().lower()

                try:
                    preco = float(partes[3].strip())
                    doses = int(partes[4].strip())
                    if preco < 0 or doses < 0:
                        print(f"Aviso: Valores negativos na linha {num_linha} (ignorada).")
                        continue
                except ValueError:
                    print(f"Aviso: Preço ou doses inválidos na linha {num_linha} (ignorada).")
                    continue

                ementa[codigo] = {
                    "nome": nome,
                    "categoria": categoria,
                    "preco": preco,
                    "doses": doses
                }
    except OSError:
        print(f"Erro: Não foi possível abrir o ficheiro '{nome_ficheiro}'.")
        return None

    return ementa


# Lê o ficheiro promocoes.txt e devolve um dicionário {categoria: percentagem}
def ler_promocoes(nome_ficheiro):
    promocoes = {}
    try:
        with open(nome_ficheiro, "r", encoding="utf-8") as f:
            f.readline()  # ignorar linha do cabeçalho
            num_linha = 1
            for linha in f:
                num_linha += 1
                linha = linha.strip()
                if linha == "":
                    continue

                partes = linha.split(";")
                if len(partes) != 2:
                    print(f"Aviso: Linha {num_linha} das promoções mal formatada (ignorada).")
                    continue

                categoria = partes[0].strip().lower()
                try:
                    desconto = float(partes[1].strip())
                    if 0 <= desconto <= 100:
                        promocoes[categoria] = desconto
                    else:
                        print(f"Aviso: Desconto fora do intervalo 0-100 na linha {num_linha}.")
                except ValueError:
                    print(f"Aviso: Valor de desconto inválido na linha {num_linha}.")
    except OSError:
        print(f"Aviso: Ficheiro '{nome_ficheiro}' não encontrado. O programa vai correr sem descontos.")

    return promocoes


# Guarda a ementa atualizada no ficheiro original ou noutro escolhido pelo utilizador
def guardar_ementa(ementa, ficheiro_original):
    while True:
        print(f"\nOnde pretende guardar as doses atualizadas?")
        destino = input(f"Carregue em Enter para gravar em '{ficheiro_original}' ou escreva outro nome: ").strip()

        if destino == "":
            destino = ficheiro_original

        try:
            with open(destino, "w", encoding="utf-8") as f:
                f.write("codigo;nome;categoria;preco;doses\n")
                for codigo, art in ementa.items():
                    f.write(f"{codigo};{art['nome']};{art['categoria']};{art['preco']:.2f};{art['doses']}\n")
            print(f"Doses guardadas com sucesso no ficheiro '{destino}'.")
            break
        except OSError:
            print(f"Erro ao gravar no ficheiro '{destino}'. Tente indicar outro nome.")


# Calcula o subtotal, a percentagem de desconto, o valor descontado e o total final
def calcular_preco_item(artigo, quantidade, promocoes):
    subtotal = round(artigo["preco"] * quantidade, 2)
    perc_desc = promocoes.get(artigo["categoria"], 0.0)
    valor_desc = round(subtotal * (perc_desc / 100.0), 2)
    total = round(subtotal - valor_desc, 2)
    return subtotal, perc_desc, valor_desc, total


# Função auxiliar para ordenar a lista de artigos pelo preço
def criterio_preco(par):
    return par[1]["preco"]


# Mostra no ecrã uma tabela com os artigos recebidos na lista
def mostrar_ementa(lista_artigos, promocoes, pedido):
    if len(lista_artigos) == 0:
        print("\nNão foram encontrados artigos com esses critérios.")
        return

    print("\n" + "-" * 85)
    print(f"{'CÓD':<5} {'ARTIGO':<32} {'CATEGORIA':<12} {'PREÇO':>8} {'PROMO':>8} {'DISPONÍVEIS':>14}")
    print("-" * 85)

    for codigo, art in lista_artigos:
        perc = promocoes.get(art["categoria"], 0.0)
        promo_txt = f"-{perc:.0f}%" if perc > 0 else "-"

        no_pedido = pedido.get(codigo, 0)
        disponiveis = art["doses"] - no_pedido

        if disponiveis <= 0:
            disp_txt = "Esgotado"
        elif no_pedido > 0:
            disp_txt = f"{disponiveis} ({no_pedido} no ped.)"
        else:
            disp_txt = str(disponiveis)

        print(
            f"{codigo:<5} {art['nome'][:31]:<32} {art['categoria']:<12} "
            f"{art['preco']:>7.2f}€ {promo_txt:>8} {disp_txt:>14}"
        )

    print("-" * 85)


# Opção 1: Consultar a ementa completa ou com filtros escolhidos pelo utilizador
def consultar_ementa(ementa, promocoes, pedido):
    print("\n--- CONSULTAR EMENTA ---")
    print("1 - Ver ementa completa")
    print("2 - Filtrar pesquisa")
    print("0 - Voltar ao menu")

    opcao = input("Opção: ").strip()

    if opcao == "0":
        return
    elif opcao == "1":
        mostrar_ementa(list(ementa.items()), promocoes, pedido)
    elif opcao == "2":
        categorias = []
        for art in ementa.values():
            if art["categoria"] not in categorias:
                categorias.append(art["categoria"])

        print("\nIndique os filtros pretendidos (carregue em Enter para ignorar qualquer campo):")
        cat_filtro = input(f"  Categoria ({', '.join(categorias)}): ").strip().lower()
        if cat_filtro != "" and cat_filtro not in categorias:
            print(f"  Nota: A categoria '{cat_filtro}' não existe na ementa.")

        preco_max = None
        preco_txt = input("  Preço máximo em euros: ").strip().replace(",", ".")
        if preco_txt != "":
            try:
                preco_max = float(preco_txt)
                if preco_max < 0:
                    print("  Aviso: Preço negativo ignorado.")
                    preco_max = None
            except ValueError:
                print("  Aviso: Valor inválido ignorado.")

        so_disponiveis = input("  Mostrar apenas artigos com doses disponíveis? (s/n): ").strip().lower()
        palavra = input("  Procurar palavra no nome: ").strip().lower()
        ordenar = input("  Ordenar do mais barato para o mais caro? (s/n): ").strip().lower()

        filtrados = []
        for codigo, art in ementa.items():
            disponiveis = art["doses"] - pedido.get(codigo, 0)

            if cat_filtro != "" and art["categoria"] != cat_filtro:
                continue
            if preco_max is not None and art["preco"] > preco_max:
                continue
            if so_disponiveis == "s" and disponiveis <= 0:
                continue
            if palavra != "" and palavra not in art["nome"].lower():
                continue

            filtrados.append((codigo, art))

        if ordenar == "s":
            filtrados.sort(key=criterio_preco)

        mostrar_ementa(filtrados, promocoes, pedido)
    else:
        print("Opção inválida.")


# Opção 2: Adicionar artigos ao pedido atual
def adicionar_ao_pedido(ementa, pedido):
    print("\n--- ADICIONAR AO PEDIDO ---")
    while True:
        codigo = input("\nIndique o código do artigo (ou Enter para voltar): ").strip().upper()
        if codigo == "":
            break

        if codigo not in ementa:
            print("Não existe nenhum artigo com esse código.")
            continue

        artigo = ementa[codigo]
        ja_pedido = pedido.get(codigo, 0)
        disponiveis = artigo["doses"] - ja_pedido

        if disponiveis <= 0:
            print(f"De momento '{artigo['nome']}' está esgotado (ou já tem todas as doses no pedido).")
            continue

        print(f"Artigo: {artigo['nome']} | Preço: {artigo['preco']:.2f}€ | Doses disponíveis: {disponiveis}")
        qtd_txt = input("Quantidade pretendida: ").strip()

        try:
            qtd = int(qtd_txt)
        except ValueError:
            print("Quantidade inválida. Introduza um número inteiro.")
            continue

        if qtd <= 0:
            print("A quantidade tem de ser superior a zero.")
            continue

        if qtd > disponiveis:
            print(f"Não há doses suficientes. Só pode adicionar mais {disponiveis} dose(s).")
            continue

        pedido[codigo] = ja_pedido + qtd
        print(f"Adicionado: {qtd}x {artigo['nome']} (total no pedido: {pedido[codigo]}).")


# Opção 3: Mostrar o conteúdo atual do pedido e o valor total com descontos
def ver_pedido(ementa, promocoes, pedido):
    if len(pedido) == 0:
        print("\nO seu pedido ainda está vazio.")
        return

    print("\n--- PEDIDO ATUAL ---")
    print("-" * 80)
    print(f"{'CÓD':<5} {'ARTIGO':<30} {'QTD':>4} {'PREÇO':>8} {'DESCONTO':>15} {'TOTAL':>12}")
    print("-" * 80)

    soma_bruta = 0.0
    soma_descontos = 0.0
    total_pagar = 0.0

    for codigo, qtd in pedido.items():
        art = ementa[codigo]
        subtotal, perc_desc, valor_desc, total_item = calcular_preco_item(art, qtd, promocoes)

        soma_bruta += subtotal
        soma_descontos += valor_desc
        total_pagar += total_item

        desc_txt = f"-{valor_desc:.2f}€ ({perc_desc:.0f}%)" if perc_desc > 0 else "-"
        print(
            f"{codigo:<5} {art['nome'][:29]:<30} {qtd:>4} {art['preco']:>7.2f}€ "
            f"{desc_txt:>15} {total_item:>11.2f}€"
        )

    print("-" * 80)
    print(f"{'Subtotal sem descontos:':<66} {soma_bruta:>12.2f}€")
    print(f"{'Descontos aplicados:':<66} {-soma_descontos:>12.2f}€")
    print(f"{'TOTAL A PAGAR:':<66} {total_pagar:>12.2f}€")
    print("-" * 80)


# Opção 4 (Extra): Alterar a quantidade de um artigo, removê-lo ou cancelar o pedido
def alterar_pedido(ementa, pedido):
    if len(pedido) == 0:
        print("\nO pedido está vazio.")
        return

    print("\n--- ALTERAR OU REMOVER ARTIGOS DO PEDIDO ---")
    for codigo, qtd in pedido.items():
        print(f"  {codigo} - {ementa[codigo]['nome']} (quantidade atual: {qtd})")

    print("\nEscreva o código do artigo a alterar, 'CANCELAR' para limpar todo o pedido, ou Enter para voltar.")
    escolha = input("Opção: ").strip().upper()

    if escolha == "":
        return

    if escolha == "CANCELAR":
        conf = input("Tem a certeza de que pretende limpar todo o pedido? (s/n): ").strip().lower()
        if conf == "s":
            pedido.clear()
            print("O pedido foi limpo.")
        return

    if escolha not in pedido:
        print("Esse artigo não consta no pedido atual.")
        return

    artigo = ementa[escolha]
    nova_qtd_txt = input(
        f"Nova quantidade para '{artigo['nome']}' (0 para remover, máximo {artigo['doses']}): "
    ).strip()

    try:
        nova_qtd = int(nova_qtd_txt)
    except ValueError:
        print("Valor inválido. Introduza um número inteiro.")
        return

    if nova_qtd < 0:
        print("A quantidade não pode ser negativa.")
    elif nova_qtd == 0:
        del pedido[escolha]
        print(f"'{artigo['nome']}' foi removido do pedido.")
    elif nova_qtd > artigo["doses"]:
        print(f"Não existem doses suficientes (stock máximo: {artigo['doses']}).")
    else:
        pedido[escolha] = nova_qtd
        print(f"Quantidade de '{artigo['nome']}' alterada para {nova_qtd}.")


# Opção 5: Pagar, emitir fatura organizada por categoria, atualizar stock e limpar pedido
def pagar_pedido(ementa, promocoes, pedido, registo_vendas):
    if len(pedido) == 0:
        print("\nNão há artigos no pedido para faturar.")
        return

    print("\n--- PAGAMENTO E EMISSÃO DE FATURA ---")
    cliente = input("Nome na fatura (Enter para 'Consumidor Final'): ").strip()
    if cliente == "":
        cliente = "Consumidor Final"

    nif = input("Número de contribuinte / NIF (opcional, Enter para avançar): ").strip()
    if nif != "" and (not nif.isdigit() or len(nif) != 9):
        print("Nota: NIF inválido (deve ter 9 dígitos). A fatura será emitida sem NIF.")
        nif = "---------"
    elif nif == "":
        nif = "---------"

    registo_vendas["faturas"] += 1
    num_fatura = registo_vendas["faturas"]

    # Ordem das categorias na fatura
    categorias_ordem = ["entrada", "prato", "sobremesa", "bebida"]
    for codigo in pedido:
        cat = ementa[codigo]["categoria"]
        if cat not in categorias_ordem:
            categorias_ordem.append(cat)

    linhas = []
    linhas.append("=" * 83)
    linhas.append(f"RESTAURANTE TAKE-AWAY - FATURA N.º {num_fatura}")
    linhas.append(f"Cliente: {cliente:<43} Contribuinte: {nif}")
    linhas.append("=" * 83)
    linhas.append(
        f"{'CÓD':<5} {'ARTIGO':<30} {'QTD':>4} {'PREÇO':>8} "
        f"{'SUBTOTAL':>10} {'DESCONTO':>10} {'TOTAL':>10}"
    )
    linhas.append("-" * 83)

    soma_sem_desc = 0.0
    soma_descontos = 0.0
    total_final = 0.0

    for cat in categorias_ordem:
        codigos_da_categoria = []
        for codigo in pedido:
            if ementa[codigo]["categoria"] == cat:
                codigos_da_categoria.append(codigo)

        if len(codigos_da_categoria) == 0:
            continue

        perc_cat = promocoes.get(cat, 0.0)
        if perc_cat > 0:
            linhas.append(f">> {cat.upper()} (Desconto promocional de {perc_cat:.0f}%)")
        else:
            linhas.append(f">> {cat.upper()}")

        for codigo in codigos_da_categoria:
            qtd = pedido[codigo]
            art = ementa[codigo]
            subtotal, perc_desc, valor_desc, total_item = calcular_preco_item(art, qtd, promocoes)

            soma_sem_desc += subtotal
            soma_descontos += valor_desc
            total_final += total_item

            desc_txt = f"-{valor_desc:.2f}€" if valor_desc > 0 else "0.00€"
            linhas.append(
                f"{codigo:<5} {art['nome'][:29]:<30} {qtd:>4} {art['preco']:>7.2f}€ "
                f"{subtotal:>9.2f}€ {desc_txt:>10} {total_item:>9.2f}€"
            )

        linhas.append("-" * 83)

    linhas.append(f"{'Total sem descontos:':<72} {soma_sem_desc:>9.2f}€")
    linhas.append(f"{'Descontos promocionais:':<72} {-soma_descontos:>9.2f}€")
    linhas.append(f"{'TOTAL A PAGAR:':<72} {total_final:>9.2f}€")
    linhas.append("=" * 83)
    linhas.append("Obrigado pela preferência e bom apetite!")

    fatura_texto = "\n".join(linhas)
    print("\n" + fatura_texto)

    # Descontar as doses vendidas na ementa e limpar o pedido atual
    for codigo, qtd in pedido.items():
        ementa[codigo]["doses"] -= qtd

    registo_vendas["total"] += round(total_final, 2)
    registo_vendas["descontos"] += round(soma_descontos, 2)
    pedido.clear()

    guardar_txt = input("\nPretende guardar esta fatura num ficheiro de texto? (s/n): ").strip().lower()
    if guardar_txt == "s":
        nome_fatura = f"fatura_{num_fatura}.txt"
        try:
            with open(nome_fatura, "w", encoding="utf-8") as f:
                f.write(fatura_texto + "\n")
            print(f"Fatura guardada em '{nome_fatura}'.")
        except OSError:
            print("Não foi possível gravar o ficheiro da fatura.")


# Opção 6 (Extra): Consultar o resumo de vendas realizadas durante a sessão
def mostrar_vendas_sessao(registo_vendas):
    print("\n--- RESUMO DE VENDAS DA SESSÃO ---")
    print(f"Pedidos finalizados:        {registo_vendas['faturas']}")
    print(f"Total em descontos dados:   {registo_vendas['descontos']:.2f}€")
    print(f"Total faturado:             {registo_vendas['total']:.2f}€")


def main():
    if len(sys.argv) > 1:
        ficheiro_ementa = sys.argv[1]
    else:
        ficheiro_ementa = "ementa.txt"

    if len(sys.argv) > 2:
        ficheiro_promocoes = sys.argv[2]
    else:
        ficheiro_promocoes = "promocoes.txt"

    ementa = ler_ementa(ficheiro_ementa)
    if ementa is None:
        return

    promocoes = ler_promocoes(ficheiro_promocoes)
    pedido = {}
    registo_vendas = {"faturas": 0, "total": 0.0, "descontos": 0.0}

    print("Bem-vindo ao serviço de Take-Away!")

    try:
        while True:
            print("\n=== MENU PRINCIPAL ===")
            print("1 - Consultar ementa")
            print("2 - Adicionar artigo ao pedido")
            print("3 - Consultar pedido atual")
            print("4 - Alterar ou remover artigos do pedido")
            print("5 - Pagar e emitir fatura")
            print("6 - Ver resumo de vendas da sessão")
            print("0 - Terminar e guardar doses disponíveis")

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                consultar_ementa(ementa, promocoes, pedido)
            elif opcao == "2":
                adicionar_ao_pedido(ementa, pedido)
            elif opcao == "3":
                ver_pedido(ementa, promocoes, pedido)
            elif opcao == "4":
                alterar_pedido(ementa, pedido)
            elif opcao == "5":
                pagar_pedido(ementa, promocoes, pedido, registo_vendas)
            elif opcao == "6":
                mostrar_vendas_sessao(registo_vendas)
            elif opcao == "0":
                if len(pedido) > 0:
                    sair = input(
                        "Ainda tem artigos no pedido por pagar. Pretende sair mesmo assim? (s/n): "
                    ).strip().lower()
                    if sair != "s":
                        continue
                guardar_ementa(ementa, ficheiro_ementa)
                print("Programa terminado. Até à próxima!")
                break
            else:
                print("Opção inválida. Escolha um número entre 0 e 6.")

    except (KeyboardInterrupt, EOFError):
        print("\n\nPrograma interrompido. A guardar as doses antes de sair...")
        guardar_ementa(ementa, ficheiro_ementa)


if __name__ == "__main__":
    main()