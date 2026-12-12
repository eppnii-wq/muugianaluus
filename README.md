# Müügiandmete juhtimispaneel

Python, pandas, Streamlit ja Plotly Express. Kolm filtrit, kolm KPI-d ja kolm interaktiivset graafikut.

## Andmeallikas

Tegelik andmeallikas on eraldi avaliku GitHubi andmehoidla `muugiandmed` haru `main` fail `muugiandmed_capstone.csv`. 

https://raw.githubusercontent.com/eppnii-wq/muugiandmed-data/refs/heads/main/muugiandmed_capstone.csv

Rakenduse hoidlas olev CSV-fail on algandmete koopia. Juhtimispaneel loeb värskeid andmeid eraldi andmehoidlast.

## Käivitamine

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Pärast edukat testimist kontrolli `python -m pip show streamlit pandas plotly` abil versioone ja asenda requirements.txt kolm rida vastavate täpsete versioonidega (`==`).

## Avaldamine

Loo eraldi GitHubi rakendushoidla ja laadi sinna neli projektifaili. Community Cloudis vali rakendushoidla, haru main ja app.py. Ava avaldatud link uues brauseriseansis.

## Värskendamine

Aktiivses seansis kontrollitakse allikat iga 15 sekundi järel ilma kešita. SHA-256 räsi muutus käivitab kogu vaate uuesti. Käsitsi saab kasutada nuppu „Värskenda kohe”. Kuvatakse viimane edukas päring ja ridade arv. Vea korral märgitakse viimased korrektsed andmed aegunuks. Kohalikku CSV-d ei kasutata varuallikana. GitHubi vahesalvestus võib muudatust viivitada; suletud brauseriga automaatkontroll ei tööta.

## Kontrollimine

- Kontrolli kolme KPI-d ja kolme graafikut kõigi filtritega.
- Tühjenda mitmikvalik: summad 0, marginaal määramata.
- Kontrolli poolikut ajavahemikku ja filtrite lähtestamist.
- Muuda andmehoidla CSV-d ning kontrolli automaatset ja käsitsi värskendamist, valikute säilimist ja kogu perioodi laienemist.
- Kontrolli võrgu- või vorminguvea teadet.

Valitud detailsus on kuu ja lisafilter tootekategooria. Rakenduse tegelik veebitest ja sõltuvuste fikseerimine on veel tegemata.
