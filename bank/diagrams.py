"""Standard economics diagrams for notes, questions and mark schemes (gen.model.D, coordinates 0-10).
Each function returns a D; `cap` sets the caption."""
from gen.model import D


def _line(a, b):
    return [a, b]


def _u(xmin, ymin, k, x0=0.8, x1=9.6, n=40, cap=9.6):
    """U-shaped cost curve y = ymin + k (x - xmin)^2, clipped at the top of the axes."""
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        y = ymin + k * (x - xmin) ** 2
        if y <= cap:
            pts.append((round(x, 3), round(y, 3)))
    return pts


def demand_shift(right=True, cap="Figure: an increase in demand"):
    d0, d1 = [(1, 9), (8, 2)], ([(2.5, 9.5), (9.5, 2.5)] if right else [(0.5, 7.5), (6.5, 1.5)])
    e1 = (6, 6) if right else (4, 4)
    return D("Quantity", "Price", [("S", [(1.5, 1.5), (9, 9)], "-"), ("D", d0, "-"), ("D1", d1, "--")],
             guides=[(5, 5), e1], xt={5: "Q", e1[0]: "Q1"}, yt={5: "P", e1[1]: "P1"},
             arrows=[((6.2, 3.8), (7.3, 4.6))] if right else [((6.4, 3.6), (5.4, 2.8))], caption=cap)


def supply_shift(left=True, cap="Figure: a decrease in supply"):
    s1 = [(1, 3), (7.5, 9.5)] if left else [(2.5, 0.5), (9.5, 7.5)]
    e1 = (4, 6) if left else (6, 4)
    return D("Quantity", "Price", [("D", [(1, 9), (9, 1)], "-"), ("S", [(1.5, 1.5), (9, 9)], "-"), ("S1", s1, "--")],
             guides=[(5, 5), e1], xt={5: "Q", e1[0]: "Q1"}, yt={5: "P", e1[1]: "P1"},
             arrows=[((7.2, 7.2), (6.0, 8.0))] if left else [((7.2, 7.2), (8.2, 6.4))], caption=cap)


def surplus(cap="Figure: consumer and producer surplus"):
    return D("Quantity", "Price", [("D", [(0.5, 9.5), (9, 1)], "-"), ("S", [(0.5, 1), (9, 9.5)], "-")],
             guides=[(4.75, 5.25)], xt={4.75: "Qe"}, yt={5.25: "Pe"},
             shade=[([(0, 9.95), (0, 5.25), (4.75, 5.25)], "CS"), ([(0, 0.55), (0, 5.25), (4.75, 5.25)], "PS")], caption=cap)


def ped_slopes(cap="Figure: price elastic (De) and price inelastic (Di) demand"):
    return D("Quantity", "Price", [("De", [(1, 6), (9, 4)], "-"), ("Di", [(4, 9.5), (6, 0.5)], "-")], guides=[(5, 5)], xt={5: "Q"}, yt={5: "P"}, caption=cap)


def pes_lines(cap="Figure: perfectly inelastic, unit elastic and perfectly elastic supply"):
    return D("Quantity", "Price", [("S (PES = 0)", [(3, 0.3), (3, 9.3)], "-"), ("S (PES = 1)", [(0.2, 0.2), (8, 8)], "-"), ("S (PES = ∞)", [(0.3, 6), (8.5, 6)], "--")], caption=cap)


def indirect_tax(cap="Figure: a specific indirect tax", inelastic=False):
    # S: y = x + 1; S+tax: y = x + 3; D: y = 10 - x, or y = 14.5 - 2x when inelastic
    if inelastic:
        return D("Quantity", "Price", [("D", [(2.5, 9.5), (7, 0.5)], "-"), ("S", [(0.5, 1.5), (8.5, 9.5)], "-"), ("S + tax", [(0.3, 3.3), (6.5, 9.5)], "--")],
                 guides=[(4.5, 5.5), (3.83, 6.83)], xt={3.83: "Q1", 4.5: "Qe"}, yt={4.83: "P2", 5.5: "Pe", 6.83: "P1"},
                 shade=[([(0, 6.83), (3.83, 6.83), (3.83, 5.5), (0, 5.5)], "consumer"), ([(0, 5.5), (3.83, 5.5), (3.83, 4.83), (0, 4.83)], "producer")], caption=cap)
    return D("Quantity", "Price", [("D", [(1, 9), (9, 1)], "-"), ("S", [(0.5, 1.5), (8.5, 9.5)], "-"), ("S + tax", [(0.3, 3.3), (6.5, 9.5)], "--")],
             guides=[(4.5, 5.5), (3.5, 6.5)], xt={3.5: "Q1", 4.5: "Qe"}, yt={4.5: "P2", 5.5: "Pe", 6.5: "P1"},
             shade=[([(0, 6.5), (3.5, 6.5), (3.5, 5.5), (0, 5.5)], "consumer"), ([(0, 5.5), (3.5, 5.5), (3.5, 4.5), (0, 4.5)], "producer")], caption=cap)


