NOME_MISSAO = "ConnectSat Aurora"
NOME_EQUIPE = "Equipe ConnectSat"

INTEGRANTES = [
    "Murillo Lima de Carvalho - RM570156",
    "Augusto de Souza Avila - RM570839",
]

# Cada linha representa um ciclo da missao.
# Ordem obrigatoria das colunas:
# [temperatura, comunicacao, bateria, oxigenio, estabilidade]
dados_missao = [
    [24, 94, 88, 97, 92],
    [28, 86, 74, 95, 87],
    [32, 68, 59, 92, 74],
    [36, 48, 43, 88, 58],
    [40, 29, 18, 78, 36],
    [35, 54, 31, 83, 50],
    [33, 63, 45, 86, 62],
    [31, 58, 58, 89, 71],
]

areas_monitoradas = [
    "Temperatura interna",
    "Comunicacao com a base",
    "Sistema de energia",
    "Suporte de oxigenio",
    "Estabilidade operacional",
]

PONTOS_RISCO = {
    "NORMAL": 0,
    "ATENCAO": 1,
    "CRITICO": 2,
}


def analisar_temperatura(temperatura):
    if temperatura < 18:
        return "ATENCAO", "Temperatura abaixo do ideal para os equipamentos."
    if temperatura <= 30:
        return "NORMAL", "Temperatura interna estavel."
    if temperatura <= 35:
        return "ATENCAO", "Temperatura elevada no modulo."
    return "CRITICO", "Risco de superaquecimento dos sistemas."


def analisar_comunicacao(comunicacao):
    if comunicacao < 30:
        return "CRITICO", "Comunicacao com a base em nivel critico."
    if comunicacao < 60:
        return "ATENCAO", "Comunicacao instavel com a central."
    return "NORMAL", "Comunicacao estavel com a base."


def analisar_bateria(bateria):
    if bateria < 20:
        return "CRITICO", "Bateria em nivel critico."
    if bateria < 50:
        return "ATENCAO", "Bateria abaixo do recomendado."
    return "NORMAL", "Sistema de energia estavel."


def analisar_oxigenio(oxigenio):
    if oxigenio < 80:
        return "CRITICO", "Oxigenio em nivel critico."
    if oxigenio < 90:
        return "ATENCAO", "Oxigenio abaixo do ideal."
    return "NORMAL", "Oxigenio em nivel adequado."


def analisar_estabilidade(estabilidade):
    if estabilidade < 40:
        return "CRITICO", "Estabilidade operacional critica."
    if estabilidade < 70:
        return "ATENCAO", "Estabilidade operacional reduzida."
    return "NORMAL", "Estabilidade operacional adequada."


def validar_dados():
    if len(dados_missao) < 6:
        raise ValueError("A matriz dados_missao deve ter pelo menos 6 ciclos.")

    for indice, ciclo in enumerate(dados_missao, start=1):
        if len(ciclo) != 5:
            raise ValueError(f"O ciclo {indice} deve possuir exatamente 5 valores.")


def classificar_ciclo(pontuacao):
    if pontuacao <= 2:
        return "MISSAO ESTAVEL"
    if pontuacao <= 5:
        return "MISSAO EM ATENCAO"
    return "MISSAO CRITICA"


def analisar_ciclo(ciclo):
    temperatura, comunicacao, bateria, oxigenio, estabilidade = ciclo

    analises = [
        analisar_temperatura(temperatura),
        analisar_comunicacao(comunicacao),
        analisar_bateria(bateria),
        analisar_oxigenio(oxigenio),
        analisar_estabilidade(estabilidade),
    ]

    pontuacoes = [PONTOS_RISCO[classificacao] for classificacao, _ in analises]
    pontuacao_total = sum(pontuacoes)

    return {
        "valores": ciclo,
        "analises": analises,
        "pontuacoes": pontuacoes,
        "pontuacao_total": pontuacao_total,
        "classificacao": classificar_ciclo(pontuacao_total),
    }


def gerar_recomendacao(resultado_ciclo):
    analises = resultado_ciclo["analises"]
    areas_criticas = []
    areas_atencao = []

    for area, (classificacao, _) in zip(areas_monitoradas, analises):
        if classificacao == "CRITICO":
            areas_criticas.append(area)
        elif classificacao == "ATENCAO":
            areas_atencao.append(area)

    if not areas_criticas and not areas_atencao:
        return "Manter operacao normal e continuar monitoramento."

    if len(areas_criticas) >= 3:
        return (
            "Ativar modo de seguranca e priorizar suporte a vida, energia "
            "e comunicacao com a base."
        )

    if "Temperatura interna" in areas_criticas:
        return "Acionar controle termico e reduzir atividades nao essenciais."

    if "Comunicacao com a base" in areas_criticas:
        return "Tentar restabelecer contato com a base imediatamente."

    if "Sistema de energia" in areas_criticas:
        return "Ativar modo de economia de energia."

    if "Suporte de oxigenio" in areas_criticas:
        return "Acionar protocolo de suporte a vida."

    if "Estabilidade operacional" in areas_criticas:
        return "Reduzir operacoes nao essenciais e estabilizar o modulo."

    return "Monitorar sistemas em atencao e preparar plano de contingencia."


def analisar_tendencia(resultados):
    risco_inicial = resultados[0]["pontuacao_total"]
    risco_final = resultados[-1]["pontuacao_total"]

    if risco_final > risco_inicial:
        return "A missao apresentou tendencia de piora."
    if risco_final < risco_inicial:
        return "A missao apresentou tendencia de melhora."
    return "A missao permaneceu estavel em relacao ao inicio."


