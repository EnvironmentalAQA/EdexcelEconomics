"""Old-specification papers that still test the current 9EC0 content.

The legacy Edexcel GCE Economics (examined to 2017) had four units: 6EC01 Competitive markets – how they work and why they fail,
6EC02 Managing the economy, 6EC03 Business economics and economic efficiency, 6EC04 The global economy.  Pearson no longer hosts
the question papers; these copies come from the StudyMind past-paper page (Google Drive links), June 2014–2016.
Each question is matched to the current 9EC0 topics and kept only if most of its marks fit them.
"""
BOARD = "Edexcel"
SPEC = "9EC0"
OLD_SPEC = "Edexcel GCE Economics (to 2017)"
LAYOUT = "edexcel"
SOURCES = [
    ("url", "https://drive.google.com/uc?export=download&id=1-176cCck2aHQt5pEXoA8BegiKFuzPxDy", "6EC01", "QP", "JUN16"),
    ("url", "https://drive.google.com/uc?export=download&id=1Ej7zNnLwTbyKuyHTqwdQTvUVS0hSEUuG", "6EC01", "MS", "JUN16"),
    ("url", "https://drive.google.com/uc?export=download&id=1_ug8bYlsPKuWEsIGzaP8oi9KFP5ZChVQ", "6EC02", "QP", "JUN16"),
    ("url", "https://drive.google.com/uc?export=download&id=116r19xXkVXzFlk7OkIPIdVVeicMX5DMe", "6EC02", "MS", "JUN16"),
    ("url", "https://drive.google.com/uc?export=download&id=1h8ntwI_ry8pWsqN6PqnM9gq03Ysf5rQx", "6EC03", "QP", "JUN16"),
    ("url", "https://drive.google.com/uc?export=download&id=1qjvrVnIfDUQ89np0emkW9voBgT93q1kx", "6EC03", "MS", "JUN16"),
    ("url", "https://drive.google.com/uc?export=download&id=13baFFtX-hTgahYEk5YX7FGrIoSBIsg6b", "6EC04", "QP", "JUN16"),
    ("url", "https://drive.google.com/uc?export=download&id=1GFwEJeq_goso9ePyw5qo0otzGheGOadN", "6EC04", "MS", "JUN16"),
    ("url", "https://drive.google.com/uc?export=download&id=1XbCmUXkU4qeHjsoH2fRihC_EcfaFdYjq", "6EC01", "QP", "JUN15"),
    ("url", "https://drive.google.com/uc?export=download&id=11AMHzu-OV8nZ2V2w50aH8XljbtVO1wBm", "6EC01", "MS", "JUN15"),
    ("url", "https://drive.google.com/uc?export=download&id=15sfFAXqBeKwhJRxK3vsC0i7oiDYelWk7", "6EC02", "QP", "JUN15"),
    ("url", "https://drive.google.com/uc?export=download&id=1bnSFl0nEhEsqN0QBZfnXTYZTz_dRSYbs", "6EC02", "MS", "JUN15"),
    ("url", "https://drive.google.com/uc?export=download&id=1zC9kC_0vNA7r8VIqvQxVkQt5G3EhALD6", "6EC04", "QP", "JUN15"),
    ("url", "https://drive.google.com/uc?export=download&id=1TvOavTGnFNdG5MZYNC9f0FjYd7VW-KoT", "6EC04", "MS", "JUN15"),
    ("url", "https://drive.google.com/uc?export=download&id=1CQKte6V8-eQL8zXYcy6N3l2lT9wzeKLO", "6EC01", "QP", "JUN14"),
    ("url", "https://drive.google.com/uc?export=download&id=1d3La7uiHxGK6N3iaLPw7DOqJICLJAUzx", "6EC01", "MS", "JUN14"),
    ("url", "https://drive.google.com/uc?export=download&id=1oIJGRK8c12p64ewfyq1DzOhl57xQgt6E", "6EC03", "QP", "JUN14"),
    ("url", "https://drive.google.com/uc?export=download&id=16DxsZINVhQnyyk8YqxnoYi4H6AiBQnPJ", "6EC03", "MS", "JUN14"),
    ("url", "https://drive.google.com/uc?export=download&id=1qUA8WbYpnyhPz2MI7RWySF6EqW0zK50a", "6EC04", "QP", "JUN14"),
    ("url", "https://drive.google.com/uc?export=download&id=1AmpONhl_ORouh2YRTr1hxYzpNgKpvi2f", "6EC04", "MS", "JUN14"),
]
UNITS = {
    "6EC01": "Unit 1 · Competitive markets – how they work and why they fail",
    "6EC02": "Unit 2 · Managing the economy",
    "6EC03": "Unit 3 · Business economics and economic efficiency",
    "6EC04": "Unit 4 · The global economy",
}
OFFSPEC = []
# Each old unit is matched only within the 9EC0 topics it fed
UNIT_TOPICS = {
    "6EC01": ["nature-of-economics", "demand-supply", "elasticities", "taxes-subsidies-behaviour", "market-failure", "government-intervention"],
    "6EC02": ["macro-performance", "aggregate-demand", "aggregate-supply", "national-income", "economic-growth", "macro-objectives", "macro-policies"],
    "6EC03": ["business-growth", "business-objectives", "revenue-costs-profits", "efficiency-perfect-competition", "oligopoly", "monopoly-contestability", "labour-market", "govt-intervention-firms"],
    "6EC04": ["globalisation-trade", "trading-blocs-protectionism", "bop-exchange-rates", "poverty-inequality", "development", "financial-sector", "role-of-state", "macro-policies"],
}