def subsidy(cap="Figure: a per-unit subsidy"):
    return D("Quantity", "Price", [("D", [(1, 9), (9, 1)], "-"), ("S", [(0.5, 2.5), (7.5, 9.5)], "-"), ("S + subsidy", [(0.5, 0.5), (9.5, 9.5)], "--")],
             guides=[(4, 6), (5, 5)], xt={4: "Qe", 5: "Q1"}, yt={5: "P1", 6: "Pe", 7: "P + s"},
             shade=[([(0, 7), (5, 7), (5, 5), (0, 5)], "subsidy")], caption=cap)


def max_price(cap="Figure: a maximum price set below equilibrium"):
    return D("Quantity", "Price", [("D", [(1, 9), (9, 1)], "-"), ("S", [(1, 1), (9, 9)], "-"), ("Pmax", [(0.2, 3.5), (8.8, 3.5)], "--")],
             guides=[(5, 5), (3.5, 3.5), (6.5, 3.5)], xt={3.5: "Qs", 5: "Qe", 6.5: "Qd"}, yt={5: "Pe"}, notes=[(5, 2.9, "shortage")], caption=cap)


def min_price(cap="Figure: a minimum price set above equilibrium"):
    return D("Quantity", "Price", [("D", [(1, 9), (9, 1)], "-"), ("S", [(1, 1), (9, 9)], "-"), ("Pmin", [(0.2, 6.5), (8.8, 6.5)], "--")],
             guides=[(5, 5), (3.5, 6.5), (6.5, 6.5)], xt={3.5: "Qd", 5: "Qe", 6.5: "Qs"}, yt={5: "Pe"}, notes=[(5, 7.1, "surplus")], caption=cap)


def neg_ext_production(cap="Figure: a negative production externality"):
    # MPC: y = x + 1 ; MSC: y = x + 3.5 ; MSB=MPB: y = 10 - x
    return D("Output", "Costs, benefits", [("MPB = MSB", [(1, 9), (9, 1)], "-"), ("MPC", [(0.5, 1.5), (8.5, 9.5)], "-"), ("MSC", [(0.3, 3.8), (6, 9.5)], "-")],
             guides=[(4.5, 5.5), (3.25, 6.75)], xt={3.25: "Q*", 4.5: "Qm"}, yt={5.5: "Pm", 6.75: "P*"},
             shade=[([(3.25, 6.75), (4.5, 8.0), (4.5, 5.5)], "")], notes=[(3.4, 9.1, "welfare loss")], arrows=[((3.6, 8.8), (4.05, 7.0))], caption=cap)


def pos_ext_consumption(cap="Figure: a positive consumption externality"):
    return D("Output", "Costs, benefits", [("MPC = MSC", [(0.5, 1.5), (8.5, 9.5)], "-"), ("MPB", [(1, 9), (8.5, 1.5)], "-"), ("MSB", [(2.5, 9.5), (9.5, 2.5)], "-")],
             guides=[(4.5, 5.5), (5.5, 6.5)], xt={4.5: "Qm", 5.5: "Q*"}, yt={5.5: "Pm", 6.5: "P*"},
             shade=[([(4.5, 5.5), (4.5, 7.5), (5.5, 6.5)], "")], notes=[(2.8, 6.0, "welfare loss")], arrows=[((3.85, 6.0), (4.7, 6.3))], caption=cap)


def ppf(cap="Figure: a production possibility frontier"):
    pts = [(0.3, 8.5), (2.5, 8.0), (4.5, 6.8), (6.0, 5.0), (7.2, 2.6), (7.8, 0.3)]
    out = [(0.3, 9.6), (2.9, 9.0), (5.1, 7.6), (6.8, 5.6), (8.1, 2.9), (8.8, 0.3)]
    return D("Capital goods", "Consumer goods", [("PPF", pts, "c"), ("PPF1", out, "c")], notes=[(3, 4, "A (inefficient)"), (8.4, 6.6, "B (unattainable)")],
             arrows=[((6.1, 5.1), (6.8, 5.7))], caption=cap)


