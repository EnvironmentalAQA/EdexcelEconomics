"""A* deep dives for Edexcel A-level Economics A (9EC0): diagrams drawn and explained step by step, and an annotated 25-mark essay."""
from _svg import *

OX, OY = 100, 340


def ax(xl="Quantity", yl="Price"):
    return line(OX, OY, 720, OY, "ink", 2) + line(OX, OY, OX, 30, "ink", 2) + text(715, OY + 20, xl, 13, "end", cls="mu") + text(OX + 10, 30, yl, 13, "start", cls="mu")


def L(x1, y1, x2, y2, col, lab, w=3, **a):
    return g(line(x1, y1, x2, y2, col, w, arrow=False), text(x2 + 6, y2, lab, 14, "start", weight="700", fill=C.get(col, col)), **a)


def guide(x, y, px="", qx="", col="grey", **a):
    return g(line(OX, y, x, y, col, 1.5, arrow=False, dash="5 4"), line(x, y, x, OY, col, 1.5, arrow=False, dash="5 4"),
             text(OX - 8, y, px, 13, "end", weight="700"), text(x, OY + 18, qx, 13, weight="700"), **a)


K = 240 / 440
# ---------------------------------------------------------------- demand shift
DS = svg(820, 380, ax(),
    L(180, 320, 620, 80, "blue", "S"), L(180, 80, 620, 320, "red", "D₁"),
    g(L(300, 80, 740, 320, "red", "D₂"), line(560, 280, 650, 280, "red", 2), s="2"),
    guide(400, 200, "P₁", "Q₁", only="1 2 3"),
    g(line(OX, 200, 520, 200, "grey", 1.5, arrow=False, dash="5 4"), line(520, 200, 520, OY, "grey", 1.5, arrow=False, dash="5 4"),
      text(520, OY + 18, "Qd", 13, weight="700"),
      line(400, 215, 520, 215, "purple", 2.5, both=True), text(460, 232, "excess demand", 12, weight="700", fill=C["purple"]), only="3"),
    g(line(400, 200, 455, 170, "blue", 2.5), line(520, 200, 465, 170, "red", 2.5), text(560, 150, "price rises: extension of supply,|contraction of demand", 12, weight="700"), only="4"),
    guide(460, 167, "P₂", "Q₂", "green", s="5"), g(guide(400, 200, "P₁", "Q₁"), only="5"),
)
DS_CAPS = [
    "The market starts in equilibrium at P₁, Q₁ where demand equals supply.",
    "A <b>non-price factor</b> changes, e.g. higher incomes (for a normal good), so demand <b>shifts right</b> from D₁ to D₂.",
    "At the old price P₁, quantity demanded (Qd) now exceeds quantity supplied (Qs): <b>excess demand</b> (a shortage).",
    "The price mechanism works: price rises. The <b>rationing</b> function reduces quantity demanded (contraction along D₂); the <b>signalling</b> and <b>incentive</b> functions encourage producers to supply more (extension along S).",
    "A new equilibrium is reached at the <b>higher price P₂ and quantity Q₂</b>. Note: the supply <b>curve</b> did not shift; only quantity supplied changed.",
]

# ---------------------------------------------------------------- indirect tax incidence
k = 260 / 480
TAX = svg(820, 380, ax(),
    L(160, 70, 640, 330, "red", "D"), L(160, 330, 640, 70, "blue", "S"),
    g(L(160, 250, 640 - 80 / k, 70 - 0, "purple", "S + tax"), s="2"),
    guide(400, 200, "P₁", "Q₁", only="1 2"),
    g(f'<rect x="{OX}" y="160" width="{326 - OX}" height="40" fill="{C["red"]}" fill-opacity=".3"/>', text(210, 180, "consumer burden", 12, weight="700"), s=3),
    g(f'<rect x="{OX}" y="200" width="{326 - OX}" height="40" fill="{C["blue"]}" fill-opacity=".3"/>', text(210, 220, "producer burden", 12, weight="700"), s=3),
    g('<polygon points="326,160 326,240 400,200" fill="#7c3aed" fill-opacity=".45"/>', text(470, 210, "deadweight loss", 12, "start", weight="700", fill=C["purple"]),
      line(465, 208, 380, 202, "purple", 1.5), s=4),
    g(guide(326, 160, "P₂", "Q₂"), line(OX, 240, 326, 240, "grey", 1.5, arrow=False, dash="5 4"), text(OX - 8, 240, "P₂ − t", 13, "end", weight="700"),
      line(OX, 200, 400, 200, "grey", 1, arrow=False, dash="2 4"), text(OX - 8, 200, "P₁", 13, "end", weight="700"), s=3),
)
TAX_CAPS = [
    "Before the tax, equilibrium is at P₁, Q₁.",
    "A <b>specific (per-unit) indirect tax</b> raises firms' costs, so supply shifts <b>vertically up by the amount of the tax</b> to S + tax (a parallel shift).",
    "The new equilibrium is Q₂. Consumers pay P₂; producers keep P₂ minus the tax. Tax revenue is the whole shaded rectangle: the red part is paid by consumers, the blue part by producers. "
    "Here demand and supply have similar elasticities, so the burden is shared about equally.",
    "The <b>deadweight welfare loss</b> is the triangle of consumer and producer surplus lost on the units no longer traded (Q₂ to Q₁). The <b>more price-inelastic demand</b> is, the more of the burden falls on consumers and the smaller the fall in quantity.",
]

