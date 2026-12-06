# Fima Premium, EECC al 31-03-2024 (Notas 2 y 3): saldo de cuenta a la vista por banco
# e intereses a cobrar por banco. Si los intereses se acreditan una vez por mes,
# intereses / saldo de cierre * 365/31 aproxima la TNA de marzo de cada banco.
# Sesgo conocido: el denominador es el saldo de cierre, no el promedio del mes.
# Números transcriptos a mano del PDF (Data/raw/cnv_eecc/63383/), en pesos.
import pathlib
import pandas as pd

RAIZ = pathlib.Path(__file__).resolve().parents[3]
OUT = RAIZ / "Code/output/tasa_vista"

saldo = {  # Nota 2, 31.03.2024
    "Galicia (REM)": 429_418_050_744, "BBVA": 269_365_000_000, "ICBC": 224_000_000_000,
    "Provincia": 280_000_000_000, "Santander (REM)": 173_000_000_000, "Nacion": 152_000_000_000,
    "Patagonia": 71_400_000_000, "Hipotecario": 49_000_000_000, "Industrial": 37_000_604_305,
    "Comafi": 35_000_000_000, "Credicoop": 20_000_000_000, "HSBC (REM)": 15_000_000_000,
    "Supervielle": 13_000_000_000, "CMF": 5_500_000_000, "Mariva (REM)": 5_900_000_000,
    "Cordoba (REM)": 5_000_000_000,
}
interes = {  # Nota 3, 31.03.2024
    "Galicia (REM)": 24_488_910_552, "BBVA": 20_772_606_771, "ICBC": 15_229_139_796,
    "Provincia": 18_196_442_144, "Santander (REM)": 11_832_777_599, "Nacion": 8_569_914_342,
    "Patagonia": 4_807_804_074, "Hipotecario": 3_390_754_910, "Industrial": 2_433_268_682,
    "Comafi": 2_826_696_977, "Credicoop": 1_224_675_793, "HSBC (REM)": 1_400_205_164,
    "Supervielle": 1_928_501_006, "CMF": 310_804_197, "Mariva (REM)": 333_134_203,
    "Cordoba (REM)": 493_828_767,
}
d = pd.DataFrame({"saldo": saldo, "intereses": interes})
d["tna_implicita"] = d.intereses / d.saldo * 365 / 31 * 100
d["participacion_vista"] = d.saldo / d.saldo.sum() * 100
d = d.sort_values("saldo", ascending=False)
d.round(1).to_csv(OUT / "fima_tna_implicita_mar2024.csv")
print(d.round(1).to_string())
print("TNA ponderada por saldo:", round((d.intereses.sum() / d.saldo.sum()) * 365 / 31 * 100, 1))
