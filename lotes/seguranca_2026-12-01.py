"""Produção de segurança 01/12/2026: JQE-S053 (rotativo do cartão, teto da lei) e JQE-S054 (dividendo e preço da ação)."""
import sys, json
sys.path.insert(0, "/home/claude/juro-que-explico/lotes")
from _lib import *
ASS = assinatura()

# ====================================================== S053 — rotativo e o teto de 100%
c = Calc({"teto_total": "divida * (1 + limite)", "juros_max": "divida * limite",
          "sem6": "divida * (1 + taxa) ** 6", "sem8": "divida * (1 + taxa) ** 8",
          "mes_teto": "log(1 + limite) / log(1 + taxa)",
          "pm": "divida * ptaxa / (1 - (1 + ptaxa) ** (0 - nparc))", "total_parc": "pm * nparc", "juros_parc": "total_parc - divida",
          "juros_rot6": "min(divida * ((1 + taxa) ** 6 - 1), divida * limite)"},
         {"divida": 1000, "limite": 1.0, "taxa": 0.14, "ptaxa": 0.06, "nparc": 6}, livres=[5, 6, 8, 14.69, 14690, 2023, 2026, 28, 1])
sem = [[m, round(1000 * 1.14 ** m)] for m in range(0, 9)]
cap = [[m, round(min(1000 * 1.14 ** m, 2000))] for m in range(0, 9)]
cenas = [
    cena(c, "hook", "numero_grande", "No rotativo, [[divida|R]] de dívida podem virar [[teto_total|R]]. E a conta para aí.",
         {"valor": "[[teto_total|R]]", "linhas": ["[[divida|R]] no rotativo", "podem virar isto"]}),
    cena(c, "linhas", "linhas",
         "Exemplo hipotético. O rotativo é a dívida que sobra quando você paga só parte da fatura. Com juros de [[taxa|pf]] ao mês, [[divida|R]] viram [[sem6|R]] em seis meses, e [[sem8|R]] em oito.",
         {"titulo": "R$ 1.000 no rotativo", "x_rotulo": "meses", "x_ticks": [0, 2, 4, 6, 8], "ymax": 3000, "ymin": 0, "y_passo": 1000, "y_fmt": "brl",
          "series": [{"nome": "sem limite", "pontos": sem, "velocidade": 0.8, "inicio": 0.2, "rotulo_final": "[[sem8|R]]"},
                     {"nome": "com o teto da lei", "destaque": True, "pontos": cap, "velocidade": 0.8, "inicio": 0.4, "rotulo_final": "[[teto_total|R]]"}]}),
    cena(c, "teto", "formula",
         "Por isso a lei criou um teto: juros e encargos não passam do valor original da dívida. Quem deve [[divida|R]] paga, no máximo, [[juros_max|R]] de juros. A dívida chega a [[teto_total|R]], e para.",
         {"titulo": "Teto da lei", "linha1": "[[divida|R]] + [[juros_max|R]]", "resultado": "[[teto_total|R]]", "nota": "Fonte: Lei 14.690/2023 (Planalto)"}),
    cena(c, "barras", "barras",
         "Agora, parcelar a fatura. Com juros hipotéticos de [[ptaxa|pf]] ao mês, parcelar [[divida|R]] em seis vezes custa [[juros_parc|R]] de juros. O rotativo, em seis meses, já bateria no teto: [[juros_rot6|R]].",
         {"titulo": ["Juros em 6 meses,", "sobre R$ 1.000"], "itens": [{"rotulo": "rotativo", "valor": c.v("juros_rot6"), "texto": "[[juros_rot6|R]]", "destaque": True},
                                                                   {"rotulo": "parcelado", "valor": c.v("juros_parc"), "texto": "[[juros_parc|R]]"}],
          "nota": "rotativo 14% ao mês (no teto), parcelado 6% ao mês: taxas hipotéticas"}),
    cena(c, "ressalva", "titulo",
         "Só que teto não é desconto. Dobrar a dívida continua sendo um péssimo negócio. Se aconteceu com você, acontece com muita gente. O melhor é pagar a fatura inteira e, se não der, comparar as taxas.",
         {"titulo": ["Teto não é", "desconto"], "subtitulo": "o limite evita o pior, mas não deixa barato"}),
    cena(c, "lista", "lista",
         "Antes de decidir, olha três coisas: a taxa por mês, o total que você vai pagar no fim e se dá pra pagar mais que o mínimo da fatura.",
         {"titulo": ["Antes de decidir,", "olha três coisas"], "itens": ["taxa por mês", "total pago no fim", "dá pra pagar mais que o mínimo?"]}),
    cta(c, "cta", "[[divida|R]] virando [[teto_total|R]]: você já viu isso numa fatura? Conta aqui.", ["Mil virando dois mil:", "você já viu isso?"]),
    ASS,
]
rot = escreve(c, "JQE-S053", "Rotativo do cartão: R$ 1.000 podem virar R$ 2.000", "Dívidas", "custo escondido", "explicador + comparação",
        "Taxas hipotéticas · Fonte: Lei 14.690/2023 (Planalto)",
        ["Lei 14.690/2023, art. 28, § 1º (Planalto), consultada em 01/12/2026: o total cobrado de juros e encargos não pode exceder o valor original da dívida",
         "Cálculo próprio: dívida × (1 + taxa)^meses; parcela = valor × i ÷ (1 − (1 + i)^−n). Taxas de 14% e 6% ao mês hipotéticas"],
        {"linha1": "Rotativo do cartão:", "linha2": "a dívida tem", "destaque": "um teto"},
        ["No rotativo, R$ 1.000 de dívida podem virar R$ 2.000. E a conta para aí.", "Rotativo do cartão: existe um limite para os juros?", "Quanto o rotativo pode cobrar de juros, no máximo?"], cenas,
        posts(c, "Rotativo do cartão: R$ 1.000 podem virar R$ 2.000", "No rotativo, R$ 1.000 de dívida podem virar R$ 2.000. E a conta para aí.",
              ["A lei limita juros e encargos ao valor original da dívida: R$ 1.000 de dívida, no máximo [[juros_max|R]] de juros", "Exemplo com juros hipotéticos de 14% ao mês: sem limite, [[sem8|R]] em 8 meses", "Parcelar em 6 vezes a 6% ao mês (hipotético): [[juros_parc|R]] de juros", "Teto não é desconto: compare as taxas e o total pago"],
              "Você já fez essa conta na sua fatura?",
              "Fonte: Lei 14.690/2023, art. 28 (Planalto), consultada em 01/12/2026. Taxas hipotéticas, só para ilustrar. Não é recomendação.",
              ["educacaofinanceira", "cartaodecredito", "dividas", "dinheiro"], "No rotativo, R$ 1.000 de dívida podem virar R$ 2.000. A lei põe um teto: veja a conta."),
        risco="baixo — lei conferida no Planalto; taxas hipotéticas")