def identificar_area_mais_afetada(resultados):
    pontuacao_por_area = [0, 0, 0, 0, 0]

    for resultado in resultados:
        for indice, pontuacao in enumerate(resultado["pontuacoes"]):
            pontuacao_por_area[indice] += pontuacao

    maior_pontuacao = max(pontuacao_por_area)
    indice_area = pontuacao_por_area.index(maior_pontuacao)

    return areas_monitoradas[indice_area], pontuacao_por_area


def calcular_medias():
    quantidade_ciclos = len(dados_missao)
    soma_por_coluna = [0, 0, 0, 0, 0]

    for ciclo in dados_missao:
        for indice, valor in enumerate(ciclo):
            soma_por_coluna[indice] += valor

    return [soma / quantidade_ciclos for soma in soma_por_coluna]


def classificar_missao(risco_medio):
    if risco_medio <= 2:
        return "MISSAO ESTAVEL"
    if risco_medio <= 5:
        return "MISSAO EM ATENCAO"
    return "MISSAO CRITICA"


def gerar_conclusao(classificacao_final, tendencia, area_mais_afetada):
    if classificacao_final == "MISSAO CRITICA":
        return (
            "A missao encerrou a analise em condicao critica. A equipe deve "
            f"priorizar a area {area_mais_afetada} e manter protocolos de "
            "emergencia ativos."
        )

    if classificacao_final == "MISSAO EM ATENCAO":
        return (
            "A missao apresentou instabilidade relevante durante a operacao. "
            f"Como a area mais afetada foi {area_mais_afetada}, a equipe deve "
            "manter o plano de contingencia ativo."
        )

    if "piora" in tendencia:
        return (
            "Apesar da classificacao final estavel, a tendencia indica aumento "
            "de risco. A equipe deve continuar o monitoramento preventivo."
        )

    return (
        "A missao terminou com sistemas controlados e risco operacional baixo. "
        "A equipe deve manter a rotina de monitoramento."
    )


def exibir_ciclo(numero_ciclo, resultado):
    valores = resultado["valores"]
    unidades = [" C", "%", "%", "%", "%"]
    nomes_curto = ["Temperatura", "Comunicacao", "Bateria", "Oxigenio", "Estabilidade"]

    print(f"\nCICLO {numero_ciclo}")
    print("-" * 60)

    for nome, valor, unidade, analise in zip(nomes_curto, valores, unidades, resultado["analises"]):
        classificacao, mensagem = analise
        print(f"{nome}: {valor}{unidade} | {classificacao} | {mensagem}")

    print(f"\nPontuacao de risco do ciclo: {resultado['pontuacao_total']}")
    print(f"Classificacao do ciclo: {resultado['classificacao']}")
    print(f"Recomendacao: {gerar_recomendacao(resultado)}")


def gerar_relatorio_final(resultados):
    medias = calcular_medias()
    area_mais_afetada, pontuacao_por_area = identificar_area_mais_afetada(resultados)
    tendencia = analisar_tendencia(resultados)

    ciclo_mais_critico = max(
        range(len(resultados)),
        key=lambda indice: resultados[indice]["pontuacao_total"],
    )
    maior_risco = resultados[ciclo_mais_critico]["pontuacao_total"]
    risco_medio = sum(resultado["pontuacao_total"] for resultado in resultados) / len(resultados)
    ciclos_criticos = sum(1 for resultado in resultados if resultado["classificacao"] == "MISSAO CRITICA")
    classificacao_final = classificar_missao(risco_medio)
    conclusao = gerar_conclusao(classificacao_final, tendencia, area_mais_afetada)

    print("\n" + "=" * 60)
    print("RELATORIO FINAL DA MISSAO")
    print("=" * 60)
    print(f"Missao: {NOME_MISSAO}")
    print(f"Equipe: {NOME_EQUIPE}")
    print(f"Quantidade de ciclos analisados: {len(dados_missao)}")

    print("\nIntegrantes:")
    for integrante in INTEGRANTES:
        print(f"- {integrante}")

    print("\nMedias dos indicadores:")
    print(f"Media de temperatura: {medias[0]:.2f} C")
    print(f"Media de comunicacao: {medias[1]:.2f}%")
    print(f"Media de bateria: {medias[2]:.2f}%")
    print(f"Media de oxigenio: {medias[3]:.2f}%")
    print(f"Media de estabilidade: {medias[4]:.2f}%")

    print("\nResumo de risco:")
    print(f"Ciclo mais critico: Ciclo {ciclo_mais_critico + 1}")
    print(f"Maior pontuacao de risco: {maior_risco}")
    print(f"Risco medio da missao: {risco_medio:.2f}")
    print(f"Quantidade de ciclos criticos: {ciclos_criticos}")

    print("\nTendencia da missao:")
    print(tendencia)

    print("\nPontuacao acumulada por area:")
    for area, pontuacao in zip(areas_monitoradas, pontuacao_por_area):
        print(f"{area}: {pontuacao} pontos")

    print("\nArea mais afetada:")
    print(area_mais_afetada)

    print("\nClassificacao final da missao:")
    print(classificacao_final)

    print("\nConclusao:")
    print(conclusao)


def main():
    validar_dados()

    print("=" * 60)
    print("MISSION CONTROL AI")
    print("=" * 60)
    print(f"Missao: {NOME_MISSAO}")
    print(f"Equipe: {NOME_EQUIPE}")
    print(f"Quantidade de ciclos analisados: {len(dados_missao)}")
    print("=" * 60)

    resultados = []

    for numero_ciclo, ciclo in enumerate(dados_missao, start=1):
        resultado = analisar_ciclo(ciclo)
        resultados.append(resultado)
        exibir_ciclo(numero_ciclo, resultado)

    gerar_relatorio_final(resultados)


if __name__ == "__main__":
    main()
