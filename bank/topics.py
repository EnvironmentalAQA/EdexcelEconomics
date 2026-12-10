"""Pearson Edexcel A level Economics A (9EC0) topic tree, from the specification (Themes 1-4).

Papers (100 marks, 2 hours each):
  9EC0/01 Markets and business behaviour (Themes 1 and 3): Section A 25 marks - five questions, each an explain/diagram part (4) and a
          multiple-choice part (1); Section B 50 marks - one data-response question (5, 8, 10, 12, 15); Section C 25 marks - one essay from two
  9EC0/02 The national and global economy (Themes 2 and 4): same structure
  9EC0/03 Microeconomics and macroeconomics (all themes): two data-response questions, each (a) 5, (b) 8, (c) 12 and EITHER (d) OR (e) 25
`kw` (regex, weight) pairs sort the real Pearson questions into topics within each paper.
"""

SECTIONS = [
    {"n": 1, "name": "Theme 1: Introduction to markets and market failure", "short": "Theme 1", "papers": (1, 3), "letter": "1", "group": "Microeconomics"},
    {"n": 2, "name": "Theme 2: The UK economy – performance and policies", "short": "Theme 2", "papers": (2, 3), "letter": "2", "group": "Macroeconomics"},
    {"n": 3, "name": "Theme 3: Business behaviour and the labour market", "short": "Theme 3", "papers": (1, 3), "letter": "3", "group": "Microeconomics"},
    {"n": 4, "name": "Theme 4: A global perspective", "short": "Theme 4", "papers": (2, 3), "letter": "4", "group": "Macroeconomics"},
]
MODULES = SECTIONS
OPTIONS = {}
OPTION_NAME = {}
OPTION_GROUP = {}
HEADING = {}