rot["numeros_fonte"] = [{"descricao": "Teto: juros e encargos do rotativo e do parcelamento da fatura não podem exceder o valor original da dívida (100%)",
                         "valor": 100, "url": "https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14690.htm", "data_referencia": "2026-12-01"}]
json.dump(rot, open("/home/claude/juro-que-explico/episodios/JQE-S053/roteiro.json", "w"), ensure_ascii=False, indent=1)

# ====================================================== S054 — dividendo e preço da ação
c = Calc({"antes": "n * preco", "preco_ex": "preco - div", "depois_acao": "n * preco_ex", "dinheiro": "n * div", "total_depois": "depois_acao + dinheiro"},
         {"n": 20, "preco": 100, "div": 5})
cenas = [
    cena(c, "hook", "versus", "Ação de [[preco|R]] paga [[div|R]] de dividendo e vai para [[preco_ex|R]]. Você ganhou?",
         {"a": "[[preco|R]]", "b": "[[preco_ex|R]]", "rotulo_a": "antes do dividendo", "rotulo_b": "depois", "centro": "+ [[div|R]] no bolso"}),
    cena(c, "leo", "personagem_queda",
         "Pensa no Léo. Ele tem [[n|n0]] ações de [[preco|R]]: [[antes|R]]. Dividendo é a parte do lucro que a empresa paga a quem tem ação, aqui [[div|R]] por ação. No dia seguinte, o preço costuma cair mais ou menos esse tanto.",
         {"antes": 100, "depois": 95, "fala_antes": "Minha ação: [[preco|R]]", "fala_depois": "Caiu [[div|R]]...", "badge": "−R$ 5"}),
    cena(c, "conta", "formula",
         "Só que a conta fecha. [[n|n0]] ações a [[preco_ex|R]] valem [[depois_acao|R]]. Mais os [[dinheiro|R]] de dividendo que caíram na conta, dá [[total_depois|R]]. O mesmo valor de antes.",
         {"titulo": "Depois do dividendo", "linha1": "[[depois_acao|R]] + [[dinheiro|R]]", "resultado": "[[total_depois|R]]", "nota": "igual ao valor de antes"}),
    cena(c, "fluxo", "fluxo_setas",
         "Isso acontece porque o dinheiro do dividendo sai do caixa da empresa. Ela fica um pouco menor, e o preço se ajusta pra baixo, mais ou menos no tamanho do dividendo. Não é regra exata: o mercado oscila.",
         {"caixas": [{"texto": "dividendo sai do caixa", "tom": "neutro"}, {"texto": "empresa fica menor", "tom": "cinza"}, {"texto": "preço se ajusta", "tom": "ok"}],
          "setas": [{"rotulo": "[[div|R]] por ação", "tom": "neutro"}, {"rotulo": "preço cai uns [[div|R]]", "tom": "neutro"}]}),
    cena(c, "moral", "titulo",
         "Então dividendo não é dinheiro de graça. É parte do valor da empresa chegando ao seu bolso. Não é ruim: é um jeito de receber parte do lucro. Mas o que importa é a empresa lucrar pra continuar pagando.",
         {"titulo": ["Dividendo não é", "dinheiro de graça"], "subtitulo": "o preço se ajusta, o valor total é o mesmo"}),
    cena(c, "lista", "lista",
         "Quando for olhar uma empresa que paga dividendo, pergunta: ela lucra de verdade? Ela paga com folga? E o preço mais o dividendo, juntos, estão subindo com o tempo?",
         {"titulo": ["Antes de se animar", "com dividendo"], "itens": ["ela lucra de verdade?", "paga com folga?", "preço + dividendo, juntos"]}),
    cta(c, "cta", "Ação de [[preco|R]], dividendo de [[div|R]]: ganhou ou só mudou de lugar? Conta aqui.", ["Ganhou ou só", "mudou de lugar?"]),
    ASS,
]
escreve(c, "JQE-S054", "Ação paga dividendo e cai: você ganhou ou não?", "Dividendos", "pergunta com número", "explicador + personagem",
        "Exemplo ilustrativo · valores hipotéticos, sem impostos",
        ["Cálculo próprio: valor total = ações × preço depois do dividendo + dividendos recebidos", "Exemplo ilustrativo; o ajuste real do preço varia com o mercado"],
        {"linha1": "Dividendo pago,", "linha2": "preço cai:", "destaque": "ganhou ou não?"},
        ["Ação de R$ 100 paga R$ 5 de dividendo e vai para R$ 95. Você ganhou?", "Por que o preço da ação cai depois do dividendo?", "Dividendo é dinheiro de graça?"], cenas,
        posts(c, "Ação paga dividendo e cai: você ganhou ou não?", "Ação de R$ 100 paga R$ 5 de dividendo e vai para R$ 95. Você ganhou?",
              ["[[n|n0]] ações de R$ 100 = [[antes|R]]", "Depois do dividendo de R$ 5: [[depois_acao|R]] em ações + [[dinheiro|R]] no bolso", "Total: [[total_depois|R]], o mesmo de antes", "Dividendo é parte do valor da empresa, não dinheiro extra"],
              "Você já viu o preço da ação cair depois do dividendo?",
              "Exemplo ilustrativo, valores hipotéticos, sem impostos. Não é recomendação.",
              ["educacaofinanceira", "dividendos", "investimentos", "dinheiro"], "Ação de R$ 100 paga R$ 5 de dividendo e vai para R$ 95. Você ganhou?"),
        risco="baixo — conta ilustrativa, sem ativo citado")