# ---------------------------------------------------------------- negative production externality
EXT = svg(820, 380, ax(),
    L(160, 70, 640, 330, "red", "D = MPB = MSB"), L(160, 330, 640, 70, "blue", "S = MPC"), L(160, 300, 560, 40, "purple", "MSC"),
    guide(400, 200, "P₁", "Q₁"), guide(353, 175, "P*", "Q*", "green"),
    '<polygon points="353,175 400,144 400,200" fill="#7c3aed" fill-opacity=".45"/>',
    text(480, 150, "welfare loss", 13, "start", weight="700", fill=C["purple"]), line(475, 152, 395, 170, "purple", 1.5),
    line(430, 182, 430, 125, "orange", 2, both=True), text(438, 112, "external cost", 12, "start", weight="700", fill=C["orange"]),
)

# ---------------------------------------------------------------- monopoly
MC = [(150, 250), (210, 290), (260, 300), (330, 278), (360, 232), (400, 170), (440, 90)]
ACp = [(180, 150), (260, 205), (320, 228), (360, 232), (400, 228), (470, 205), (560, 160)]
MON = svg(820, 380, ax("Quantity", "Costs / revenue"),
    L(120, 60, 640, 330, "red", "AR = D"), L(120, 60, 380, 330, "orange", "MR"),
    g(path(smooth(MC), "blue", 3), text(446, 84, "MC", 14, "start", weight="700", fill=C["blue"])),
    g(path(smooth(ACp), "purple", 3), text(566, 156, "AC", 14, "start", weight="700", fill=C["purple"])),
    circle(330, 278, 6, "ink", fo=1), text(342, 296, "MC = MR", 12, "start", weight="700"),
    line(330, 278, 330, 169, "grey", 1.5, arrow=False, dash="5 4"),
    guide(330, 169, "P", "Q (profit max)"),
    line(OX, 229, 330, 229, "grey", 1.5, arrow=False, dash="5 4"), text(OX - 8, 229, "AC", 13, "end", weight="700"),
    f'<rect x="{OX}" y="169" width="{330 - OX}" height="60" fill="#22a06b" fill-opacity=".3"/>', text(215, 199, "supernormal profit", 13, weight="700", fill=C["green"]),
)

