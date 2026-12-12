import hashlib
import io
from datetime import datetime
from zoneinfo import ZoneInfo
from urllib.request import urlopen
import pandas as pd
import plotly.express as px
import streamlit as st

DATA_URL = 'https://raw.githubusercontent.com/eppnii-wq/muugiandmed-data/refs/heads/main/muugiandmed_capstone.csv'
VEERUD = ['Kuupäev','Piirkond','Tootekategooria','Müügisumma','Kasum','Allahindlus','Kliendisegment']
st.set_page_config(page_title='Müügiandmete juhtimispaneel', layout='wide')
st.title('Müügiandmete juhtimispaneel')
s = st.session_state

def laadi_andmed():
    with urlopen(DATA_URL, timeout=15) as response:
        raw = response.read()
    df = pd.read_csv(io.BytesIO(raw), encoding='utf-8-sig')
    df = df[VEERUD].copy()
    df['Kuupäev'] = pd.to_datetime(df['Kuupäev'], format='%Y-%m-%d', errors='raise')
    for c in ['Müügisumma','Kasum','Allahindlus']:
        df[c] = pd.to_numeric(df[c], errors='raise')
        if df[c].isin([float('inf'),float('-inf')]).any():
            raise ValueError(f'Vigane arv: {c}')
    if df.isna().any().any():
        raise ValueError('Andmetes on puuduvaid väärtusi.')
    return df, hashlib.sha256(raw).hexdigest()

def varskenda():
    try:
        df, digest = laadi_andmed()
        changed = digest != s.get('rasi')
        s.update(andmed=df, rasi=digest, viga=None, aeg=datetime.now(ZoneInfo('Europe/Tallinn')))
        return changed
    except Exception as exc:
        s.viga = str(exc)
        return False

if st.sidebar.button('Värskenda kohe') or 'andmed' not in s:
    varskenda()

@st.fragment(run_every='15s')
def kontroll():
    if varskenda():
        st.rerun()
    if s.get('viga'):
        st.error(('Andmed on aegunud: ' if 'andmed' in s else 'Laadimine ebaõnnestus: ') + s.viga)
    if 'andmed' in s:
        st.caption(f"Viimane edukas allikapäring: {s.aeg:%d.%m.%Y %H:%M:%S} (Eesti aeg) | Laaditud ridu: {len(s.andmed)}")

kontroll()
if 'andmed' not in s:
    st.stop()
df = s.andmed
st.sidebar.header('Filtrid')
piirkonnad = sorted(df['Piirkond'].unique().tolist())
kategooriad = sorted(df['Tootekategooria'].unique().tolist())
lo = df['Kuupäev'].min().date() if not df.empty else None
hi = df['Kuupäev'].max().date() if not df.empty else None

def reset():
    s.val_p = piirkonnad.copy()
    s.val_k = kategooriad.copy()
    s.kogu = True
    s.vahemik = (lo, hi) if lo else ()
    for k in ['widget_p','widget_k','widget_kogu','widget_aeg']:
        s.pop(k, None)

if 'val_p' not in s:
    reset()
st.sidebar.button('Lähtesta filtrid', on_click=reset)

def multi(label, options, saved, widget):
    s[saved] = [v for v in s[saved] if v in options]
    s[widget] = s[saved]
    def save():
        s[saved] = list(s[widget])
    return st.sidebar.multiselect(label, options, key=widget, on_change=save)

p = multi('Piirkond', piirkonnad, 'val_p', 'widget_p')
k = multi('Tootekategooria', kategooriad, 'val_k', 'widget_k')
s.widget_kogu = s.kogu
kogu = st.sidebar.checkbox('Kogu periood', key='widget_kogu', on_change=lambda: s.update(kogu=s.widget_kogu))
valid = True
if kogu:
    dates = (lo, hi) if lo else ()
elif lo:
    # Säilitame kasutaja vahemiku ka siis, kui andmete piirid muutuvad.
    old = s.vahemik
    bounds = [lo, hi, *old]
    s.widget_aeg = old
    dates = st.sidebar.date_input('Ajavahemik', min_value=min(bounds), max_value=max(bounds), key='widget_aeg', on_change=lambda: s.update(vahemik=tuple(s.widget_aeg)))
    valid = len(dates) == 2
else:
    dates = ()
if not valid:
    st.warning('Palun vali algus- ja lõppkuupäev.')
f = df.iloc[0:0].copy()
if valid and len(dates) == 2:
    f = df[df['Piirkond'].isin(p) & df['Tootekategooria'].isin(k) & df['Kuupäev'].dt.date.between(*dates)].copy()
st.caption(f'Valitud müügikirjeid: {len(f)} / {len(df)}')
if f.empty and valid:
    st.warning('Valitud filtritele vastavaid kirjeid ei leitud.')

def arv(x):
    return f'{x:,.2f}'.replace(',', ' ').replace('.', ',')

muuk = f['Müügisumma'].sum()
kasum = f['Kasum'].sum()
a,b,c = st.columns(3)
a.metric('Müügisumma kokku', arv(muuk))
b.metric('Kasum kokku', arv(kasum))
c.metric('Kasumimarginaal', arv(100*kasum/muuk)+'%' if muuk != 0 else 'Ei saa arvutada')
if not f.empty:
    monthly = f.groupby(pd.Grouper(key='Kuupäev',freq='MS'))['Müügisumma'].sum().reset_index().sort_values('Kuupäev')
    fig1 = px.line(monthly,x='Kuupäev',y='Müügisumma',markers=True,title='Müügisumma kuude kaupa',labels={'Kuupäev':'Kuu'})
    fig1.update_traces(hovertemplate='Kuu: %{x|%m.%Y}<br>Müügisumma: %{y:.2f}<extra></extra>')
    fig2 = px.scatter(f,x='Müügisumma',y='Kasum',color='Tootekategooria',hover_data={'Piirkond':True,'Kliendisegment':True,'Allahindlus':':.1%'},title='Müügisumma ja kasumi seos')
    fig2.add_hline(y=0,line_dash='dash',line_color='red',annotation_text='Kasumi nulljoon')
    groups = f.groupby('Tootekategooria')['Müügisumma'].sum().reset_index().sort_values('Müügisumma',ascending=False)
    fig3 = px.bar(groups,x='Tootekategooria',y='Müügisumma',title='Müügisumma tootekategooriate kaupa')
    fig3.update_xaxes(categoryorder='array',categoryarray=groups['Tootekategooria'].tolist())
    for fig in [fig1,fig2,fig3]:
        st.plotly_chart(fig,use_container_width=True,config={'displaylogo':False,'scrollZoom':True})
else:
    st.info('Graafikute kuvamiseks on vaja sobivaid müügikirjeid.')
with st.sidebar.expander("Tehniline info"):
    st.write("Streamlit:", st.__version__)
    st.write("Pandas:", pd.__version__)

    import plotly
    st.write("Plotly:", plotly.__version__)
    import plotly

with st.sidebar.expander("Tehniline info"):
    st.write("Streamlit:", st.__version__)
    st.write("Pandas:", pd.__version__)
    st.write("Plotly:", plotly.__version__)