PAPERS = {
    1: {"code": "9EC0/01", "name": "Paper 1", "long": "Markets and business behaviour", "marks": 100, "time": "2 hours", "minutes": 120,
        "sections": (1, 3), "layout": "Section A: five 5-mark questions (explain + multiple choice); Section B: one 50-mark data response; Section C: one 25-mark essay from two."},
    2: {"code": "9EC0/02", "name": "Paper 2", "long": "The national and global economy", "marks": 100, "time": "2 hours", "minutes": 120,
        "sections": (2, 4), "layout": "Section A: five 5-mark questions (explain + multiple choice); Section B: one 50-mark data response; Section C: one 25-mark essay from two."},
    3: {"code": "9EC0/03", "name": "Paper 3", "long": "Microeconomics and macroeconomics", "marks": 100, "time": "2 hours", "minutes": 120,
        "sections": (1, 2, 3, 4), "layout": "Two 50-mark data-response questions drawing on all four themes: (a) 5, (b) 8, (c) 12, then EITHER (d) OR (e), a 25-mark essay."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
REQUIRED_PRACTICALS = []

_T = [
    # ------------------------------------------------------------------ Theme 1
    ("1.1", "nature-of-economics", "Nature of economics", 1,
     "Economics as a social science; positive and normative statements; the economic problem (scarcity, choice, opportunity cost); production possibility "
     "frontiers; specialisation and the division of labour; functions of money; free market, mixed and command economies (Smith, Hayek, Marx).",
     [(r"scarcity|opportunity cost|production possibilit|ppf|positive statement|normative|economic problem", 6), (r"speciali[sz]|division of labour|function.{0,8}money", 5),
      (r"free market economy|command economy|mixed economy|adam smith|hayek|marx", 5)]),
    ("1.2a", "demand-supply", "Demand, supply and price determination", 1,
     "Rational decision making; demand and its determinants; supply and its determinants; price determination and equilibrium; the price mechanism "
     "(rationing, incentive, signalling); consumer and producer surplus.",
     [(r"demand curve|supply curve|equilibrium|excess demand|excess supply|price mechanism|rationing|signal|incentive", 5),
      (r"consumer surplus|producer surplus|shift|determinants? of (demand|supply)|change in (price|demand|supply)", 4), (r"supply and demand diagram|demand and supply", 4)]),
    ("1.2b", "elasticities", "Elasticities", 1,
     "Price, income and cross elasticity of demand; price elasticity of supply: calculation, interpretation, determinants; the relationship between price "
     "elasticity of demand and total revenue; significance for consumers, firms and government.",
     [(r"elasticit|ped\b|yed\b|xed\b|pes\b|price inelastic|price elastic|income elastic|cross elastic|inferior good|normal good", 8)]),
    ("1.2c", "taxes-subsidies-behaviour", "Indirect taxes, subsidies and consumer behaviour", 1,
     "Specific and ad valorem taxes and subsidies: incidence on consumers and producers, area of tax revenue and subsidy; alternative views of consumer "
     "behaviour – bounded rationality, rules of thumb, anchoring, availability bias, social norms, altruism and fairness.",
     [(r"indirect tax|specific tax|ad valorem|incidence|subsid", 6), (r"behavioural|bounded rational|rule of thumb|anchoring|availability bias|nudge|default|altruism|social norm|habit", 7)]),
    ("1.3", "market-failure", "Market failure", 1,
     "Types of market failure; externalities (positive and negative, production and consumption, marginal private/social cost and benefit diagrams); "
     "public goods and the free-rider problem; information gaps (symmetric and asymmetric information).",
     [(r"market failure|externalit|social cost|social benefit|external cost|external benefit|merit good|demerit good", 7), (r"public good|free.rider|non.rival|non.excludab", 7),
      (r"information gap|asymmetric|imperfect information|symmetric information", 7)]),
    ("1.4", "government-intervention", "Government intervention and government failure", 1,
     "Indirect taxation, subsidies, maximum and minimum prices, tradable pollution permits, state provision of public goods, information provision and "
     "regulation; government failure (distortion of price signals, unintended consequences, excessive costs, information gaps).",
     [(r"government intervention|maximum price|minimum price|price ceiling|price floor|pollution permit|tradable permit|cap and trade|emissions trading", 7),
      (r"government failure|unintended consequence|regulat|state provision|information provision|ban|sugar tax|levy", 5)]),
    # ------------------------------------------------------------------ Theme 2
    ("2.1", "macro-performance", "Measures of economic performance", 2,
     "Economic growth (GDP, real and nominal, per capita, GNI, PPP, national happiness); inflation (CPI, RPI, causes – demand-pull, cost-push, growth of the "
     "money supply); employment and unemployment (measures, types, migration); the balance of payments current account.",
     [(r"\bgdp\b|gross domestic|real gdp|nominal|per capita|purchasing power parit|gni\b|happiness|wellbeing", 5), (r"inflation|deflation|consumer price index|\bcpi\b|\brpi\b|cost.push|demand.pull", 6),
      (r"unemployment|employment rate|claimant count|labour force survey|cyclical|structural unemploy|frictional", 6), (r"current account|balance of payments", 4)]),
    ("2.2", "aggregate-demand", "Aggregate demand", 2,
     "The components of AD (C + I + G + (X − M)) and the shape and shifts of the AD curve; consumption (income, interest rates, wealth, confidence), "
     "investment (growth, expectations, interest rates, accelerator), government expenditure and net trade.",
     [(r"aggregate demand|\bad curve|consumption|consumer spending|investment|savings|wealth effect|confidence|accelerator|net exports|government (spending|expenditure)", 6)]),
    ("2.3", "aggregate-supply", "Aggregate supply", 2,
     "Short-run AS and the factors that shift it (costs of raw materials, energy, exchange rates, tax); long-run AS – Keynesian and classical views and the "
     "factors that shift LRAS (technology, productivity, education and skills, demographics, competition policy).",
     [(r"aggregate supply|\bsras\b|\blras\b|short.run aggregate|long.run aggregate|productive capacity|keynesian|classical", 7), (r"productivity|cost of production|energy price|commodity price", 3)]),
    ("2.4", "national-income", "National income and the multiplier", 2,
     "National income, injections and withdrawals, equilibrium levels of real output, the multiplier (calculation from MPC, MPS, MPT, MPM) and its "
     "significance; wealth and income.",
     [(r"multiplier|marginal propensity|\bmpc\b|\bmps\b|injection|withdrawal|leakage|circular flow|national income", 8)]),
    ("2.5", "economic-growth", "Economic growth", 2,
     "Causes of growth (actual and potential); output gaps (positive and negative); the trade (business) cycle – boom, recession, recovery; the impact of "
     "growth on individuals, firms, the environment and current account; demand-side and supply-side shocks.",
     [(r"economic growth|output gap|trade cycle|business cycle|boom|recession|recovery|potential growth|actual growth|sustainable", 6)]),
    ("2.6a", "macro-objectives", "Macroeconomic objectives and conflicts", 2,
     "Possible macroeconomic objectives (growth, low unemployment, low and stable inflation, balance of payments equilibrium, balanced budget, environmental "
     "protection, greater income equality) and conflicts and trade-offs between them; the Phillips curve.",
     [(r"macroeconomic objective|trade.off|conflict|phillips curve|policy objective", 7)]),
    ("2.6b", "macro-policies", "Demand-side and supply-side policies", 2,
     "Monetary policy (Bank Rate, quantitative easing, the Monetary Policy Committee, transmission mechanism); fiscal policy (direct and indirect taxes, "
     "spending, automatic stabilisers, discretionary policy); supply-side policies (market-based and interventionist); strengths and weaknesses.",
     [(r"monetary policy|interest rate|bank rate|base rate|quantitative easing|monetary policy committee|bank of england|transmission", 6),
      (r"fiscal policy|budget|taxation|government spending|automatic stabili|expansionary|contractionary|austerity", 5), (r"supply.side polic|deregulat|privati[sz]|training|infrastructure", 6)]),
    # ------------------------------------------------------------------ Theme 3
    ("3.1", "business-growth", "Business growth", 3,
     "Sizes and types of firms (public and private sector, profit and not-for-profit); why some firms stay small; business growth – organic, vertical, "
     "horizontal and conglomerate integration; advantages and disadvantages; demergers.",
     [(r"merger|takeover|acquisition|integration|vertical|horizontal|conglomerate|organic growth|inorganic|demerger|stay small|small firm", 7), (r"not.for.profit|public sector|private sector", 3)]),
    ("3.2", "business-objectives", "Business objectives", 3,
     "Profit maximisation (MC = MR), revenue maximisation (MR = 0), sales maximisation (AC = AR), satisficing; the divorce of ownership from control and the "
     "principal-agent problem.",
     [(r"objective|profit maximi|revenue maximi|sales maximi|satisfic|principal.agent|divorce of ownership|shareholder", 7)]),
    ("3.3", "revenue-costs-profits", "Revenue, costs and profits", 3,
     "Average, marginal and total revenue and the link with PED; short-run and long-run costs; the law of diminishing returns; economies and diseconomies "
     "of scale; minimum efficient scale; normal, supernormal and loss-making firms; short-run and long-run shut-down points.",
     [(r"average cost|marginal cost|total cost|fixed cost|variable cost|diminishing (marginal )?returns|economies of scale|diseconomies|minimum efficient scale", 7),
      (r"total revenue|average revenue|marginal revenue|normal profit|supernormal|abnormal profit|shut.?down|loss", 5)]),
    ("3.4a", "efficiency-perfect-competition", "Efficiency and perfect competition", 3,
     "Allocative, productive, dynamic and X-efficiency; the characteristics of perfect competition; short-run and long-run equilibrium; monopolistic "
     "competition – characteristics and profit maximising equilibrium.",
     [(r"perfect competition|perfectly competitive|price taker|monopolistic competition|allocative|productive efficiency|dynamic efficiency|x.efficien|x-inefficien", 8)]),
    ("3.4b", "oligopoly", "Oligopoly", 3,
     "Characteristics of oligopoly; concentration ratios; collusive and non-collusive behaviour; overt and tacit collusion, cartels and price leadership; "
     "simple game theory (the prisoners' dilemma, two-firm payoff matrix); types of price competition (price wars, predatory and limit pricing) and "
     "non-price competition.",
     [(r"oligopol|concentration ratio|collusi|cartel|price leader|game theory|prisoners|payoff|price war|predatory|limit pricing|non.price competition|interdepend", 8)]),
    ("3.4c", "monopoly-contestability", "Monopoly, monopsony and contestability", 3,
     "Monopoly – characteristics, profit maximising equilibrium, third-degree price discrimination, costs and benefits, natural monopoly; monopsony – "
     "characteristics, costs and benefits; contestable markets – barriers to entry and exit, sunk costs.",
     [(r"monopol|price discriminat|natural monopol|monopson|contestab|barrier|sunk cost|market power|dominant", 7)]),
    ("3.5", "labour-market", "Labour market", 3,
     "Demand for labour (derived demand, MRP, wage elasticity); supply of labour (wage and non-wage factors, wage elasticity); wage determination in "
     "competitive and non-competitive markets; government intervention (national minimum wage, maximum wages, public sector pay); labour mobility.",
     [(r"labour market|wage|labour supply|supply of labour|demand for labour|derived demand|marginal revenue product|trade union|minimum wage|labour mobility|occupational|geographical immobil|skills shortage|migrant worker", 7)]),
    ("3.6", "govt-intervention-firms", "Government intervention in markets (competition and regulation)", 3,
     "Controlling mergers (the CMA), monopoly power (price regulation, profit regulation, quality standards, performance targets), promoting competition and "
     "contestability (deregulation, competitive tendering, privatisation), protecting suppliers and employees; nationalisation; impact on firms and "
     "consumers; regulatory capture and asymmetric information.",
     [(r"competition and markets authority|\bcma\b|competition polic|regulator|ofgem|ofwat|ofcom|rpi.x|price cap|regulatory capture|nationalis|privatis|competitive tendering|deregulat", 8)]),
    # ------------------------------------------------------------------ Theme 4
    ("4.1a", "globalisation-trade", "Globalisation, specialisation and trade", 4,
     "Characteristics, causes and consequences of globalisation; absolute and comparative advantage (numerical examples), the assumptions and limitations; "
     "the pattern of trade; the terms of trade.",
     [(r"globali[sz]|comparative advantage|absolute advantage|terms of trade|pattern of trade|multinational|transnational|\bmnc|\btnc|free trade", 7)]),
    ("4.1b", "trading-blocs-protectionism", "Trading blocs, the WTO and protectionism", 4,
     "Types of trading bloc (free trade areas, customs unions, common markets, monetary unions), trade creation and diversion, the euro; the WTO; "
     "restrictions on free trade – tariffs (diagram), quotas, subsidies, non-tariff barriers – and their impact.",
     [(r"trading bloc|customs union|free trade area|common market|single market|monetary union|eurozone|\beuro\b|trade creation|trade diversion|world trade organi[sz]ation|\bwto\b", 7),
      (r"tariff|quota|protection|import dut|non.tariff|dumping|trade war|trade barrier|brexit", 7)]),
    ("4.1c", "bop-exchange-rates", "Balance of payments and exchange rates", 4,
     "Components of the balance of payments; causes of current account deficits and surpluses; policies to correct imbalances (expenditure switching and "
     "reducing); floating, fixed and managed exchange rates; revaluation, devaluation, appreciation, depreciation; competitive devaluation; Marshall-Lerner "
     "condition and the J-curve; international competitiveness (unit labour costs, relative export prices).",
     [(r"balance of payments|current account|capital account|financial account|deficit|surplus", 5), (r"exchange rate|depreciat|appreciat|devalu|revalu|currency|sterling|marshall.lerner|j.curve", 7),
      (r"international competitiveness|unit labour cost|relative export price", 7)]),
    ("4.2", "poverty-inequality", "Poverty and inequality", 4,
     "Absolute and relative poverty, causes and measures; inequality of income and wealth, the Lorenz curve and Gini coefficient; causes of inequality; "
     "the impact of economic change and development on inequality; the significance of capitalism for inequality.",
     [(r"poverty|inequalit|lorenz|gini|redistribut|wealth gap|income distribution|living wage", 8)]),
    ("4.3", "development", "Emerging and developing economies", 4,
     "Measures of development (HDI and its limitations); factors influencing growth and development (primary product dependency, volatile commodity "
     "prices, savings gap, foreign currency gap, capital flight, demographic factors, debt, access to credit and banking, infrastructure, education, "
     "property rights, corruption); strategies (market-orientated and interventionist, aid, debt relief, microfinance, fair trade, NGOs and the World Bank/IMF).",
     [(r"develop|emerging|human development index|\bhdi\b|primary product|commodity dependen|savings gap|foreign currency gap|capital flight|microfinance|aid\b|debt relief|fair trade|harrod|tourism", 7)]),
    ("4.4", "financial-sector", "The financial sector", 4,
     "The role of financial markets (savings, lending, exchange, forward markets, equity); market failure in the financial sector (asymmetric information, "
     "externalities, moral hazard, speculation and bubbles, market rigging); the role of central banks (monetary policy, lender of last resort, "
     "regulation of the financial system); commercial and investment banks; the liquidity/profitability trade-off.",
     [(r"financial (sector|market|crisis|system)|bank(s|ing)?\b|central bank|lender of last resort|moral hazard|speculat|bubble|liquidit|commercial bank|investment bank|bond|equity market|libor|regulation of banks|capital ratio", 7)]),
    ("4.5", "role-of-state", "Role of the state in the macroeconomy", 4,
     "Public expenditure (current, capital, transfer payments) and the reasons for its changing size; taxation (progressive, proportional, regressive; "
     "the Laffer curve); public sector finances (deficits, national debt, fiscal rules); macroeconomic policies in a global context (dealing with "
     "deflation, imbalances, inequality, financial crises, global markets and multinational tax avoidance).",
     [(r"public expenditure|public spending|transfer payment|progressive tax|regressive tax|proportional tax|laffer|national debt|fiscal deficit|budget deficit|public sector (finances|debt|net borrowing)|fiscal rule|tax avoidance|austerity", 8)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": None, "group": s["group"], "rps": []})

# wording the real papers use that the topic keywords above miss
EXTRA_KW = {
    "nature-of-economics": [(r"behave rationally|rational(ly)? (consumer|decision)", 4)],
    "demand-supply": [(r"demand for (rail|coffee|cocoa|housing|oil)|influenced demand|increased (uk )?demand for|fall in global oil prices|real price of", 4),
                      (r"price of (gas|electricity|cocoa|oil|coffee)", 3)],
    "taxes-subsidies-behaviour": [(r"tax on (the sale|hfss|sugar|soft drinks)|sugar tax|\d+% tax on", 6), (r"rationally|nudge", 4)],
    "market-failure": [(r"social optimum|less than the social|healthy food|hfss", 6)],
    "government-intervention": [(r"buffer stock|imposition of a|imposing a tax", 6)],
    "macro-performance": [(r"literacy and numeracy|falling house prices|house prices", 3)],
    "aggregate-supply": [(r"oil prices|competitiveness|skills of a country|young workers|labour immobility|immobility", 4)],
    "macro-policies": [(r"tax cuts|policies which could be used to improve|increase tax revenue|government might implement", 5)],
    "business-growth": [(r"remain small|small enterprises|constraints on business growth|expand in a particular country|number of firms in an industry|expansion of", 6)],
    "revenue-costs-profits": [(r"cost and revenue diagram|profitability|rise in .{0,20}profit|rising costs|diminishing marginal productivity|energy bills|gas prices on a firm|package holiday prices", 6)],
    "efficiency-perfect-competition": [(r"market structure that best describes|market structure", 6)],
    "oligopoly": [(r"highly concentrated|non-price strateg|price and non-price", 6)],
    "monopoly-contestability": [(r"market share for one company|consumer interest|open up and increase competition|switch to a cheaper|fees? charged by", 6)],
    "labour-market": [(r"labour immobility|cabin crew|staffing|literacy and numeracy", 5)],
    "globalisation-trade": [(r"transporting goods|economic integration|population (growth|in india)|rapid increases in population", 4)],
    "trading-blocs-protectionism": [(r"regional trade agreement|economic integration|trade agreement between", 7)],
    "bop-exchange-rates": [(r"forward markets? in currencies", 6)],
    "development": [(r"fairtrade|cocoa farmers|dependency on cocoa|lewis model|sub.saharan|rwand|mozambique|ghana|ivory coast|indonesia|volatility|population growth|rapid increases in population", 7)],
    "financial-sector": [(r"forward markets?", 6)],
    "role-of-state": [(r"tax revenue|tax cuts", 5)],
}
for _t in TOPICS:
    _t["kw"] = list(_t["kw"]) + EXTRA_KW.get(_t["slug"], [])
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