def ad_as_shift(curve="AD", right=True, cap=None):
    """AD/SRAS diagram with a shift of AD or SRAS."""
    ad, sras = [(1, 9), (9, 1)], [(1, 1), (9, 9)]
    curves = [("AD", ad, "-"), ("SRAS", sras, "-")]
    if curve == "AD":
        curves.append(("AD1", [(2.5, 9.5), (9.5, 2.5)] if right else [(0.5, 7.5), (7.5, 0.5)], "--"))
        e1 = (6, 6) if right else (4, 4)
    else:
        curves.append(("SRAS1", [(1, 3), (7.5, 9.5)] if not right else [(2.5, 0.5), (9.5, 7.5)], "--"))
        e1 = (4, 6) if not right else (6, 4)
    return D("Real output (Y)", "Price level", curves, guides=[(5, 5), e1], xt={5: "Y", e1[0]: "Y1"}, yt={5: "P", e1[1]: "P1"},
             caption=cap or f"Figure: {'an increase' if right else 'a decrease'} in {curve}")


def lras_shift(keynesian=False, cap=None):
    if keynesian:
        k0 = [(0.5, 2.5), (4.5, 2.5), (5.5, 3.2), (6.4, 5.0), (6.8, 9.5)]
        k1 = [(0.5, 2.5), (6.0, 2.5), (7.0, 3.2), (7.9, 5.0), (8.3, 9.5)]
        return D("Real output (Y)", "Price level", [("LRAS", k0, "c"), ("LRAS1", k1, "c"), ("AD", [(1.5, 8.5), (8.5, 1.0)], "-")],
                 xt={6.8: "Yfe", 8.3: "Yfe1"}, arrows=[((6.5, 7), (7.9, 7))], caption=cap or "Figure: Keynesian LRAS shifting right")
    return D("Real output (Y)", "Price level", [("LRAS", [(5, 0.3), (5, 9.5)], "-"), ("LRAS1", [(7, 0.3), (7, 9.5)], "--"), ("AD", [(1.5, 9.5), (9.5, 1.5)], "-")],
             guides=[(5, 6), (7, 4)], xt={5: "Yfe", 7: "Yfe1"}, yt={6: "P", 4: "P1"}, arrows=[((5.2, 8.5), (6.8, 8.5))],
             caption=cap or "Figure: classical LRAS shifting right (potential growth)")


def output_gaps(cap="Figure: actual and trend growth – output gaps"):
    import math
    pts = [(x / 4, 2 + 0.7 * x / 4 + 1.3 * math.sin(x / 4 * 1.25)) for x in range(2, 39)]
    return D("Time", "Real GDP", [("actual", pts, "-"), ("trend", [(0.5, 2.35), (9.5, 8.65)], "--")],
             notes=[(1.4, 4.6, "positive gap"), (3.9, 2.9, "negative gap")], caption=cap)


def costs_sr(cap="Figure: short-run average and marginal cost"):
    # AVC = 2.6 + 0.13(x - 4.4)^2, AFC = 6/x; ATC and MC follow from them, so MC cuts both at their minimum points
    avc = lambda x: 2.6 + 0.13 * (x - 4.4) ** 2
    pts = lambda f, a, b: [(round(a + (b - a) * i / 40, 3), round(f(a + (b - a) * i / 40), 3)) for i in range(41)]
    return D("Output", "Costs", [("ATC", pts(lambda x: avc(x) + 6 / x, 1.1, 9.4), "-"), ("MC", pts(lambda x: avc(x) + 0.26 * x * (x - 4.4), 1.1, 7.2), "-"),
                                 ("AVC", pts(avc, 1.1, 9.4), "--")], caption=cap)


def lrac(cap="Figure: long-run average cost – economies and diseconomies of scale"):
    return D("Output", "Average cost", [("LRAC", _u(5, 3.5, 0.17, x0=0.6, x1=9.6), "-")], guides=[(5, 3.5)], xt={5: "MES"},
             notes=[(2.2, 2.9, "economies"), (8, 2.9, "diseconomies")], caption=cap)


def perfect_comp(cap="Figure: a perfectly competitive firm in long-run equilibrium"):
    return D("Output", "Costs, revenue", [("AC", _u(5, 4.5, 0.25), "-"), ("MC", [(2, 4.8), (3, 3.6), (4, 3.6), (5, 4.5), (6, 6.0), (7, 8.0), (7.7, 9.6)], "c"),
                                          ("AR = MR", [(0.4, 4.5), (9.3, 4.5)], "--")], guides=[(5, 4.5)], xt={5: "Qe"}, yt={4.5: "P"}, caption=cap)