DEEP = [
    dict(topic="demand-supply", title="The price mechanism in one moving diagram",
         intro="Full-marks diagram answers <b>label everything</b> (axes, curves, equilibria) and <b>explain the adjustment</b> using the functions of price.",
         blocks=[
             ("anim", "An increase in demand", DS, DS_CAPS),
             ("tip", "Distinguish <b>shift</b> (a non-price determinant changes: the whole curve moves) from <b>extension/contraction</b> (a movement along the curve caused by a price change). Examiners penalise “supply increases” when only quantity supplied increased."),
             ("model", "Using a supply and demand diagram, explain the likely effect on the market for beef of a fall in the price of chicken. [5]", 5, [
                 "Chicken is a substitute for beef.",
                 "A fall in the price of chicken causes demand for beef to shift left (D₁ to D₂).",
                 "At the original price there is excess supply of beef.",
                 "Price falls, causing an extension of demand and a contraction of supply.",
                 "New equilibrium at a lower price and lower quantity (diagram correctly labelled with P₁, P₂, Q₁, Q₂).",
             ]),
             ("pitfalls", ["Unlabelled diagrams or missing axes.", "Shifting supply when the change affects only demand.", "Not explaining the adjustment process (just stating the result)."]),
         ]),
    dict(topic="taxes-subsidies-behaviour", title="Indirect taxes: incidence and welfare",
         intro="The A* point is <b>incidence depends on elasticity</b>: whoever is less able to respond to price pays more of the tax.",
         blocks=[
             ("anim", "A specific indirect tax", TAX, TAX_CAPS),
             ("table", ["", "Ad valorem tax", "Specific tax"], [
                 ["Definition", "A percentage of price (e.g. VAT 20%)", "A fixed amount per unit (e.g. fuel duty per litre)"],
                 ["Supply shift", "Pivots: gap widens at higher prices", "Parallel shift up by the tax"],
             ]),
             ("model", "Evaluate the use of an indirect tax to reduce consumption of sugary drinks. [8 marks, KAA + evaluation]", 4, [
                 "A tax raises costs; supply shifts left/up, price rises and quantity falls, moving output towards the social optimum and internalising the externality.",
                 "Revenue can be hypothecated (e.g. for school sport), further reducing external costs.",
                 "<b>Evaluation:</b> demand for sugary drinks may be price-inelastic (habit, few close substitutes), so quantity falls little while consumers bear most of the burden.",
                 "<b>Evaluation:</b> the tax is regressive, taking a larger share of income from poorer households; firms may reformulate (as with the UK Soft Drinks Industry Levy, which cut sugar content), so the outcome depends on how firms respond.",
             ]),
             ("pitfalls", ["Drawing a pivot for a specific tax.", "Mislabelling which prices consumers and producers receive.", "Ignoring elasticity in evaluation."]),
         ]),
    dict(topic="market-failure", title="Negative externalities: the welfare-loss triangle",
         intro="Draw the triangle in the right place: it lies <b>between MSC and MSB, from the social optimum to the market output</b>, pointing towards the optimum.",
         blocks=[
             ("fig", EXT, "A negative production externality: the free market produces Q₁ at P₁, more than the social optimum Q* at P*, because firms ignore external costs."),
             ("steps", [
                 ("Private vs social", "MSC = MPC + external cost. The vertical gap between MSC and MPC is the external cost per unit."),
                 ("Market outcome", "Firms produce where MPC = MPB (Q₁): too much, at too low a price."),
                 ("Social optimum", "Where MSC = MSB (Q*). Each unit between Q* and Q₁ has MSC > MSB, so society loses welfare: the triangle."),
                 ("Fixes", "A tax equal to the marginal external cost at Q* (Pigouvian), regulation, tradable permits, property rights. Each has evaluation points: information failure in setting the tax, enforcement costs, government failure."),
             ]),
             ("pitfalls", ["Putting the triangle on the wrong side of Q*.", "Labelling D as MSB when there is a consumption externality.", "Forgetting that MSC is above MPC, not below."]),
         ]),
    dict(topic="monopoly-contestability", title="Monopoly: the full diagram",
         intro="Every monopoly answer starts from <b>profit maximisation at MC = MR</b>, then reads price from AR and cost from AC.",
         blocks=[
             ("fig", MON, "A profit-maximising monopolist earns supernormal profit (green) because AR > AC at the profit-maximising output."),
             ("steps", [
                 ("Output", "Produce where MC = MR (MC cutting MR from below)."),
                 ("Price", "Go up from that quantity to the AR (demand) curve, then across to the price axis."),
                 ("Profit", "(AR − AC) × Q: the rectangle between P and AC up to Q."),
                 ("Inefficiency", "P > MC, so allocatively inefficient; not at the minimum of AC, so productively inefficient. Possible dynamic efficiency if supernormal profit funds R&D."),
             ]),
             ("model", "Explain why a monopolist is allocatively inefficient. [4]", 4, [
                 "Allocative efficiency requires P = MC (price reflects the marginal cost of the last unit, the value consumers place on it equals its cost).",
                 "A monopolist maximises profit at MC = MR.",
                 "Because AR is above MR for a downward-sloping demand curve, price is above MC at that output.",
                 "So output is restricted and price is higher than in a competitive market, creating a deadweight welfare loss.",
             ]),
             ("pitfalls", ["Reading price from the MR curve.", "Drawing MC cutting AC away from AC's minimum.", "Saying monopolies are always bad without considering economies of scale, natural monopoly or contestability."]),
         ]),
]
