"""Produção de segurança 08/12/2026: JQE-S055 (Selic sobe 1 ponto) e JQE-S056 (história de Luiz Barsi)."""
import sys, json
sys.path.insert(0, "/home/claude/juro-que-explico/lotes")
from _lib import *
ASS = assinatura()
REPO = "/home/claude/juro-que-explico"
HOJE = "2026-12-08"

# ====================================================== S055 — Selic sobe 1 ponto
c = Calc({"ganho": "valor * ponto", "ganho_mes": "ganho / 12", "g1": "v1 * ponto", "g3": "v3 * ponto"},
         {"valor": 10000, "ponto": 0.01, "v1": 1000, "v3": 50000, "dias": 45}, livres=[2026])
cenas = [
    cena(c, "hook", "numero_grande", "Se a Selic sobe um ponto, o que muda nos seus [[valor|R]]?",
         {"valor": "+1", "linhas": ["ponto na Selic.", "E os seus R$ 10 mil?"]},
         leg="Se a Selic sobe 1 ponto, o que muda nos seus [[valor|R]]?"),
    cena(c, "fluxo", "fluxo_setas",
         "Selic é a taxa básica de juros do país. Ela puxa outros juros: do dinheiro que você guarda ao que você pega emprestado.",
         {"caixas": [{"texto": "Selic", "tom": "ok"}, {"texto": "outros juros", "tom": "neutro"}, {"texto": "seu bolso", "tom": "ok"}],
          "setas": [{"rotulo": "puxa", "tom": "neutro"}, {"rotulo": "chega em", "tom": "neutro"}]}),
    cena(c, "copom", "titulo",
         "Quem decide é o Copom, um comitê do Banco Central, a cada [[dias|n0]] dias.",
         {"titulo": ["A cada 45 dias,", "o Copom decide"], "subtitulo": "Fonte: Banco Central, 2026"}),
    cena(c, "conta", "formula",
         "Agora a conta. Imagine [[valor|R]] num investimento que acompanha a Selic. Um ponto a mais, durante um ano inteiro, dá [[ganho|R]] a mais. Isso antes do imposto.",
         {"titulo": "1 ponto a mais", "linha1": "[[valor|R]] × 1%", "resultado": "[[ganho|R]]", "nota": "a mais por ano, antes do imposto"}),
    cena(c, "mes", "versus",
         "Por mês, são uns [[ganho_mes|R]]. Não muda a vida de ninguém da noite pro dia.",
         {"a": "[[ganho|R]]", "b": "[[ganho_mes|R]]", "rotulo_a": "a mais por ano", "rotulo_b": "mais ou menos, por mês", "centro": "÷ 12"}),
    cena(c, "tamanho", "linhas",
         "E o tamanho do efeito depende de quanto você tem. Com [[v1|R]], são [[g1|R]] por ano. Com [[v3|R]], são [[g3|R]].",
         {"titulo": "Extra por ano, em reais", "x_rotulo": "mil reais guardados", "x_ticks": [0, 10, 20, 30, 40, 50], "ymax": 500, "ymin": 0, "y_passo": 100, "y_fmt": "num",
          "series": [{"nome": "1 ponto a mais", "destaque": True, "pontos": [[0, 0], [10, 100], [20, 200], [30, 300], [40, 400], [50, 500]],
                      "velocidade": 0.8, "inicio": 0.2, "rotulo_final": "[[g3|R]]"}]}),
    cena(c, "duo", "duo",
         "Mas tem o outro lado. A Bia guardou, e ganha um pouco mais. O Léo deve. Se o juro da dívida dele subir o mesmo tanto, ele paga mais. Já parcela com taxa fixa, assinada antes, não muda.",
         {"leo": {"fala": "Eu devo", "rotulo": "paga mais juros", "valor": 100, "texto": "custa mais"},
          "bia": {"fala": "Eu guardei", "rotulo": "ganha mais juros", "valor": 100, "texto": "rende mais"}}),
    cena(c, "lista", "lista",
         "Então, antes de comemorar ou reclamar, olhe três coisas: seu dinheiro acompanha a Selic? Sua dívida tem taxa fixa? E os preços, estão subindo quanto?",
         {"titulo": ["Antes de comemorar,", "olhe três coisas"], "itens": ["seu dinheiro segue a Selic?", "sua dívida tem taxa fixa?", "os preços sobem quanto?"]}),
    cta(c, "cta", "Um ponto na Selic: nos seus [[valor|R]] ou na sua dívida, onde pesa mais? Comenta aqui.", ["1 ponto na Selic:", "onde pesa pra você?"]),
    ASS,
]
rot = escreve(c, "JQE-S055", "Selic sobe 1 ponto: o que muda no seu bolso?", "Economia no bolso", "pergunta com número", "explicador + personagens",
        "Exemplo ilustrativo, sem impostos · Fonte: Banco Central",
        ["Banco Central, Relatório de Política Monetária (jun/2026), seção Copom: o Copom define, a cada 45 dias, a taxa básica de juros, a Selic",
         "Banco Central, relatório do sistema Selic 2023: a Selic é a taxa básica de juros da economia, que influencia outras taxas",
         "Cálculo próprio: ganho extra anual = valor × 1 ponto percentual, antes de impostos, para um investimento que acompanhe a Selic"],
        {"linha1": "ponto na Selic:", "linha2": "o que muda", "destaque": "no seu bolso?"},
        ["Se a Selic sobe 1 ponto, o que muda nos seus R$ 10 mil?", "1 ponto a mais na Selic vale quantos reais por ano?", "R$ 10 mil e 1 ponto de Selic: quanto dá por mês?"], cenas,
        posts(c, "Se a Selic sobe 1 ponto, o que muda nos seus R$ 10 mil?", "Se a Selic sobe 1 ponto, o que muda nos seus R$ 10 mil?",
              ["R$ 10 mil que acompanham a Selic: [[ganho|R]] a mais por ano, antes do imposto", "Por mês, mais ou menos [[ganho_mes|R]]", "Quem deve com juro que sobe junto paga mais", "Parcela com taxa fixa já assinada não muda"],
              "1 ponto na Selic pesa mais no que você guarda ou no que você deve?",
              "Fonte: Banco Central (Relatório de Política Monetária, jun/2026). Exemplo ilustrativo, sem impostos. Não é recomendação.",
              ["educacaofinanceira", "selic", "juros", "dinheiro"], "Se a Selic sobe 1 ponto, o que muda nos seus R$ 10 mil?"),
        risco="baixo — conceito conferido no Banco Central; sem taxa atual nem previsão")
