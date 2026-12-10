"""Data-response practice cases.  Papers 1 and 2: parts (a) 5, (b) 8, (c) 10, (d) 12, (e) 15.  Paper 3: (a) 5, (b) 8, (c) 12, EITHER (d) OR (e) 25.
Extracts are written for practice; figures are illustrative unless a source is named."""
from gen.model import Case, T, C
from bank.marking import DR
from bank import diagrams as dg

CASES = [
    Case("C1-COFFEE", 1, "The coffee shop market", [
        ("Extract A – Rising costs for coffee shops", "Wholesale arabica coffee prices doubled between 2023 and 2024 after droughts in Brazil and Vietnam. Coffee shops also "
         "face higher rents and a rise in the National Living Wage to £12.21 an hour. The average price of a latte in the UK rose from £3.20 to £3.60. "
         "Independent cafés say they cannot absorb the costs; the large chains, with long-term supply contracts, have raised prices more slowly."),
        ("Extract B – A market of chains and independents", "Three chains – Costa, Starbucks and Caffè Nero – have around 40% of coffee-shop outlets, but more than "
         "8 000 independent cafés compete on atmosphere, local roasting and service. Opening a café requires modest capital: leased premises, a machine and staff. "
         "Many independents close within three years."),
        ("Extract C – Paper cups", "The UK uses an estimated 2.5 billion disposable coffee cups a year; fewer than 1 in 400 is recycled because the plastic lining is "
         "hard to separate. Some chains charge 25p extra for a disposable cup; MPs have proposed a compulsory 'latte levy'.")],
        [T(["", "2023", "2024"], [["Average latte price", "£3.20", "£3.60"], ["Cups sold by a typical chain outlet (per week)", "3 000", "2 850"]], caption="Figure 1 – Price and sales at a typical outlet")]),
    Case("C1-WATER", 1, "Water companies and regulation", [
        ("Extract A – A natural monopoly", "England's water and sewerage services were privatised in 1989. Each company is the only supplier in its region: duplicating "
         "pipes would be hugely wasteful. Ofwat sets the prices companies may charge for five-year periods and the investment they must make."),
        ("Extract B – Sewage and dividends", "In 2023 water companies discharged untreated sewage into rivers and seas for 3.6 million hours. Critics point out that "
         "companies paid billions in dividends while borrowing heavily; Thames Water's debts reached £15 billion. Ofwat fined several firms and allowed bills to rise "
         "by an average of 36% over five years to fund £104 billion of investment."),
        ("Extract C – Should water be nationalised?", "Some campaigners want the industry taken back into public ownership. Others warn that buying the companies "
         "would cost tens of billions and that state-run industries were short of investment before 1989.")],
        [C("Year", "Hours of sewage spills (millions)", {"spills": [(2019, 1.5), (2020, 3.1), (2021, 2.7), (2022, 1.8), (2023, 3.6)]}, style="bars", caption="Figure 1 – Recorded sewage spills, England")]),
    Case("C1-AIRLINES", 1, "Short-haul airlines", [
        ("Extract A – An oligopoly in the skies", "Three airlines carry over 60% of passengers on UK short-haul routes. Fares change daily as airlines use dynamic pricing: "
         "a seat bought six months ahead may cost £30, the same seat bought the day before £180. Airlines compete hard on headline fares but charge for bags, seats and "
         "priority boarding."),
        ("Extract B – Slots and entry", "Take-off and landing slots at busy airports such as Gatwick are scarce and are often held by incumbents. A new entrant can lease "
         "aircraft, but it must build a brand and buy slots that may cost millions of pounds."),
        ("Extract C – Pilots and crew", "Airlines reported shortages of pilots and cabin crew after the pandemic. Training a pilot costs over £100 000; some airlines raised "
         "starting pay for cabin crew by 15%.")],
        [T(["Airline", "Share of UK short-haul passengers (%)"], [["Airline A", "26"], ["Airline B", "21"], ["Airline C", "15"], ["Others", "38"]], caption="Figure 1 – Market shares, 2024")]),
    Case("C1-SUGAR", 1, "Sugar, health and the soft drinks levy", [
        ("Extract A – The levy", "The Soft Drinks Industry Levy, introduced in 2018, charges producers 18p per litre for drinks with 5–8g of sugar per 100ml and 24p for "
         "drinks above 8g. Many producers reformulated: the average sugar content of drinks subject to the levy fell by about 46%."),
        ("Extract B – Obesity", "Around 26% of adults in England are obese. Obesity-related illness costs the NHS an estimated £6.5 billion a year. Consumers may not "
         "consider the long-term health effects of sugary diets when they choose what to eat."),
        ("Extract C – Nudges", "Supermarkets are banned from placing high-sugar foods at checkouts and store entrances. The government also requires calorie labels on menus "
         "in large restaurants.")],
        [C("Year", "Sugar sold in levied drinks (thousand tonnes)", {"sugar": [(2015, 135), (2016, 128), (2017, 110), (2018, 82), (2019, 73)]}, style="line", caption="Figure 1 – Sugar in soft drinks subject to the levy")]),
    Case("C2-INFLATION", 2, "UK inflation and interest rates", [
        ("Extract A – The inflation surge", "UK CPI inflation reached 11.1% in October 2022, its highest for 41 years. Russia's invasion of Ukraine pushed up gas and food "
         "prices, while a tight labour market raised wages. By mid-2024 inflation had fallen back to the 2% target."),
        ("Extract B – The Bank responds", "The Monetary Policy Committee raised Bank Rate from 0.1% to 5.25%. Mortgage rates for many households more than doubled when their "
         "fixed deals ended. Economists debated whether higher interest rates could do much about inflation caused by energy prices."),
        ("Extract C – Households squeezed", "Real wages fell for much of 2022 and 2023. The government paid energy bill support of up to £400 per household and capped "
         "the unit price of energy through the Energy Price Guarantee.")],
        [C("Year", "%", {"CPI inflation": [(2020, 0.9), (2021, 2.6), (2022, 9.1), (2023, 7.3), (2024, 2.5)], "Bank Rate": [(2020, 0.1), (2021, 0.1), (2022, 2.0), (2023, 5.0), (2024, 5.0)]},
           caption="Figure 1 – CPI inflation and Bank Rate (annual averages)")]),
    Case("C2-GROWTH", 2, "Productivity and economic growth", [
        ("Extract A – The productivity puzzle", "UK labour productivity grew by about 2% a year before the 2008 financial crisis, but by only around 0.5% a year since. "
         "Output per hour is lower than in France, Germany and the USA. Business investment is among the lowest in the G7."),
        ("Extract B – Infrastructure", "The government cancelled the northern leg of the HS2 rail line in 2023, saying the money would fund other transport projects. "
         "Businesses complain of slow planning decisions, congested roads and a shortage of skilled workers."),
        ("Extract C – Growth and the environment", "Faster growth would raise tax revenue and living standards. But environmental groups warn that growth based on "
         "construction and air travel could make the UK's target of net zero carbon emissions by 2050 harder to reach.")],
        [T(["Country", "Output per hour (US&#36;, 2023)", "Business investment (% GDP)"], [["UK", "71", "10"], ["France", "80", "14"], ["Germany", "82", "12"], ["USA", "89", "13"]],
           caption="Figure 1 – Productivity and investment")]),
    Case("C2-TRADE", 2, "Trade after Brexit", [
        ("Extract A – New barriers", "The UK left the EU's single market and customs union in January 2021. Trade remains tariff-free under the Trade and Cooperation "
         "Agreement, but exporters now face customs declarations, rules-of-origin checks and veterinary certificates. Small firms have been hit hardest."),
        ("Extract B – New partners", "The UK has signed trade deals with Australia and New Zealand and joined the CPTPP, a trading bloc of eleven Pacific countries. "
         "The government estimates these deals will add less than 0.1% to GDP in the long run."),
        ("Extract C – The pound and the current account", "The pound fell sharply after the 2016 referendum. The current account deficit has averaged about 3–4% of GDP, "
         "financed by inflows of foreign investment.")],
        [C("Year", "£ billion", {"UK goods exports to EU": [(2018, 173), (2019, 172), (2020, 145), (2021, 154), (2022, 190)], "UK goods exports to non-EU": [(2018, 177), (2019, 200), (2020, 165), (2021, 167), (2022, 207)]},
           caption="Figure 1 – UK goods exports (current prices)")]),
    Case("C2-DEVELOP", 2, "Development in sub-Saharan Africa", [
        ("Extract A – Commodities", "Many countries in sub-Saharan Africa rely on exports of oil, metals or crops. When commodity prices fell in 2015, Nigeria and Angola "
         "suffered recessions and currency crises. Ghana, which exports gold, cocoa and oil, needed an IMF loan of &#36;3 billion in 2023."),
        ("Extract B – Barriers to development", "Over 40% of the region's population lives on less than &#36;2.15 a day. Weak infrastructure, limited access to banking, corruption "
         "and rapid population growth hold back development. Mobile money services such as M-Pesa have given millions of people access to payments and savings."),
        ("Extract C – Aid or trade?", "Some economists argue that aid supports health and education; others claim it creates dependency and corruption, and that "
         "removing trade barriers in rich countries would do more.")],
        [T(["Country", "HDI (2022)", "GNI per capita (PPP &#36;)", "Share of exports from commodities (%)"], [["Ghana", "0.602", "6 000", "80"], ["Kenya", "0.601", "5 000", "55"], ["Nigeria", "0.548", "5 000", "90"], ["Botswana", "0.708", "16 000", "88"]],
           caption="Figure 1 – Development indicators")]),
    Case("C3-ENERGY", 3, "Energy markets and the economy", [
        ("Extract A – The energy price shock", "Wholesale gas prices in Europe rose more than five-fold in 2022. Energy-intensive firms such as steel and glass makers "
         "cut output. Household energy bills would have reached over £4 000 a year without government support."),
        ("Extract B – Windfall profits", "Oil and gas producers made record profits. The government introduced an Energy Profits Levy, a 25% (later 35%) tax on the "
         "UK profits of oil and gas firms, while giving allowances for investment in new production."),
        ("Extract C – The macroeconomic effect", "Higher energy costs pushed inflation into double digits, reduced real incomes and worsened the UK's current account, "
         "as the UK imports around 40% of its gas. The Bank of England warned of a recession."),
        ("Extract D – The road to net zero", "Renewable electricity has low running costs but needs large up-front investment. The UK generated over 40% of its "
         "electricity from renewables in 2023, and plans to decarbonise the power grid by 2030.")],
        [C("Month (2021–2023)", "Wholesale gas price (pence per therm)", {"gas": [(1, 50), (4, 80), (7, 120), (10, 250), (13, 200), (16, 280), (19, 420), (22, 260), (25, 150), (28, 110), (31, 100), (34, 90)]}, caption="Figure 1 – UK wholesale gas price")]),
    Case("C3-HOUSING", 3, "Housing", [
        ("Extract A – Unaffordable homes", "In England the average house price is about eight times average earnings, compared with four times in the late 1990s. "
         "Rents rose by over 9% in 2023. Home ownership among 25–34 year olds has fallen sharply."),
        ("Extract B – Supply", "Around 230 000 homes were built in England in 2023, short of the government's target of 300 000. Builders blame planning rules, shortages "
         "of skilled workers and the cost of materials; critics say large builders hold land back to keep prices high."),
        ("Extract C – Interest rates", "When interest rates were close to zero, cheap mortgages helped push up house prices. Higher Bank Rate since 2022 has cooled the "
         "market, but has raised the cost of borrowing for builders and buyers alike.")],
        [C("Year", "Ratio", {"house price to earnings": [(1999, 4.1), (2004, 6.5), (2009, 6.3), (2014, 7.1), (2019, 7.8), (2023, 8.3)]}, caption="Figure 1 – House price to earnings ratio, England")]),
    Case("C3-RETAIL", 3, "The high street and online retail", [
        ("Extract A – Shops close", "More than 6 000 UK shops closed in 2023. Online sales account for around a quarter of all retail sales. Large online platforms "
         "benefit from enormous economies of scale and network effects."),
        ("Extract B – A dominant platform?", "The Competition and Markets Authority has investigated whether a leading online marketplace uses data on sellers to favour "
         "its own products. Sellers say they have little choice but to use the platform."),
        ("Extract C – Jobs and towns", "Retail employs around 3 million people. The shift online has created warehouse jobs, often in different places from the "
         "closing shops. Some local councils cut business rates for high-street shops; others call for a tax on online sales.")],
        [C("Year", "Online share of retail sales (%)", {"online": [(2015, 13), (2017, 16), (2019, 19), (2020, 30), (2021, 28), (2023, 26)]}, caption="Figure 1 – Online sales")]),
]