def monopoly(cap="Figure: a profit-maximising monopolist"):
    # AR: y = 9 - 0.8x ; MR: y = 9 - 1.6x ; MC rising
    ar = [(0.3, 8.76), (10, 1.0)]
    mr = [(0.3, 8.52), (5.6, 0.04)]
    ac = _u(4.6, 3.6, 0.23)
    mc = [(1.0, 3.6), (2.0, 2.6), (3.0, 2.5), (3.75, 3.0), (4.6, 3.6), (5.5, 4.7), (6.5, 6.4), (7.4, 8.6)]
    return D("Output", "Costs, revenue", [("AR = D", ar, "-"), ("MR", mr, "-"), ("MC", mc, "c"), ("AC", ac, "-")],
             guides=[(3.75, 6.0), (3.75, 3.77)], xt={3.75: "Qm"}, yt={6.0: "Pm", 3.77: "AC"},
             shade=[([(0, 6.0), (3.75, 6.0), (3.75, 3.77), (0, 3.77)], "supernormal profit")], caption=cap)


def monopolistic_lr(cap="Figure: monopolistic competition in the long run (normal profit)"):
    ar = [(0.5, 8.0), (9.5, 2.6)]
    mr = [(0.5, 7.7), (6.5, 0.5)]
    # AC is tangent to AR at Q = 4 (both 5.9, slope -0.6), so MC = d(Q x AC)/dQ cuts MR there and cuts AC at its minimum
    ac = _u(5.8, 5.36, 1 / 6)
    mc = [(x / 4, round(5.36 + (x / 4 - 5.8) ** 2 / 6 + x / 4 * (x / 4 - 5.8) / 3, 3)) for x in range(6, 30)]
    return D("Output", "Costs, revenue", [("AR", ar, "-"), ("MR", mr, "-"), ("MC", mc, "-"), ("AC", ac, "-")], guides=[(4.0, 5.9)], xt={4.0: "Q"}, yt={5.9: "P = AC"}, caption=cap)


def kinked_demand(cap="Figure: the kinked demand curve"):
    return D("Output", "Price", [("D (elastic)", [(0.5, 7.2), (5, 6)], "-"), ("D (inelastic)", [(5, 6), (9.5, 2.4)], "-"),
                                 ("MR", [(0.5, 7.07), (5, 4.67)], "-"), ("", [(5, 2), (6.1, 0.24)], "-"), ("MC", [(2, 2.5), (5, 4.2), (7.5, 7.5)], "c")],
             guides=[(5, 6)], xt={5: "Q"}, yt={6: "P"}, notes=[(6.0, 3.2, "gap in MR")], caption=cap)


def price_discrimination(cap="Figure: third-degree price discrimination"):
    return D("Output", "Price", [("D (inelastic)", [(0.5, 9.2), (3.5, 3.2)], "-"), ("D (elastic)", [(5.2, 6.0), (9.8, 3.6)], "-"),
                                 ("MC", [(0.5, 2.5), (9.6, 2.5)], "--")], notes=[(3.3, 8.5, "market A: high price"), (7.6, 6.2, "market B: low price")], caption=cap)


def monopsony(cap="Figure: a monopsony employer in the labour market"):
    return D("Quantity of labour", "Wage", [("MCL", [(1, 2.69), (5.9, 9.42)], "-"), ("ACL = S", [(1, 2), (9, 7.5)], "-"), ("MRP = D", [(1, 9), (9, 1.5)], "-")],
             guides=[(3.73, 3.88), (3.73, 6.44), (5.31, 4.96)], xt={3.73: "Qm", 5.31: "Qc"}, yt={3.88: "Wm", 4.96: "Wc", 6.44: "MRP"}, caption=cap)


def labour_market(cap="Figure: wage determination in a competitive labour market"):
    return D("Quantity of labour", "Wage rate", [("D = MRP", [(1, 9), (9, 1)], "-"), ("S", [(1, 1.5), (9, 8.5)], "-")], guides=[(5, 5)],
             xt={5: "Qe"}, yt={5: "We"}, caption=cap)


def min_wage(cap="Figure: a national minimum wage above the market wage"):
    return D("Quantity of labour", "Wage rate", [("D", [(1, 9), (9, 1)], "-"), ("S", [(1, 1), (9, 9)], "-"), ("NMW", [(0.3, 6.5), (8.8, 6.5)], "--")],
             guides=[(5, 5), (3.5, 6.5), (6.5, 6.5)], xt={3.5: "Qd", 5: "Qe", 6.5: "Qs"}, yt={5: "We"}, notes=[(5, 7.1, "unemployment")], caption=cap)


