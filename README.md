# Müügiandmete analüüs ja interaktiivne juhtimispaneel

## 1. Projekti eesmärk

Projekti eesmärk on analüüsida müügiandmeid ning luua interaktiivne juhtimispaneel, mis võimaldab jälgida müügitulemusi, kasumlikkust ja müügi ajalist muutumist.

Rakendus on loodud Pythonis, kasutades Pandase, Streamliti ja Plotly teeke.

## 2. Avaldatud rakendus

Juhtimispaneel on avaldatud Streamlit Community Cloudis.

https://epp-sales-dashboard.streamlit.app

## 3. Andmeallikas

Andmestik sisaldab 620 müügikirjet. Andmed asuvad eraldi GitHubi hoidlas.

Andmehoidla:
https://github.com/eppnii-wq/muugiandmed-data

CSV-faili Raw-URL:
https://raw.githubusercontent.com/eppnii-wq/muugiandmed-data/main/muugiandmed_capstone.csv

Rakendus loeb andmed otse veebiallikast. Kohalikku CSV-faili ei kasutata veebiallika tõrke korral automaatse asendusena.

## 4. Andmete ettevalmistamine

- CSV-faili importimine Pandase abil.
- Andmestiku struktuuri ja andmetüüpide kontrollimine.
- Puuduvate väärtuste kontrollimine.
- Kuupäevade teisendamine datetime-andmetüübiks.
- Müügi- ja kasuminäitajate arvutamine.
- Andmete ettevalmistamine visualiseerimiseks.

## 5. Peamised tulemusnäitajad (KPI)

Juhtimispaneel kuvab kolm tulemusnäitajat:

- Müügisumma kokku.
- Kasum kokku.
- Kaalutud kasumimarginaal protsentides.

Kasumimarginaal arvutatakse kogukasumi jagamisel kogumüügiga ja tulemuse korrutamisel sajaga. Kui kogumüük on null, on kasumimarginaal määramata.

### Algandmete kokkuvõte

| Näitaja | Väärtus |
|---|---:|
| Müügisumma kokku | 1 117 543,96 |
| Kasum kokku | 160 041,77 |
| Kasumimarginaal | 14,32% |
| Müügikirjete arv | 620 |

## 6. Visualiseeringud

Rakendus sisaldab kolme interaktiivset Plotly graafikut:

1. Joongraafik – müügisumma muutumine ajas.
2. Hajuvusdiagramm – müügisumma ja kasumi vaheline seos.
3. Tulpdiagramm – müügisummade võrdlus rühmade kaupa.

Graafikud võimaldavad andmeid interaktiivselt uurida.

## 7. Filtrid

Juhtimispaneeli külgribal saab andmeid filtreerida:

- Piirkonna järgi.
- Ajavahemiku järgi.
- Tootekategooria järgi.

Vaikimisi kuvatakse kogu andmestik. Ajavahemiku muutmiseks tuleb eemaldada linnuke valiku „Kogu periood” eest.

Sama filtri sees rakendatakse OR-loogikat ning erinevate filtrite vahel AND-loogikat.

Kõik KPI-d ja graafikud põhinevad samal filtreeritud andmestikul.

Nupp „Lähtesta filtrid” taastab algse vaate.

## 8. Andmete automaatne värskendamine

Rakendus kontrollib aktiivse kasutajaseansi ajal andmeallikat iga 15 sekundi järel.

Andmefaili muutuste tuvastamiseks kasutatakse faili sisu räsi ehk hash-väärtust. Muudatuse tuvastamisel värskendatakse juhtimispaneeli.

Andmeid saab värskendada ka käsitsi, vajutades nuppu „Värskenda kohe”.

Rakendus kuvab viimase eduka allikapäringu aja ja laaditud ridade arvu.

Andmeallika tõrke korral kuvatakse kasutajale vastav teavitus.

## 9. Kasutatud tehnoloogiad

- Python
- Streamlit 1.68.0
- Pandas 3.1.2
- Plotly 7.2.0
- GitHub
- Streamlit Community Cloud

## 10. Projekti failid

| Fail | Kirjeldus |
|---|---|
| app.py | Juhtimispaneeli põhikood |
| requirements.txt | Kasutatavate Python-teekide täpsed versioonid |
| README.md | Projekti dokumentatsioon |
| muugiandmed_capstone.csv | Algandmete koopia |

## 11. Rakenduse käivitamine kohalikus arvutis

Klooni GitHubi hoidla:

    git clone https://github.com/eppnii-wq/muugianaluus.git

Liigu projekti kausta:

    cd muugianaluus

Paigalda vajalikud teegid:

    pip install -r requirements.txt

Käivita rakendus:

    streamlit run app.py

Andmete laadimiseks on vajalik internetiühendus.

## 12. Testimine

Projekti käigus kontrolliti järgmisi funktsioone:

- Piirkonna, tootekategooria ja ajavahemiku filtrid.
- Mitme filtrivaliku samaaegne kasutamine.
- Filtrite lähtestamine.
- KPI-de arvutamine.
- Graafikute muutumine vastavalt filtritele.
- Tühjade filtrivalikute käsitlemine.
- Automaatne andmete vär