rot["numeros_fonte"] = [{"descricao": "O Copom define a taxa básica de juros (Selic) a cada 45 dias", "valor": 45,
                         "url": "https://www.bcb.gov.br/content/ri/relatorioinflacao/202606/rpm202606p.pdf", "data_referencia": HOJE}]
json.dump(rot, open(f"{REPO}/episodios/JQE-S055/roteiro.json", "w"), ensure_ascii=False, indent=1)

# ====================================================== S056 — Luiz Barsi (história)
c = Calc({"meses": "meta / por_mes", "m_reinv": "ceil(log(1 + meta * dy / por_mes) / log(1 + dy))"},
         {"meta": 100000, "por_mes": 1000, "dy": 0.005}, livres=[7, 14, 1939, 1970, 2026])


def acoes_sem(m):
    return round(1000 * m)


def acoes_com(m):
    return round(1000 * ((1.005 ** m) - 1) / 0.005)


cenas = [
    cena(c, "hook", "versus", "Como um menino que engraxava sapatos aos sete anos virou referência em dividendos?",
         {"a": "BOLSA", "b": "7 anos", "rotulo_a": "onde ficou conhecido", "rotulo_b": "engraxando sapatos", "centro": "↑"},
         leg="Como um menino que engraxava sapatos aos 7 anos virou referência em dividendos?"),
    cena(c, "infancia", "titulo",
         "É Luiz Barsi, nascido em São Paulo, em mil novecentos e trinta e nove. Perdeu o pai com um ano, morou num cortiço com a mãe e foi engraxar sapatos para ajudar.",
         {"titulo": ["Luiz Barsi,", "nascido em 1939"], "subtitulo": "Fonte: InfoMoney"},
         leg="É Luiz Barsi, nascido em São Paulo, em 1939. Perdeu o pai com um ano, morou num cortiço com a mãe e foi engraxar sapatos para ajudar."),
    cena(c, "corretora", "numero_grande",
         "Aos quatorze anos, conseguiu emprego numa corretora de valores. Depois estudou contabilidade, economia e direito.",
         {"valor": "14", "linhas": ["anos: emprego", "numa corretora"]},
         leg="Aos 14 anos, conseguiu emprego numa corretora de valores. Depois estudou contabilidade, economia e direito."),
    cena(c, "plano", "formula",
         "Em mil novecentos e setenta, escreveu um estudo: ações garantem o futuro. O plano era comprar mil ações de uma empresa por mês, até juntar cem mil.",
         {"titulo": "O plano, desde 1970", "linha1": "1.000 por mês", "resultado": "100.000", "nota": "ações · Fonte: InfoMoney"},
         leg="Em 1970, escreveu um estudo: “Ações Garantem o Futuro”. O plano era comprar 1.000 ações de uma empresa por mês, até juntar 100.000."),
    cena(c, "linhas", "linhas",
         "Dividendo é a parte do lucro paga a quem tem ação. Num exemplo hipotético, sem os números dele, com preço parado: só comprando, a meta leva [[meses|n0]] meses. Usando o dividendo para comprar mais, [[m_reinv|n0]].",
         {"titulo": "Exemplo hipotético", "x_rotulo": "meses", "x_ticks": [0, 20, 40, 60, 80, 100], "ymax": 120000, "ymin": 0, "y_passo": 40000, "y_fmt": "num",
          "series": [{"nome": "só comprando", "pontos": [[m, acoes_sem(m)] for m in (0, 20, 40, 60, 80, 100)], "velocidade": 0.8, "inicio": 0.2, "rotulo_final": "[[meses|n0]]"},
                     {"nome": "reinvestindo", "destaque": True, "pontos": [[m, acoes_com(m)] for m in (0, 20, 40, 60, c.v("m_reinv"))], "velocidade": 0.8, "inicio": 0.4, "rotulo_final": "[[m_reinv|n0]]"}]}),
    cena(c, "ciclo", "fluxo_setas",
         "Era o que ele fazia: o dividendo voltava para comprar mais ações. Segundo o InfoMoney, em dez anos a renda já permitia parar de trabalhar.",
         {"caixas": [{"texto": "tem ações", "tom": "neutro"}, {"texto": "recebe dividendo", "tom": "ok"}, {"texto": "compra mais", "tom": "ok"}],
          "setas": [{"rotulo": "paga", "tom": "neutro"}, {"rotulo": "volta", "tom": "neutro"}]}),
    cena(c, "ressalva", "lista",
         "Mas calma. Foi outra época, e é a história de uma pessoa. Colocar tudo numa empresa só é arriscado. Dividendo pode cair. E ninguém promete o mesmo resultado.",
         {"titulo": ["Antes de copiar,", "lembre disto"], "itens": ["foi outra época", "uma empresa só é arriscado", "dividendo pode cair"]}),
    cta(c, "cta", "De engraxate aos sete anos aos dividendos: qual parte dessa história mais te marcou? Comenta.", ["De engraxate", "aos dividendos"]),
    ASS,
]
cenas[7]["leg"] = "De engraxate aos 7 anos aos dividendos: qual parte dessa história mais te marcou? Comenta."
rot = escreve(c, "JQE-S056", "Luiz Barsi: de engraxate aos 7 anos aos dividendos", "Histórias de investidores", "história", "história",
        "História: InfoMoney · gráfico hipotético, não são dados dele",
        ["InfoMoney, perfil “Luiz Barsi” (https://www.infomoney.com.br/perfil/luiz-barsi/, página modificada em 10/03/2023), consultado em 08/12/2026: nascimento em 1939, infância, engraxate aos 7, corretora aos 14, estudo de 1970, plano de 1.000 ações por mês, meta de 100 mil, reinvestimento dos dividendos",
         "Suno, “Luiz Barsi” (https://www.suno.com.br/tudo-sobre/luiz-barsi/, modificada em 30/09/2025), consultada em 08/12/2026: confirma nascimento em 1939 em São Paulo e o trabalho como engraxate",
         "Cálculo próprio e hipotético: compras de 1.000 por mês, com e sem reinvestir 0,5% ao mês, preço constante, sem impostos",
         "História de uma pessoa, sem citar ativo e sem recomendação"],
        {"linha1": "engraxando", "linha2": "sapatos. Depois,", "destaque": "a Bolsa"},
        ["Como um menino que engraxava sapatos aos 7 anos virou referência em dividendos?", "Aos 7 anos ele engraxava sapatos. O que veio depois?", "O plano de 1.000 ações por mês que começou nos anos 1970."], cenas,
        posts(c, "Luiz Barsi: de engraxate aos 7 anos aos dividendos", "Como um menino que engraxava sapatos aos 7 anos virou referência em dividendos?",
              ["Nasceu em 1939, em São Paulo, e engraxou sapatos desde os 7 anos", "Aos 14, foi trabalhar numa corretora de valores", "Em 1970, escreveu o estudo “Ações Garantem o Futuro”", "O plano: comprar 1.000 ações por mês e usar os dividendos para comprar mais"],
              "Qual parte dessa história mais te marcou?",
              "Fonte: InfoMoney (perfil de Luiz Barsi), consultado em 08/12/2026. É a história de uma pessoa, não é recomendação nem promessa de resultado.",
              ["educacaofinanceira", "dividendos", "luizbarsi", "investimentos"], "Como um menino que engraxava sapatos aos 7 anos virou referência em dividendos?"),
        risco="médio-baixo — pessoa real; só fatos de fontes jornalísticas, sem frases, sem ativo citado")
IM = "https://www.infomoney.com.br/perfil/luiz-barsi/"
rot["numeros_fonte"] = [{"descricao": d, "valor": v, "url": IM, "data_referencia": HOJE} for d, v in (
    ("Ano de nascimento de Luiz Barsi", 1939), ("Idade em que começou a engraxar sapatos", 7), ("Idade do emprego em corretora", 14),
    ("Ano do estudo Ações Garantem o Futuro", 1970), ("Ações compradas por mês no plano", 1000), ("Meta de ações", 100000))]
json.dump(rot, open(f"{REPO}/episodios/JQE-S056/roteiro.json", "w"), ensure_ascii=False, indent=1)