def tariff(cap="Figure: the effect of a tariff"):
    return D("Quantity", "Price", [("D", [(0.5, 9.5), (9.5, 0.5)], "-"), ("S domestic", [(0.5, 0.5), (9.5, 9.5)], "-"),
                                   ("Pw", [(0.2, 2.5), (9.6, 2.5)], "--"), ("Pw + t", [(0.2, 3.8), (9.6, 3.8)], "--")],
             guides=[(2.5, 2.5), (3.8, 3.8), (6.2, 3.8), (7.5, 2.5)], xt={2.5: "Q1", 3.8: "Q3", 6.2: "Q4", 7.5: "Q2"},
             shade=[([(3.8, 3.8), (6.2, 3.8), (6.2, 2.5), (3.8, 2.5)], "tariff revenue")], caption=cap)


def currency(cap="Figure: an appreciation of the pound"):
    return D("Quantity of £", "Price of £ ($)", [("S£", [(1, 1), (9, 9)], "-"), ("D£", [(1, 9), (9, 1)], "-"), ("D£1", [(2.5, 9.5), (9.5, 2.5)], "--")],
             guides=[(5, 5), (6, 6)], xt={5: "Q", 6: "Q1"}, yt={5: "$1.25", 6: "$1.35"}, caption=cap)


def j_curve(cap="Figure: the J-curve after a depreciation"):
    import math
    # on the starting balance until the depreciation at t = 1.5, then a dip and a recovery above it from t = 5.7
    f = lambda t: 5 - 2.4 * math.sin(math.pi * (t - 1.5) / 4.2) if t < 5.7 else 5 + 3 * (1 - math.exp(-0.6 * (t - 5.7)))
    pts = [(0.3, 5)] + [(1.5 + i / 10, round(f(1.5 + i / 10), 3)) for i in range(81)]
    return D("Time", "Current account balance", [("", pts, "-"), ("", [(0.3, 5), (9.6, 5)], "--")], notes=[(1.6, 5.6, "depreciation")], caption=cap)


def lorenz(cap="Figure: the Lorenz curve (Gini = A / (A + B))"):
    return D("Cumulative % of population", "Cumulative % of income", [("line of equality", [(0, 0), (9.5, 9.5)], "--"),
             ("", [(0, 0), (3, 1.0), (5, 2.4), (7, 4.5), (8.5, 6.8), (9.5, 9.5)], "c")], notes=[(5.3, 3.9, "A"), (7.4, 2.2, "B"), (4.6, 0.7, "Lorenz curve")], caption=cap)


def phillips(cap="Figure: the short-run Phillips curve"):
    return D("Unemployment (%)", "Inflation (%)", [("SRPC", [(1.2, 9.4), (2, 6.2), (3, 4.2), (4.5, 2.6), (6.5, 1.5), (9.3, 0.8)], "c")],
             guides=[(3, 4.2)], caption=cap)


def laffer(cap="Figure: the Laffer curve"):
    return D("Tax rate (%)", "Tax revenue", [("", [(0, 0), (2, 4.6), (4, 7.6), (5.2, 8.2), (6.5, 7.6), (8.5, 4.4), (9.8, 0.3)], "c")], guides=[(5.2, 8.2)],
             xt={5.2: "t*", 9.8: "100"}, caption=cap)


def multiplier_circle(cap="Figure: injections and withdrawals in the circular flow"):
    return D("Real income (Y)", "Injections, withdrawals", [("W (S + T + M)", [(0.5, 0.5), (9, 9)], "-"), ("J (I + G + X)", [(0.3, 4.5), (9.5, 4.5)], "-"),
                                                           ("J1", [(0.3, 6.0), (9.5, 6.0)], "--")], guides=[(4.5, 4.5), (6, 6)], xt={4.5: "Y", 6: "Y1"}, caption=cap)


def game_matrix(cap="Payoff matrix (£m profit: Firm A, Firm B)"):
    return D("", "", [], notes=[(3, 8.5, "Firm B: high price"), (7, 8.5, "Firm B: low price"), (0.7, 6.5, "A high"), (0.7, 3, "A low"),
                                 (3, 6.5, "(10, 10)"), (7, 6.5, "(4, 14)"), (3, 3, "(14, 4)"), (7, 3, "(6, 6)")], caption=cap, size=(4.0, 2.6))


def reserve_ratio(cap=""):
    return None