M5 = "Knowledge 1, Application 2, Analysis 2."

QUESTIONS = [
    # ---------------------------------------------------------------- C1-COFFEE (Paper 1)
    DR("C1-COFFEE-a", "elasticities", "C1-COFFEE", "With reference to Figure 1, calculate the price elasticity of demand for lattes at the typical outlet and explain what it shows.", 5,
       [M5, "Formula: %ΔQd ÷ %ΔP (1)", "%ΔQd = −5%; %ΔP = +12.5% (1)", "PED = −0.4 (1)", "Price inelastic – demand is not very responsive (1)",
        "Revenue rises from £9 600 to £10 260 – so raising price increases revenue (1)", "Habitual purchase/few close substitutes (1)"], d=2),
    DR("C1-COFFEE-b", "demand-supply", "C1-COFFEE", "With reference to Extract A, examine the likely effects of rising costs on the market for coffee. Use a supply and demand diagram in your answer.", 8,
       ["AO1: costs of production shift supply to the left", "AO2: wholesale prices doubled; living wage £12.21; rent", "AO3: higher equilibrium price (£3.20 to £3.60), lower quantity; size depends on PED",
        "AO4: chains with long-term contracts raise prices more slowly; costs may be passed on less if demand is elastic; magnitude/time lags"], d=3, msfigs=[dg.supply_shift(True)]),
    DR("C1-COFFEE-c", "efficiency-perfect-competition", "C1-COFFEE", "With reference to Extract B, assess the extent to which the coffee-shop market is monopolistically competitive.", 10,
       ["AO1: characteristics – many firms, differentiated products, low barriers", "AO2: over 8 000 independents, differentiation by atmosphere, modest capital, frequent closures",
        "AO3: firms have some price-making power; normal profit in the long run; diagram of long-run equilibrium",
        "AO4: three chains hold 40% of outlets – elements of oligopoly; brand loyalty and prime sites as barriers; depends on local market definition"], d=3, msfigs=[dg.monopolistic_lr()]),
    DR("C1-COFFEE-d", "revenue-costs-profits", "C1-COFFEE", "Discuss why many independent cafés close within three years, while large chains survive.", 12,
       ["AO1: economies of scale (purchasing, marketing, financial), costs and revenues, shut-down condition", "AO2: long-term supply contracts, higher rents and wages in Extract A",
        "AO3: higher average costs for independents; losses if AR < AVC lead to closure; chains spread fixed costs",
        "AO4: independents can differentiate and charge premium prices; diseconomies of scale for chains; some chains also close outlets; survival depends on location"], d=4),
    DR("C1-COFFEE-e", "government-intervention", "C1-COFFEE", "With reference to Extract C, discuss the case for a compulsory 25p charge on disposable coffee cups.", 15,
       ["AO1: negative externality of consumption/production; indirect tax; behavioural nudge", "AO2: 2.5 billion cups, fewer than 1 in 400 recycled",
        "AO3: charge internalises the external cost, reduces quantity towards social optimum; loss aversion makes a small charge effective; revenue for recycling",
        "AO4: PED of cups may be low; difficult to value the externality; alternatives (ban, regulation of linings, subsidy for reusable cups); regressive; evidence from the plastic bag charge (use fell by over 95%)"],
       d=4, msfigs=[dg.neg_ext_production()]),
    # ---------------------------------------------------------------- C1-WATER
    DR("C1-WATER-a", "monopoly-contestability", "C1-WATER", "With reference to Extract A, explain why water supply is a natural monopoly.", 5,
       [M5, "Natural monopoly: one firm can supply the market at lower average cost than two or more (1)", "Very high fixed/sunk costs of pipes and treatment (1)",
        "Economies of scale over the whole market – LRAC falls throughout (1)", "Application: duplicating pipes would be wasteful (1)", "Each company the only supplier in its region (1)"], d=2),
    DR("C1-WATER-b", "market-failure", "C1-WATER", "With reference to Extract B and Figure 1, examine why sewage discharges are an example of market failure.", 8,
       ["AO1: negative production externality; MSC > MPC", "AO2: 3.6 million hours of spills in 2023, rising trend in Figure 1",
        "AO3: firms ignore external costs to river users/wildlife; over-production of pollution; welfare loss", "AO4: also government/regulatory failure; difficulty measuring damage; firms face fines"],
       d=3, msfigs=[dg.neg_ext_production()]),
    DR("C1-WATER-c", "govt-intervention-firms", "C1-WATER", "Assess the effectiveness of price regulation by Ofwat.", 10,
       ["AO1: RPI−X / price caps; investment targets; fines", "AO2: five-year price periods; 36% bill rise to fund £104bn investment",
        "AO3: caps prevent monopoly pricing; incentive to cut costs; funds investment", "AO4: regulatory capture; asymmetric information; underinvestment and high debt suggest weakness; setting X is difficult"], d=4),
    DR("C1-WATER-d", "business-objectives", "C1-WATER", "Discuss whether the payment of large dividends by water companies is evidence of a principal–agent problem.", 12,
       ["AO1: divorce of ownership and control; principal–agent; objectives of shareholders vs managers", "AO2: billions paid in dividends while borrowing; Thames Water's £15bn debt",
        "AO3: here shareholders (principals) gain – the conflict is with consumers/regulator, not managers; financial engineering",
        "AO4: also a regulatory failure; managers may have pursued short-term profit to meet bonus targets; dividends needed to attract investment"], d=4),
    DR("C1-WATER-e", "govt-intervention-firms", "C1-WATER", "With reference to Extract C, discuss the case for and against the nationalisation of the water industry.", 15,
       ["AO1: nationalisation – state ownership; natural monopoly; public interest", "AO2: privatised 1989; sewage, dividends; cost of buying the firms",
        "AO3: state ownership could prioritise investment and the environment; no dividends; lower cost of borrowing",
        "AO4: cost of tens of billions; past underinvestment under state ownership; government failure; stronger regulation may achieve the same; X-inefficiency"], d=4),
    # ---------------------------------------------------------------- C1-AIRLINES
    DR("C1-AIRLINES-a", "oligopoly", "C1-AIRLINES", "With reference to Figure 1, calculate the three-firm concentration ratio and explain what it suggests about the market.", 5,
       [M5, "26 + 21 + 15 (1)", "= 62% (1)", "Oligopoly: a few firms dominate (1)", "Interdependence in pricing decisions (1)", "Some competitive fringe – others 38% (1)"], d=2),
    DR("C1-AIRLINES-b", "monopoly-contestability", "C1-AIRLINES", "With reference to Extract A, examine how airlines use price discrimination.", 8,
       ["AO1: third-degree price discrimination – conditions", "AO2: £30 six months ahead, £180 the day before", "AO3: late bookers (business) have inelastic demand; extraction of consumer surplus; higher profit",
        "AO4: some consumers gain lower fares; dynamic pricing may be closer to first degree; can increase output and fill seats"], d=3, msfigs=[dg.price_discrimination()]),
    DR("C1-AIRLINES-c", "monopoly-contestability", "C1-AIRLINES", "With reference to Extract B, assess the extent to which the UK short-haul airline market is contestable.", 10,
       ["AO1: contestability – barriers to entry and exit, sunk costs", "AO2: scarce slots costing millions; leasing aircraft", "AO3: leasing lowers sunk costs; slots and branding raise them",
        "AO4: contestability varies by airport; regional routes more contestable; regulation of slots"], d=3),
    DR("C1-AIRLINES-d", "labour-market", "C1-AIRLINES", "With reference to Extract C, discuss the likely effects of shortages of pilots and cabin crew on the airline labour market.", 12,
       ["AO1: wage determination; demand and supply of labour; elasticity of labour supply", "AO2: training costs over £100 000; 15% pay rise for crew",
        "AO3: excess demand raises wages; inelastic supply of pilots in the short run (long training); diagram",
        "AO4: airlines may cancel flights or automate; migration; pay rises raise costs and fares; differs between pilots and crew"], d=3, msfigs=[dg.labour_market()]),
    DR("C1-AIRLINES-e", "oligopoly", "C1-AIRLINES", "Discuss whether consumers benefit from non-price competition between airlines.", 15,
       ["AO1: non-price competition – branding, service, loyalty schemes, add-ons", "AO2: charges for bags and seats; headline fares", "AO3: low headline fares and choice; dynamic efficiency; innovation",
        "AO4: drip pricing exploits behavioural biases; information gaps; costs of advertising raise prices; depends on market concentration; game theory – price wars may be avoided"], d=4),
    # ---------------------------------------------------------------- C1-SUGAR
    DR("C1-SUGAR-a", "taxes-subsidies-behaviour", "C1-SUGAR", "With reference to Figure 1, calculate the percentage fall in sugar sold in levied drinks between 2015 and 2019 and explain one reason for the change.", 5,
       [M5, "(73 − 135)/135 × 100 (1)", "= −45.9% (1)", "Reformulation to avoid the levy (1)", "Higher price reduces quantity demanded (1)", "Announcement in 2016 – firms responded before 2018 (1)"], d=2),
    DR("C1-SUGAR-b", "market-failure", "C1-SUGAR", "With reference to Extract B, examine why sugary drinks may be over-consumed in a free market.", 8,
       ["AO1: demerit good; negative consumption externality; information failure", "AO2: 26% obese; £6.5bn NHS costs",
        "AO3: MSB < MPB; consumers ignore future/external costs – over-consumption", "AO4: some costs borne privately; individual choice; extent of information failure uncertain"], d=3),
    DR("C1-SUGAR-c", "taxes-subsidies-behaviour", "C1-SUGAR", "Assess the effectiveness of the Soft Drinks Industry Levy.", 10,
       ["AO1: specific tax; incidence; reformulation", "AO2: 18p/24p per litre; 46% fall in sugar content", "AO3: firms reformulated – lower sugar without large price rises",
        "AO4: obesity still rising; substitutes (sweets) untaxed; regressive; revenue raised for school sport"], d=3, msfigs=[dg.indirect_tax()]),
    DR("C1-SUGAR-d", "taxes-subsidies-behaviour", "C1-SUGAR", "With reference to Extract C, discuss the use of nudges to reduce sugar consumption.", 12,
       ["AO1: behavioural economics – nudges, choice architecture, framing, salience", "AO2: checkout bans; menu calorie labels", "AO3: low cost; preserves choice; corrects bounded rationality",
        "AO4: effects may be small; consumers ignore labels; habits; can be combined with taxes"], d=4),
    DR("C1-SUGAR-e", "government-intervention", "C1-SUGAR", "Discuss the extent to which government failure is likely to occur when governments intervene to reduce obesity.", 15,
       ["AO1: government failure – distortion of price signals, unintended consequences, excessive administrative costs, information gaps", "AO2: levy, checkout bans, labels",
        "AO3: valuing externalities is difficult; switching to untaxed products; regressive effects on low-income households",
        "AO4: evidence of reformulation suggests success; compare costs of intervention with NHS savings; long-term effects unclear"], d=5),
    # ---------------------------------------------------------------- C2-INFLATION (Paper 2)
    DR("C2-INFLATION-a", "macro-performance", "C2-INFLATION", "With reference to Figure 1, explain the difference between the changes in CPI inflation and Bank Rate between 2021 and 2023.", 5,
       [M5, "Inflation rose from 2.6% to a peak of 9.1% (annual average) (1)", "Bank Rate rose from 0.1% to 5.0% (1)", "Real interest rate was negative until 2024 (1)",
        "Bank Rate lags inflation – policy responds with a delay (1)", "Inflation falling in 2023 does not mean prices falling (1)"], d=2),
    DR("C2-INFLATION-b", "macro-performance", "C2-INFLATION", "With reference to Extract A, examine two causes of the rise in UK inflation in 2022.", 8,
       ["AO1: cost-push and demand-pull inflation", "AO2: gas and food prices after the invasion of Ukraine; tight labour market and wages",
        "AO3: SRAS shifts left; wage-price spiral; AD diagram", "AO4: cost-push larger; global vs domestic causes; time lags (Covid spending, QE)"], d=3, msfigs=[dg.ad_as_shift("SRAS", False)]),
    DR("C2-INFLATION-c", "macro-policies", "C2-INFLATION", "With reference to Extract B, assess the effectiveness of higher interest rates in reducing inflation.", 10,
       ["AO1: transmission mechanism", "AO2: Bank Rate 0.1% to 5.25%; mortgage rates doubled", "AO3: lower consumption and investment, appreciation – AD falls",
        "AO4: cost-push causes not addressed; time lags (fixed-rate mortgages); risk of recession; inflation back to 2% by 2024"], d=3),
    DR("C2-INFLATION-d", "macro-objectives", "C2-INFLATION", "Discuss the conflicts between macroeconomic objectives faced by the UK government and the Bank of England in 2022–2023.", 12,
       ["AO1: objectives – inflation, growth, unemployment, current account, public finances", "AO2: 11.1% inflation; recession warnings; energy support",
        "AO3: raising rates cuts inflation but slows growth; fiscal support helps households but adds to AD and borrowing; Phillips curve",
        "AO4: supply shock creates stagflation; conflicts in the short run may not persist; independence of the Bank"], d=4, msfigs=[dg.phillips()]),
    DR("C2-INFLATION-e", "role-of-state", "C2-INFLATION", "With reference to Extract C, discuss the case for government support for household energy bills.", 15,
       ["AO1: fiscal policy; transfer payments; price caps; equity", "AO2: £400 support; Energy Price Guarantee",
        "AO3: protects real incomes and the poorest; reduces measured inflation; avoids recession",
        "AO4: cost to public finances and debt; untargeted support helps the rich; weakens incentive to save energy; may conflict with Bank's tightening"], d=4),
    # ---------------------------------------------------------------- C2-GROWTH
    DR("C2-GROWTH-a", "aggregate-supply", "C2-GROWTH", "With reference to Figure 1, explain what is meant by labour productivity and compare the UK with Germany.", 5,
       [M5, "Output per worker/per hour (1)", "UK &#36;71 vs Germany &#36;82 per hour (1)", "UK about 13% lower (1)", "Linked to lower investment – 10% vs 12% of GDP (1)", "Higher productivity raises potential output (1)"], d=2),
    DR("C2-GROWTH-b", "aggregate-demand", "C2-GROWTH", "Examine two factors that influence the level of business investment.", 8,
       ["AO1: interest rates, expectations/confidence, accelerator, government policy, access to credit", "AO2: UK investment 10% of GDP, lowest in the G7",
        "AO3: higher rates raise cost of borrowing; uncertainty (Brexit) delays investment", "AO4: relative importance; animal spirits; tax allowances"], d=3),
    DR("C2-GROWTH-c", "macro-policies", "C2-GROWTH", "With reference to Extract B, assess the likely effects of increased government spending on infrastructure.", 10,
       ["AO1: AD and LRAS effects; multiplier", "AO2: HS2 cancellation, congestion, planning", "AO3: short run AD rises; long run LRAS shifts right – higher productivity",
        "AO4: long time lags; cost overruns; crowding out; opportunity cost; depends on the project"], d=3, msfigs=[dg.lras_shift()]),
    DR("C2-GROWTH-d", "macro-policies", "C2-GROWTH", "Discuss the use of supply-side policies to increase UK productivity.", 12,
       ["AO1: market-based (tax cuts, deregulation) and interventionist (education, training, infrastructure) policies", "AO2: skills shortage, slow planning, low investment",
        "AO3: LRAS shifts right; non-inflationary growth", "AO4: time lags; cost; uncertain effectiveness; market-based policies may increase inequality"], d=4),
    DR("C2-GROWTH-e", "economic-growth", "C2-GROWTH", "With reference to Extract C, discuss whether faster economic growth is desirable for the UK.", 15,
       ["AO1: benefits and costs of growth", "AO2: tax revenue, living standards; net zero target", "AO3: higher incomes, employment, public services; reduced deficit",
        "AO4: environmental costs and sustainability; inequality; inflation if demand-led; green growth is possible; depends on type of growth"], d=4),
    # ---------------------------------------------------------------- C2-TRADE
    DR("C2-TRADE-a", "trading-blocs-protectionism", "C2-TRADE", "With reference to Extract A, explain the difference between a free trade agreement and a customs union.", 5,
       [M5, "Free trade area: no tariffs between members, each sets own external tariffs (1)", "Customs union: plus a common external tariff (1)",
        "Rules-of-origin checks needed in a free trade area (1)", "Application: UK–EU TCA is tariff-free but has customs checks (1)", "UK can now sign own trade deals (1)"], d=2),
    DR("C2-TRADE-b", "globalisation-trade", "C2-TRADE", "With reference to Figure 1, examine the changes in UK goods exports between 2018 and 2022.", 8,
       ["AO1: trade patterns; nominal vs real", "AO2: exports to EU fell to £145bn in 2020 then rose to £190bn in 2022; non-EU exports higher",
        "AO3: pandemic and Brexit effects; inflation raises nominal values", "AO4: current prices exaggerate growth; single years misleading; services excluded"], d=3),
    DR("C2-TRADE-c", "trading-blocs-protectionism", "C2-TRADE", "Assess the likely benefits for the UK of joining the CPTPP.", 10,
       ["AO1: trading blocs; trade creation", "AO2: eleven Pacific countries; under 0.1% of GDP", "AO3: lower tariffs; access to growing markets; specialisation",
        "AO4: small gains; distance (gravity); already trade deals with many members; standards concerns"], d=3),
    DR("C2-TRADE-d", "bop-exchange-rates", "C2-TRADE", "With reference to Extract C, discuss the likely effects of a depreciation of the pound on the UK current account.", 12,
       ["AO1: depreciation; Marshall–Lerner; J-curve", "AO2: fall after 2016; deficit 3–4% of GDP", "AO3: exports cheaper, imports dearer – volumes adjust",
        "AO4: PEDs; J-curve time lags; imported inputs; non-price competitiveness"], d=4, msfigs=[dg.j_curve()]),
    DR("C2-TRADE-e", "trading-blocs-protectionism", "C2-TRADE", "Discuss whether the UK has benefited from leaving the EU single market.", 15,
       ["AO1: single market, trade creation and diversion, sovereignty over trade policy", "AO2: customs declarations, small firms; new deals",
        "AO3: control of regulation and trade deals; but higher non-tariff barriers reduce trade",
        "AO4: evidence (OBR estimate of 15% lower trade intensity); time scale; non-economic objectives"], d=5),
    # ---------------------------------------------------------------- C2-DEVELOP
    DR("C2-DEVELOP-a", "development", "C2-DEVELOP", "With reference to Figure 1, explain why HDI may give a better indication of development than GNI per capita.", 5,
       [M5, "HDI combines health, education and income (1)", "GNI per capita measures income only (1)", "Kenya and Nigeria have similar GNI but different HDI (0.601 vs 0.548) (1)",
        "Botswana's higher income is matched by higher HDI (1)", "HDI still excludes inequality and freedom (1)"], d=2),
    DR("C2-DEVELOP-b", "development", "C2-DEVELOP", "With reference to Extract A, examine how dependence on primary products can hold back economic growth.", 8,
       ["AO1: primary product dependency; volatility; Prebisch–Singer", "AO2: Nigeria and Angola recessions; Ghana's IMF loan; 80–90% of exports",
        "AO3: falling export revenue; currency crises; low YED of commodities", "AO4: Botswana's success with diamonds; depends on management of revenue (sovereign wealth funds)"], d=3),
    DR("C2-DEVELOP-c", "financial-sector", "C2-DEVELOP", "Assess the contribution of mobile money services to development.", 10,
       ["AO1: access to credit and banking; financial inclusion", "AO2: M-Pesa", "AO3: safer saving; easier payments; enables small business; remittances",
        "AO4: access to loans still limited; requires infrastructure; fees; risk of over-indebtedness"], d=3),
    DR("C2-DEVELOP-d", "development", "C2-DEVELOP", "Discuss the barriers to economic development in sub-Saharan Africa.", 12,
       ["AO1: factors influencing growth and development", "AO2: poverty (40% below &#36;2.15), infrastructure, corruption, population growth",
        "AO3: savings gap; low productivity; capital flight", "AO4: some countries growing quickly; prioritisation; interdependence of barriers"], d=4),
    DR("C2-DEVELOP-e", "development", "C2-DEVELOP", "With reference to Extract C, discuss whether aid or trade is more likely to promote development.", 15,
       ["AO1: aid types; trade liberalisation; comparative advantage", "AO2: dependency and corruption; trade barriers in rich countries",
        "AO3: aid fills savings and foreign currency gaps; trade generates income and jobs", "AO4: aid can be tied/misused; trade may lock in commodity dependence; both together"], d=4),
    # ---------------------------------------------------------------- Paper 3 cases
    DR("C3-ENERGY-a", "elasticities", "C3-ENERGY", "With reference to Figure 1 and Extract A, explain why the demand for household energy is price inelastic.", 5,
       [M5, "PED less than 1 (1)", "Necessity – heating and cooking (1)", "Few substitutes in the short run (1)", "Large price rises (five-fold) with little fall in use (1)", "Takes time to insulate or switch to heat pumps (1)"], d=2),
    DR("C3-ENERGY-b", "taxes-subsidies-behaviour", "C3-ENERGY", "With reference to Extract B, examine the likely effects of the Energy Profits Levy on oil and gas firms.", 8,
       ["AO1: tax on profits; incentives; supernormal profit", "AO2: 25% then 35%; investment allowances", "AO3: lower post-tax profit; allowance encourages investment",
        "AO4: may deter investment in the North Sea; price set globally so little effect on price"], d=3),
    DR("C3-ENERGY-c", "macro-performance", "C3-ENERGY", "With reference to Extract C, discuss the likely macroeconomic effects of higher energy prices on the UK.", 12,
       ["AO1: cost-push inflation; SRAS; current account", "AO2: double-digit inflation; 40% of gas imported; recession warning",
        "AO3: SRAS shifts left: higher price level, lower output; worse current account; lower real incomes and AD", "AO4: magnitude depends on duration; government support; exporters of energy gain"],
       d=3, msfigs=[dg.ad_as_shift("SRAS", False)]),
    DR("C3-ENERGY-d", "government-intervention", "C3-ENERGY", "EITHER: Evaluate the microeconomic and macroeconomic effects of policies to increase the use of renewable energy.", 25,
       ["AO1: subsidies, carbon taxes, regulation, investment; externalities; LRAS", "AO2: 40% renewables; 2030 target; up-front costs",
        "AO3: micro – lower external costs, price of energy, new industries; macro – investment raises AD and LRAS, lower import dependence, current account",
        "AO4: cost to taxpayers; intermittency; time lags; jobs lost in fossil fuels; international free riding"], d=5),
    DR("C3-ENERGY-e", "role-of-state", "C3-ENERGY", "OR: Evaluate the microeconomic and macroeconomic effects of government support for household energy bills.", 25,
       ["AO1: subsidies, price caps, transfer payments; fiscal policy", "AO2: over £4 000 bills without support; Energy Price Guarantee",
        "AO3: micro – protects consumers, distorts price signals, reduces incentive to save energy; macro – lower measured inflation, higher borrowing, supports AD",
        "AO4: targeting; opportunity cost; effect on public debt; conflict with monetary policy; temporary vs permanent"], d=5),
    DR("C3-HOUSING-a", "demand-supply", "C3-HOUSING", "With reference to Figure 1, explain what has happened to housing affordability since 1999.", 5,
       [M5, "Ratio rose from 4.1 to 8.3 (1)", "House prices have more than doubled relative to earnings (1)", "Demand has risen faster than supply (1)", "Low interest rates increased demand (1)", "Fewer young buyers can afford deposits (1)"], d=2),
    DR("C3-HOUSING-b", "elasticities", "C3-HOUSING", "With reference to Extract B, examine why the supply of new housing is price inelastic.", 8,
       ["AO1: PES and its determinants", "AO2: planning rules, skills shortages, material costs, land banking", "AO3: time to build; land availability; so price rises do little to raise supply",
        "AO4: more elastic in the long run; some regions more elastic; policy can change PES"], d=3, msfigs=[dg.pes_lines()]),
    DR("C3-HOUSING-c", "government-intervention", "C3-HOUSING", "Discuss the possible methods the government could use to make housing more affordable.", 12,
       ["AO1: supply-side and demand-side intervention; subsidies; rent controls", "AO2: 230 000 vs 300 000 target; rents up 9%",
        "AO3: planning reform and social housing raise supply; help-to-buy raises demand and prices", "AO4: government failure; time lags; rent controls cause shortages"], d=4, msfigs=[dg.max_price()]),
    DR("C3-HOUSING-d", "macro-policies", "C3-HOUSING", "EITHER: Evaluate the microeconomic and macroeconomic effects of higher interest rates on the housing market and the economy.", 25,
       ["AO1: monetary policy; transmission; wealth effect", "AO2: Bank Rate rises since 2022; cooling market",
        "AO3: micro – lower demand for houses, lower prices, builders' costs rise and supply falls; macro – lower consumption via wealth effect, lower AD and inflation",
        "AO4: fixed-rate mortgages delay effects; lower supply raises prices later; regional differences; risk of recession"], d=5),
    DR("C3-HOUSING-e", "poverty-inequality", "C3-HOUSING", "OR: Evaluate the microeconomic and macroeconomic effects of rising house prices on inequality and the economy.", 25,
       ["AO1: wealth and income inequality; wealth effect", "AO2: price to earnings 8.3; falling home ownership among young",
        "AO3: micro – owners gain, renters lose; labour immobility; macro – wealth effect raises C and AD; regional inequality",
        "AO4: intergenerational inequality; financial stability risks; depends on interest rates; policy responses"], d=5),
    DR("C3-RETAIL-a", "revenue-costs-profits", "C3-RETAIL", "With reference to Extract A, explain one economy of scale enjoyed by large online platforms.", 5,
       [M5, "Economies of scale: falling LRAC as output rises (1)", "e.g. technical (warehouse automation), marketing, network effects (1)", "Spread high fixed costs of IT over many sales (1)",
        "Application: online quarter of retail sales (1)", "Lower prices attract more customers (1)"], d=2),
    DR("C3-RETAIL-b", "monopoly-contestability", "C3-RETAIL", "With reference to Extract B, examine the possible costs to consumers and sellers of a dominant online marketplace.", 8,
       ["AO1: monopoly power; abuse of dominance; monopsony", "AO2: CMA investigation; data on sellers; few alternatives", "AO3: higher fees, self-preferencing, less choice; lower innovation",
        "AO4: convenience and low prices; network benefits; contestability"], d=3, msfigs=[dg.monopoly()]),
    DR("C3-RETAIL-c", "labour-market", "C3-RETAIL", "With reference to Extract C, discuss the effects of the shift to online retail on the labour market.", 12,
       ["AO1: derived demand; structural unemployment; geographical immobility", "AO2: 3 million retail jobs; warehouses in different places",
        "AO3: fall in demand for shop workers, rise for warehouse workers; mismatch", "AO4: retraining; wage effects; automation of warehouses"], d=3),
    DR("C3-RETAIL-d", "govt-intervention-firms", "C3-RETAIL", "EITHER: Evaluate the microeconomic and macroeconomic effects of stronger competition policy towards large online platforms.", 25,
       ["AO1: CMA powers; regulation; contestability", "AO2: investigation of a leading marketplace",
        "AO3: micro – lower prices and fees, more choice, innovation; macro – productivity, investment, inflation lower", "AO4: regulatory capture; asymmetric information; platforms may leave; economies of scale lost"], d=5),
    DR("C3-RETAIL-e", "role-of-state", "C3-RETAIL", "OR: Evaluate the microeconomic and macroeconomic effects of introducing a tax on online sales.", 25,
       ["AO1: indirect tax; incidence; fiscal policy", "AO2: council calls for tax; business rates",
        "AO3: micro – higher online prices, shift back to shops; macro – tax revenue, possible lower consumption and inflation effects", "AO4: incidence on consumers; tax avoidance; may slow productivity; fairness"], d=5),
]
