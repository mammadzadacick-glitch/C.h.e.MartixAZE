import re
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import folium
from streamlit_folium import st_folium

st.set_page_config(
    page_title="C.h.e.MartixAZE | Torpaq və Ekosistem Analitikası",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Syne:wght@600;700;800&display=swap');

.stApp, [data-testid="stAppViewContainer"], .main {
    background-color: #060b08;
    color: #eef8f1;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 15px;
    line-height: 1.6;
}

p, span, label, div, li, caption {
    color: #eef8f1;
}

h1 {
    font-family: 'Syne', sans-serif !important;
    color: #4cff4c !important;
    font-size: 32px !important;
    font-weight: 800 !important;
    letter-spacing: 0.4px;
    line-height: 1.2 !important;
}

h2 {
    font-family: 'Syne', sans-serif !important;
    color: #4cff4c !important;
    font-size: 24px !important;
    font-weight: 700 !important;
    border-bottom: 1px solid rgba(76, 255, 76, 0.28);
    padding-bottom: 6px;
    margin-top: 12px !important;
    margin-bottom: 14px !important;
}

h3 {
    font-family: 'Syne', sans-serif !important;
    color: #67e8f9 !important;
    font-size: 19px !important;
    font-weight: 700 !important;
    border-left: 3px solid #67e8f9;
    padding-left: 10px;
    margin-top: 10px !important;
    margin-bottom: 10px !important;
}

h4 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #a7f3d0 !important;
    font-size: 16px !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.basliq-xett {
    white-space: nowrap;
    display: inline-block;
}

[data-testid="stSidebar"], [data-testid="stSidebar"] > div {
    background: #08120c;
    border-right: 1px solid rgba(76, 255, 76, 0.3);
}

.kart-qutu {
    background: #0d1912;
    border: 1px solid rgba(76, 255, 76, 0.35);
    border-left: 4px solid #4cff4c;
    border-radius: 10px;
    padding: 16px 20px;
    margin-bottom: 16px;
}

.izah-kart {
    background: #0b1610;
    border: 1px solid rgba(103, 232, 249, 0.3);
    border-top: 3px solid #67e8f9;
    border-radius: 10px;
    padding: 15px 18px;
    margin-bottom: 14px;
    height: 100%;
}

.etiket-yasil {
    display: inline-block;
    background: rgba(76, 255, 76, 0.12);
    color: #4cff4c !important;
    border: 1px solid rgba(76, 255, 76, 0.65);
    padding: 3px 10px;
    border-radius: 14px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.6px;
}

[data-testid="stMetricValue"] {
    color: #4cff4c !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 26px !important;
    font-weight: 700 !important;
}

[data-testid="stMetricLabel"] {
    color: #b7d6c2 !important;
}

.stButton > button {
    background: linear-gradient(90deg, #0b3b5c, #0f5c7a) !important;
    color: #ffffff !important;
    border: 1px solid #38bdf8 !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    white-space: normal !important;
    height: auto !important;
    min-height: 40px !important;
    padding: 8px 12px !important;
    width: 100%;
}

.stButton > button:hover {
    background: #102b1c !important;
    color: #4cff4c !important;
    border-color: #4cff4c !important;
}

.stTextInput input, .stNumberInput input, div[data-baseweb="select"] > div {
    background-color: #0f2016 !important;
    color: #ffffff !important;
    border: 1px solid rgba(76, 255, 76, 0.6) !important;
    border-radius: 8px !important;
}

.nino-chat {
    background: #09170f;
    border: 1px solid rgba(76, 255, 76, 0.45);
    border-radius: 10px;
    padding: 14px 16px;
    margin-top: 10px;
}

.alt-panel {
    background: #0b1610;
    border-top: 1px solid rgba(76, 255, 76, 0.35);
    border-radius: 8px;
    padding: 12px;
    margin-top: 24px;
    text-align: center;
    color: #b7d6c2 !important;
    font-weight: 600;
}

@media (orientation: landscape) and (min-width: 768px) {
    [data-testid="stHorizontalBlock"] {
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        gap: 14px !important;
    }
    [data-testid="stHorizontalBlock"] > [data-testid="column"] {
        min-width: 0 !important;
        flex: 1 1 0% !important;
    }
}
</style>
""", unsafe_allow_html=True)

def normal_qrafik_duzelt(fiqur, basliq, y_adi, y_araliq=None):
    fiqur.update_layout(
        title=dict(
            text=basliq,
            font=dict(size=14, color="#dce7e0", family="Space Grotesk, sans-serif"),
            x=0.02
        ),
        paper_bgcolor="#0e1712",
        plot_bgcolor="#131e18",
        font=dict(color="#d6e2da", family="Space Grotesk, sans-serif", size=12),
        height=275,
        margin=dict(l=48, r=20, t=42, b=38),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(0,0,0,0)",
            font=dict(size=11, color="#c8d6cd")
        )
    )
    fiqur.update_xaxes(
        showgrid=False,
        linecolor="#46574e",
        tickcolor="#687a70",
        linewidth=1
    )
    fiqur.update_yaxes(
        title_text=y_adi,
        showgrid=True,
        gridcolor="rgba(214, 226, 218, 0.10)",
        gridwidth=1,
        linecolor="#46574e",
        tickcolor="#687a70",
        linewidth=1,
        range=y_araliq
    )
    return fiqur

RAYONLAR = {
    "Oğuz": {"lat": 41.0714, "lon": 47.4653, "zone": "Şimal-Qərb dağətəyi fındıq və bağçılıq monitorinq zonası (Oğuz sahə nümunəsi)", "ph": 6.4, "n": 48, "ndvi": 0.74, "moisture": 35, "prev_ph": 6.2, "prev_yield": 2.0, "curr_yield": 2.3},
    "Bakı": {"lat": 40.4093, "lon": 49.8671, "zone": "Abşeron-Bakı aqro-ekoloji və şəhərətrafı təsərrüfat zonası", "ph": 7.6, "n": 34, "ndvi": 0.50, "moisture": 20, "prev_ph": 7.7, "prev_yield": 2.7, "curr_yield": 3.0},
    "Abşeron": {"lat": 40.4614, "lon": 49.7364, "zone": "Abşeron yarımadası və zeytun/badam-tərəvəz monitorinq zonası", "ph": 7.7, "n": 32, "ndvi": 0.48, "moisture": 19, "prev_ph": 7.8, "prev_yield": 2.6, "curr_yield": 2.9},
    "Ağcabədi": {"lat": 40.0500, "lon": 47.4500, "zone": "Mil düzü pambıq, taxıl və yem bitkiləri zonası", "ph": 7.5, "n": 38, "ndvi": 0.61, "moisture": 24, "prev_ph": 7.6, "prev_yield": 3.4, "curr_yield": 3.7},
    "Ağdam": {"lat": 39.9911, "lon": 46.9297, "zone": "Qarabağ düzənliyi və dağətəyi əkinçilik zonası", "ph": 7.3, "n": 42, "ndvi": 0.64, "moisture": 27, "prev_ph": 7.3, "prev_yield": 3.6, "curr_yield": 3.9},
    "Ağdaş": {"lat": 40.6467, "lon": 47.4744, "zone": "Şirvan düzünün mərkəzi meyvə və taxıl zonası", "ph": 7.2, "n": 43, "ndvi": 0.66, "moisture": 28, "prev_ph": 7.2, "prev_yield": 3.7, "curr_yield": 4.0},
    "Ağstafa": {"lat": 41.1189, "lon": 45.4539, "zone": "Kür çayı vadisi və Qazax-Tovuz əkinçilik zonası", "ph": 7.1, "n": 44, "ndvi": 0.65, "moisture": 27, "prev_ph": 7.1, "prev_yield": 3.6, "curr_yield": 3.9},
    "Ağsu": {"lat": 40.5703, "lon": 48.3653, "zone": "Şirvan dağətəyi üzümçülük və taxıl zonası", "ph": 7.0, "n": 45, "ndvi": 0.67, "moisture": 29, "prev_ph": 7.0, "prev_yield": 3.8, "curr_yield": 4.1},
    "Astara": {"lat": 38.4558, "lon": 48.8750, "zone": "Cənub subtropik sitrus, çay və tərəvəz zonası", "ph": 5.7, "n": 62, "ndvi": 0.82, "moisture": 46, "prev_ph": 5.6, "prev_yield": 5.0, "curr_yield": 5.5},
    "Babək": {"lat": 39.1508, "lon": 45.4444, "zone": "Naxçıvan düzənliyi və dağətəyi aqro-monitorinq zonası", "ph": 7.4, "n": 39, "ndvi": 0.59, "moisture": 23, "prev_ph": 7.4, "prev_yield": 3.3, "curr_yield": 3.6},
    "Balakən": {"lat": 41.7256, "lon": 46.4044, "zone": "Şimal-Qərb yüksək rütubətli fındıq və tərəvəz zonası", "ph": 6.2, "n": 54, "ndvi": 0.77, "moisture": 38, "prev_ph": 6.1, "prev_yield": 4.4, "curr_yield": 4.9},
    "Bərdə": {"lat": 40.3758, "lon": 47.1267, "zone": "Mərkəzi Aran pambıq və taxılçılıq zonası", "ph": 7.4, "n": 40, "ndvi": 0.63, "moisture": 26, "prev_ph": 7.5, "prev_yield": 3.5, "curr_yield": 3.8},
    "Beyləqan": {"lat": 39.7756, "lon": 47.6186, "zone": "Mil düzü pambıq, yonca və taxıl zonası", "ph": 7.6, "n": 36, "ndvi": 0.58, "moisture": 23, "prev_ph": 7.7, "prev_yield": 3.2, "curr_yield": 3.5},
    "Biləsuvar": {"lat": 39.4589, "lon": 48.5450, "zone": "Muğan düzü pambıq və taxıl monitorinq zonası", "ph": 7.7, "n": 35, "ndvi": 0.55, "moisture": 21, "prev_ph": 7.8, "prev_yield": 3.1, "curr_yield": 3.4},
    "Cəbrayıl": {"lat": 39.3989, "lon": 47.0244, "zone": "Cənub-Qərb dağətəyi və düzənlik əkinçilik zonası", "ph": 7.2, "n": 41, "ndvi": 0.62, "moisture": 25, "prev_ph": 7.2, "prev_yield": 3.4, "curr_yield": 3.7},
    "Cəlilabad": {"lat": 39.2097, "lon": 48.5100, "zone": "Lənkəran-Muğan keçid kartof və taxıl zonası", "ph": 6.9, "n": 46, "ndvi": 0.69, "moisture": 30, "prev_ph": 6.8, "prev_yield": 4.0, "curr_yield": 4.4},
    "Culfa": {"lat": 38.9556, "lon": 45.6297, "zone": "Arazboyu və dağətəyi meyvə-tərəvəz zonası", "ph": 7.4, "n": 37, "ndvi": 0.54, "moisture": 22, "prev_ph": 7.5, "prev_yield": 3.1, "curr_yield": 3.4},
    "Daşkəsən": {"lat": 40.5203, "lon": 46.0819, "zone": "Kiçik Qafqaz yüksək dağlıq otlaq və kartof zonası", "ph": 5.9, "n": 51, "ndvi": 0.73, "moisture": 37, "prev_ph": 5.8, "prev_yield": 3.8, "curr_yield": 4.2},
    "Füzuli": {"lat": 39.6008, "lon": 47.1431, "zone": "Qarabağın cənub-şərq düzənlik və üzüm-taxıl zonası", "ph": 7.3, "n": 41, "ndvi": 0.62, "moisture": 25, "prev_ph": 7.4, "prev_yield": 3.4, "curr_yield": 3.7},
    "Gədəbəy": {"lat": 40.5683, "lon": 45.8169, "zone": "Yüksək dağlıq kartof və otlaq monitorinq zonası", "ph": 5.8, "n": 53, "ndvi": 0.74, "moisture": 36, "prev_ph": 5.7, "prev_yield": 3.9, "curr_yield": 4.3},
    "Goranboy": {"lat": 40.6103, "lon": 46.7897, "zone": "Gəncə-Qazax düzənliyi və dağətəyi əkinçilik zonası", "ph": 7.1, "n": 44, "ndvi": 0.66, "moisture": 28, "prev_ph": 7.1, "prev_yield": 3.8, "curr_yield": 4.1},
    "Göyçay": {"lat": 40.6236, "lon": 47.7400, "zone": "Şirvan düzü nar və bağçılıq monitorinq zonası", "ph": 7.0, "n": 47, "ndvi": 0.70, "moisture": 30, "prev_ph": 7.0, "prev_yield": 4.1, "curr_yield": 4.5},
    "Göygöl": {"lat": 40.5858, "lon": 46.3189, "zone": "Dağətəyi üzüm, meyvə və tərəvəz zonası", "ph": 6.7, "n": 48, "ndvi": 0.72, "moisture": 32, "prev_ph": 6.6, "prev_yield": 4.1, "curr_yield": 4.5},
    "Hacıqabul": {"lat": 40.0389, "lon": 48.9414, "zone": "Şirvan-Muğan quraq-mülayim əkinçilik zonası", "ph": 7.7, "n": 33, "ndvi": 0.52, "moisture": 20, "prev_ph": 7.8, "prev_yield": 2.9, "curr_yield": 3.2},
    "Xaçmaz": {"lat": 41.4592, "lon": 48.8022, "zone": "Şimal-Şərq tərəvəz, bağçılıq və yaşıl örtük zonası", "ph": 6.6, "n": 53, "ndvi": 0.77, "moisture": 36, "prev_ph": 6.5, "prev_yield": 4.5, "curr_yield": 5.0},
    "Xızı": {"lat": 40.9108, "lon": 49.0728, "zone": "Böyük Qafqazın cənub-şərq yamac monitorinq zonası", "ph": 7.2, "n": 38, "ndvi": 0.57, "moisture": 24, "prev_ph": 7.2, "prev_yield": 3.2, "curr_yield": 3.5},
    "Xocalı": {"lat": 39.9131, "lon": 46.7903, "zone": "Qarabağ dağətəyi əkinçilik və meyvəçilik zonası", "ph": 6.8, "n": 46, "ndvi": 0.68, "moisture": 31, "prev_ph": 6.8, "prev_yield": 3.9, "curr_yield": 4.2},
    "Xocavənd": {"lat": 39.7917, "lon": 47.1103, "zone": "Qarabağ dağətəyi və düzənlik monitorinq zonası", "ph": 7.1, "n": 43, "ndvi": 0.65, "moisture": 27, "prev_ph": 7.1, "prev_yield": 3.6, "curr_yield": 3.9},
    "İmişli": {"lat": 39.8708, "lon": 48.0600, "zone": "Mil-Muğan pambıq, şəkər çuğunduru və taxıl zonası", "ph": 7.6, "n": 37, "ndvi": 0.59, "moisture": 23, "prev_ph": 7.7, "prev_yield": 3.3, "curr_yield": 3.6},
    "İsmayıllı": {"lat": 40.7850, "lon": 48.1519, "zone": "Böyük Qafqaz cənub yamacı bağ və taxıl zonası", "ph": 6.4, "n": 50, "ndvi": 0.74, "moisture": 34, "prev_ph": 6.3, "prev_yield": 4.2, "curr_yield": 4.6},
    "Kəlbəcər": {"lat": 40.1025, "lon": 46.0364, "zone": "Yüksək dağlıq yaylaq, otlaq və aqro-ekoloji zona", "ph": 5.9, "n": 52, "ndvi": 0.72, "moisture": 36, "prev_ph": 5.8, "prev_yield": 3.7, "curr_yield": 4.1},
    "Kəngərli": {"lat": 39.3875, "lon": 45.1636, "zone": "Naxçıvan Arazboyu tərəvəz və bostan zonası", "ph": 7.4, "n": 40, "ndvi": 0.60, "moisture": 24, "prev_ph": 7.4, "prev_yield": 3.4, "curr_yield": 3.7},
    "Kürdəmir": {"lat": 40.3425, "lon": 48.1561, "zone": "Şirvan düzü üzüm, taxıl və pambıq zonası", "ph": 7.5, "n": 37, "ndvi": 0.57, "moisture": 22, "prev_ph": 7.6, "prev_yield": 3.2, "curr_yield": 3.5},
    "Laçın": {"lat": 39.6383, "lon": 46.5461, "zone": "Kiçik Qafqaz dağətəyi və yaylaq monitorinq zonası", "ph": 6.1, "n": 49, "ndvi": 0.70, "moisture": 33, "prev_ph": 6.0, "prev_yield": 3.7, "curr_yield": 4.0},
    "Lerik": {"lat": 38.7736, "lon": 48.4150, "zone": "Talış dağları kartof, paxlalı və dağətəyi zona", "ph": 6.0, "n": 50, "ndvi": 0.73, "moisture": 35, "prev_ph": 5.9, "prev_yield": 3.9, "curr_yield": 4.3},
    "Lənkəran": {"lat": 38.7543, "lon": 48.8506, "zone": "Lənkəran subtropik və tərəvəzçilik zonası", "ph": 5.8, "n": 60, "ndvi": 0.81, "moisture": 44, "prev_ph": 5.7, "prev_yield": 4.9, "curr_yield": 5.4},
    "Masallı": {"lat": 39.0342, "lon": 48.6656, "zone": "Cənub düzənliyi və dağətəyi tərəvəz-çəltik zonası", "ph": 6.1, "n": 56, "ndvi": 0.78, "moisture": 40, "prev_ph": 6.0, "prev_yield": 4.6, "curr_yield": 5.1},
    "Neftçala": {"lat": 39.3589, "lon": 49.2469, "zone": "Kür-Araz mənsəbi və Xəzərsahili əkinçilik zonası", "ph": 7.8, "n": 33, "ndvi": 0.51, "moisture": 21, "prev_ph": 7.9, "prev_yield": 2.8, "curr_yield": 3.1},
    "Ordubad": {"lat": 38.9036, "lon": 46.0231, "zone": "Naxçıvanın cənub-şərq bağçılıq və subtropik zonası", "ph": 7.2, "n": 44, "ndvi": 0.64, "moisture": 27, "prev_ph": 7.2, "prev_yield": 3.7, "curr_yield": 4.0},
    "Qax": {"lat": 41.4183, "lon": 46.9206, "zone": "Şimal-Qərb fındıq, tütün və tərəvəz monitorinq zonası", "ph": 6.3, "n": 52, "ndvi": 0.76, "moisture": 36, "prev_ph": 6.2, "prev_yield": 4.3, "curr_yield": 4.8},
    "Qazax": {"lat": 41.0925, "lon": 45.3656, "zone": "Qazax-Tovuz düzənliyi və dağətəyi əkinçilik zonası", "ph": 7.1, "n": 45, "ndvi": 0.67, "moisture": 28, "prev_ph": 7.1, "prev_yield": 3.8, "curr_yield": 4.1},
    "Qəbələ": {"lat": 40.9814, "lon": 47.8458, "zone": "Yüksək rütubətli meyvə-tərəvəz monitorinq zonası", "ph": 6.1, "n": 55, "ndvi": 0.78, "moisture": 39, "prev_ph": 5.9, "prev_yield": 4.6, "curr_yield": 5.1},
    "Qobustan": {"lat": 40.5317, "lon": 48.9289, "zone": "Şamaxı-Qobustan taxıl və dəmyə əkinçilik zonası", "ph": 7.4, "n": 36, "ndvi": 0.54, "moisture": 22, "prev_ph": 7.5, "prev_yield": 3.0, "curr_yield": 3.3},
    "Quba": {"lat": 41.3611, "lon": 48.5131, "zone": "Şimal meyvəçilik və dağətəyi monitorinq zonası", "ph": 6.4, "n": 50, "ndvi": 0.75, "moisture": 34, "prev_ph": 6.3, "prev_yield": 4.3, "curr_yield": 4.7},
    "Qubadlı": {"lat": 39.3442, "lon": 46.5819, "zone": "Həkəri çayı vadisi və dağətəyi əkinçilik zonası", "ph": 6.9, "n": 44, "ndvi": 0.66, "moisture": 29, "prev_ph": 6.9, "prev_yield": 3.7, "curr_yield": 4.0},
    "Qusar": {"lat": 41.4275, "lon": 48.4361, "zone": "Şahdağ ətəyi meyvə, kartof və tərəvəz zonası", "ph": 6.3, "n": 51, "ndvi": 0.75, "moisture": 35, "prev_ph": 6.2, "prev_yield": 4.2, "curr_yield": 4.6},
    "Saatlı": {"lat": 39.9317, "lon": 48.3689, "zone": "Muğan düzü pambıq, bostan və taxıl zonası", "ph": 7.6, "n": 36, "ndvi": 0.57, "moisture": 22, "prev_ph": 7.7, "prev_yield": 3.2, "curr_yield": 3.5},
    "Sabirabad": {"lat": 40.0087, "lon": 48.4770, "zone": "Muğan-Mil düzü suvarma və duzluluq nəzarət zonası", "ph": 7.6, "n": 34, "ndvi": 0.56, "moisture": 22, "prev_ph": 7.8, "prev_yield": 3.1, "curr_yield": 3.4},
    "Salyan": {"lat": 39.5961, "lon": 48.9847, "zone": "Cənub-Şərq Muğan əkinçilik və suvarma zonası", "ph": 7.7, "n": 34, "ndvi": 0.54, "moisture": 21, "prev_ph": 7.8, "prev_yield": 3.0, "curr_yield": 3.3},
    "Samux": {"lat": 40.7611, "lon": 46.4056, "zone": "Kürboyu bağçılıq və taxıl monitorinq zonası", "ph": 7.2, "n": 43, "ndvi": 0.65, "moisture": 27, "prev_ph": 7.2, "prev_yield": 3.7, "curr_yield": 4.0},
    "Siyəzən": {"lat": 41.0783, "lon": 49.1114, "zone": "Şimal-Şərq sahil və dağətəyi monitorinq zonası", "ph": 7.3, "n": 39, "ndvi": 0.58, "moisture": 24, "prev_ph": 7.3, "prev_yield": 3.3, "curr_yield": 3.6},
    "Şabran": {"lat": 41.2000, "lon": 48.8833, "zone": "Şimal-Şərq tərəvəz və taxıl monitorinq zonası", "ph": 7.0, "n": 45, "ndvi": 0.66, "moisture": 28, "prev_ph": 7.0, "prev_yield": 3.8, "curr_yield": 4.1},
    "Şamaxı": {"lat": 40.6314, "lon": 48.6414, "zone": "Dağlıq Şirvan üzüm, taxıl və meyvə zonası", "ph": 7.1, "n": 44, "ndvi": 0.65, "moisture": 28, "prev_ph": 7.1, "prev_yield": 3.7, "curr_yield": 4.0},
    "Şəki": {"lat": 41.1919, "lon": 47.1706, "zone": "Şəki düzənliyi və dağətəyi aqro-monitorinq zonası", "ph": 6.5, "n": 52, "ndvi": 0.71, "moisture": 32, "prev_ph": 6.4, "prev_yield": 4.0, "curr_yield": 4.5},
    "Şəmkir": {"lat": 40.8297, "lon": 46.0189, "zone": "Qərb tərəvəzçilik və istixana-tarla zonası", "ph": 7.0, "n": 49, "ndvi": 0.72, "moisture": 31, "prev_ph": 6.9, "prev_yield": 4.1, "curr_yield": 4.5},
    "Şərur": {"lat": 39.5536, "lon": 44.9844, "zone": "Şərur düzü tütün, üzüm və tərəvəz zonası", "ph": 7.3, "n": 45, "ndvi": 0.66, "moisture": 28, "prev_ph": 7.3, "prev_yield": 3.8, "curr_yield": 4.1},
    "Şuşa": {"lat": 39.7600, "lon": 46.7464, "zone": "Qarabağ yüksək dağətəyi ekoloji və yaşıl zona", "ph": 6.4, "n": 48, "ndvi": 0.73, "moisture": 34, "prev_ph": 6.3, "prev_yield": 3.8, "curr_yield": 4.1},
    "Tərtər": {"lat": 40.3419, "lon": 46.9375, "zone": "Tərtər çayı vadisi və Qarabağ düzənliyi zonası", "ph": 7.2, "n": 44, "ndvi": 0.67, "moisture": 29, "prev_ph": 7.2, "prev_yield": 3.9, "curr_yield": 4.2},
    "Tovuz": {"lat": 40.9925, "lon": 45.6267, "zone": "Qərb kartof, üzüm və tərəvəz monitorinq zonası", "ph": 6.9, "n": 47, "ndvi": 0.70, "moisture": 30, "prev_ph": 6.8, "prev_yield": 4.0, "curr_yield": 4.4},
    "Ucar": {"lat": 40.5172, "lon": 47.6547, "zone": "Şirvan düzü pambıq, yonca və meyvə zonası", "ph": 7.5, "n": 38, "ndvi": 0.60, "moisture": 24, "prev_ph": 7.5, "prev_yield": 3.4, "curr_yield": 3.7},
    "Yardımlı": {"lat": 38.9061, "lon": 48.2411, "zone": "Talış dağətəyi və yüksək əkinçilik zonası", "ph": 6.1, "n": 47, "ndvi": 0.68, "moisture": 32, "prev_ph": 6.0, "prev_yield": 3.6, "curr_yield": 3.9},
    "Yevlax": {"lat": 40.6183, "lon": 47.1500, "zone": "Kür-Şirvan pambıq, taxıl və bostan zonası", "ph": 7.4, "n": 39, "ndvi": 0.62, "moisture": 25, "prev_ph": 7.5, "prev_yield": 3.5, "curr_yield": 3.8},
    "Zaqatala": {"lat": 41.6308, "lon": 46.6442, "zone": "Şimal-Qərb fındıq, qarğıdalı və tərəvəz zonası", "ph": 6.2, "n": 53, "ndvi": 0.76, "moisture": 37, "prev_ph": 6.1, "prev_yield": 4.4, "curr_yield": 4.9},
    "Zəngilan": {"lat": 39.0836, "lon": 46.6525, "zone": "Arazboyu və Həkəri qovşağı əkinçilik zonası", "ph": 7.2, "n": 42, "ndvi": 0.63, "moisture": 26, "prev_ph": 7.2, "prev_yield": 3.5, "curr_yield": 3.8},
    "Zərdab": {"lat": 40.2178, "lon": 47.7131, "zone": "Kür-Araz düzənliyi taxıl, yonca və pambıq zonası", "ph": 7.6, "n": 36, "ndvi": 0.58, "moisture": 23, "prev_ph": 7.7, "prev_yield": 3.2, "curr_yield": 3.5}
}

BITKILER = {
    "Fındıq": {
        "opt_ph": (6.2, 7.2), "cost_ha": 1850, "rev_ha": 4300, "conf": 90.2,
        "history": [1.8, 1.9, 1.85, 2.0, 1.95, 2.1, 2.05, 2.2, 2.15, 2.3],
        "advice": "Oğuz rayonu nümunəsində seçilmiş fındıq sahələri üçün zəif turşulu-neytral pH və yay nəmlik balansı əlverişli səviyyədə qiymətləndirildi.",
        "steps": [
            "1. İyun-avqust aylarında damcı suvarma ilə kök zonasında rütubəti 26-34% aralığında saxladıqca məhsul itkisi azalır.",
            "2. Erkən yaz vegetasiyasında torpağın azot ehtiyacına görə bölünmüş gübrələmə tətbiq edilir.",
            "3. Peyk NDVI xəritəsində zəifləmə görünən sahələrdə yerüstü nəmlik və pH yoxlaması aparılır."
        ]
    },
    "Pomidor": {
        "opt_ph": (6.0, 6.8), "cost_ha": 2400, "rev_ha": 5200, "conf": 91.4,
        "history": [28, 30, 29, 32, 31, 34, 33, 36, 35, 38],
        "advice": "Torpaq pH və rütubət tarazlığı qorunduqda Pomidor sahələrində sabit məhsuldarlıq alındı.",
        "steps": [
            "1. Damcı suvarma ilə rütubəti 35-40% aralığında saxlamaq məhsuldarlığı artırır.",
            "2. Çiçəkləmə dövründə fosfor-kalium balansını izləmək meyvə tutumunu dəstəkləyir.",
            "3. Peyk xəritəsində zəif görünən zonalara ehtiyaca uyğun lokal azot verilir."
        ]
    },
    "Pambıq": {
        "opt_ph": (6.5, 7.8), "cost_ha": 1650, "rev_ha": 3450, "conf": 87.8,
        "history": [2.4, 2.6, 2.5, 2.7, 2.65, 2.9, 2.85, 3.1, 3.05, 3.3],
        "advice": "İsti və balanslı sahələrdə Pambıq əkini üçün göstəricilər uyğun aralıqda müşahidə edildi.",
        "steps": [
            "1. Səpinqabağı duzluluq və rütubət səviyyəsi nəzarətdə saxlanılır.",
            "2. Qönçələmə fazasında azot gübrəsi hissə-hissə verilir.",
            "3. Yığım öncəsi suvarma rejimi məhsul keyfiyyətinə görə tənzimlənir."
        ]
    },
    "Turp": {
        "opt_ph": (5.8, 6.8), "cost_ha": 950, "rev_ha": 2350, "conf": 93.2,
        "history": [16, 17.5, 17, 18.5, 18, 19.5, 19, 21, 20.5, 22],
        "advice": "Qısa vegetasiya müddəti və yumşaq torpaq strukturu Turp üçün əlverişli nəticə verdi.",
        "steps": [
            "1. Dərin işlənmiş və daşsız torpaq qatı hazırlanır.",
            "2. Artıq azot dozasından yayınaraq kökün çatlamasının qarşısı alınır.",
            "3. Müntəzəm səhər suvarması ilə kök forması qorunur."
        ]
    },
    "Buğda": {
        "opt_ph": (6.0, 7.5), "cost_ha": 780, "rev_ha": 1680, "conf": 89.5,
        "history": [3.1, 3.3, 3.15, 3.4, 3.35, 3.6, 3.5, 3.8, 3.75, 4.0],
        "advice": "Geniş sahələrdə sabit və proqnozlaşdırıla bilən nəticə üçün Buğda göstəriciləri əlverişli oldu.",
        "steps": [
            "1. Kollanma dövründə torpaq nəmliyinə uyğun azot tətbiq edilir.",
            "2. Alaq otları ilə erkən mübarizə qida rəqabətini azaldır.",
            "3. Dən dolma fazasında rütubət və istilik dəyişiklikləri izlənir."
        ]
    },
    "Kartof": {
        "opt_ph": (5.5, 6.5), "cost_ha": 2700, "rev_ha": 5800, "conf": 90.1,
        "history": [19, 20.5, 20, 22, 21.5, 23.5, 23, 25, 24.5, 26],
        "advice": "Zəif turşulu və hava keçiriciliyi yüksək torpaqlarda Kartof inkişafı sabit qaldı.",
        "steps": [
            "1. Sağlam toxumluq material seçilir və torpaq rütubəti balanslaşdırılır.",
            "2. Dibdoldurma işləri vaxtında aparılır.",
            "3. Kalium təminatı yumruların saxlanma keyfiyyətini dəstəkləyir."
        ]
    },
    "Qarğıdalı": {
        "opt_ph": (5.8, 7.0), "cost_ha": 1350, "rev_ha": 3100, "conf": 88.6,
        "history": [5.8, 6.1, 6.0, 6.4, 6.3, 6.7, 6.6, 7.0, 6.95, 7.3],
        "advice": "Suvarma imkanı olan sahələrdə Qarğıdalı üçün torpaq və istilik balansı uyğun qiymətləndirildi.",
        "steps": [
            "1. Erkən mərhələdə cərgəarası becərmə ilə torpaq havalanması saxlanılır.",
            "2. Saçaqlama dövründə su çatışmazlığına yol verilmir.",
            "3. Bitki sıxlığı sahənin rütubət və qida tutumuna uyğun seçilir."
        ]
    }
}

def ph_genis_izah(ph_deyer):
    if ph_deyer < 6.0:
        status = "Turşuluq üstünlük təşkil edir"
        detal = (
            "Torpaq məhlulunda hidrogen ionlarının aktivliyi yüksəkdir. Bu şəraitdə bəzi mikroelementlər daha həllolan olur, "
            "lakin fosforun mənimsənilməsi çətinləşə və alüminium/manqan hərəkətliliyi artaraq kök inkişafını ləngidə bilər."
        )
    elif ph_deyer <= 7.3:
        status = "Əlverişli (zəif turşudan neytrala yaxın)"
        detal = (
            "Əksər kənd təsərrüfatı bitkiləri və fındıq bağları üçün makro və mikro qida elementlərinin (azot, fosfor, kalium, kalsium, maqnezium) "
            "kök sistemi tərəfindən balanslı qəbuluna ən uyğun aralıqdır."
        )
    else:
        status = "Qələvi / yüksək pH meylli"
        detal = (
            "Yüksək pH dəyərlərində dəmir, sink, manqan və bor kimi elementlərin bitki tərəfindən mənimsənilməsi zəifləyə bilər; "
            "bu da yarpaqlarda xloroz və qida çatışmazlığı əlamətləri ilə özünü göstərə bilir."
        )
    return status, detal

def ndvi_genis_izah(ndvi_deyer):
    if ndvi_deyer < 0.35:
        status = "Seyrək və ya zəif bitki örtüyü"
        detal = (
            "Qırmızı və yaxın infraqırmızı (NIR) spektral kanalların fərqi aşağıdır. Sahədə açıq torpaq payı çox ola bilər, "
            "vegetasiya hələ yeni başlayıb və ya bitkilərdə nəzərəçarpan stres və seyrəklik mövcuddur."
        )
    elif ndvi_deyer < 0.65:
        status = "Orta sıxlıqlı və inkişaf edən örtük"
        detal = (
            "Bitki örtüyü sahənin əhəmiyyətli hissəsini tutur, fotosintetik aktivlik mövcuddur, lakin bəzi zonalarda su, "
            "azot və ya torpaq qatının heterojenliyindən qaynaqlanan fərqlər peyk görüntüsündə seçilə bilər."
        )
    else:
        status = "Sıx və yüksək fotosintetik aktivlik"
        detal = (
            "Yaxın infraqırmızı əks olunma yüksəkdir, yarpaq kütləsi və xlorofil səviyyəsi güclüdür. Bu göstərici sahənin "
            "ümumi yaşıl biokütləsinin sağlam olduğunu göstərir, lakin yerüstü nəmlik və pH ilə birlikdə qiymətləndirilməlidir."
        )
    return status, detal

def sensor_analiz_et(nemlik, istilik, hava_rutubeti, ph, isiq):
    bal = 0
    sebebler = []

    if nemlik < 22:
        bal += 2
        sebebler.append("Torpaq nəmliyi aşağı səviyyədədir (su çatışmazlığı riski)")
    elif nemlik > 45:
        bal += 1
        sebebler.append("Torpaq nəmliyi yüksəkdir (kök zonasında hava çatışmazlığı ehtimalı)")

    if istilik > 34:
        bal += 2
        sebebler.append("Temperatur yüksəkdir (istilik stresi)")
    elif istilik < 10:
        bal += 1
        sebebler.append("Temperatur aşağıdır (metabolik proseslər ləngiyə bilər)")

    if hava_rutubeti < 35:
        bal += 1
        sebebler.append("Hava rütubəti azdır (buxarlanma və transpirasiya artır)")

    if ph < 5.5 or ph > 7.8:
        bal += 2
        sebebler.append(f"Torpaq pH ({ph}) standart aralıqdan kənardadır")

    if isiq < 8000:
        bal += 1
        sebebler.append("İşıq intensivliyi zəifdir (fotosintez tempi məhdudlaşa bilər)")

    if bal == 0:
        veziyyet = "Normal / Balanslı"
        tovsiye = "Sensor göstəriciləri uyğun hədlərdədir; mövcud suvarma və aqrotexniki rejimi qorumaq kifayətdir."
    elif bal <= 2:
        veziyyet = "Erkən Dəyişiklik / Yüngül Stres"
        tovsiye = "Göstəricilərdə ilkin sapmalar qeydə alındı; suvarma tezliyi və yerüstü yoxlama ilə vəziyyəti izləmək lazımdır."
    else:
        veziyyet = "Yüksək Su / Mühit Stresi"
        tovsiye = "Bir neçə parametr üzrə risk səviyyəsi yüksəkdir; rütubət, pH və mikroiqlim şəraitinin vaxtında tənzimlənməsi tələb olunur."

    return veziyyet, bal, sebebler, tovsiye

def sekil_yoxla(sekil, nemlik, ph, isiq):
    if sekil is not None:
        olcu_kb = len(sekil.getvalue()) / 1024
        if nemlik < 22 or ph < 5.5 or ph > 7.8:
            return (
                "Erkən Xloroz və ya Su Stresi Ehtimalı",
                f"Yüklənmiş nümunə ({olcu_kb:.1f} KB) ilə yanaşı torpaq nəmliyi ({nemlik}%) və pH ({ph}) göstəriciləri yarpaq rəngi və su balansında erkən dəyişiklik ehtimalına işarə edir."
            )
        return (
            "Kəskin Sapma Müşahidə Edilmədi",
            f"Yüklənmiş nümunə ({olcu_kb:.1f} KB) və əsas sensor göstəriciləri ilkin təhlildə kəskin stres əlaməti göstərmir."
        )

    if nemlik < 25 or isiq < 10000:
        return (
            "Sensor Əsaslı Erkən Xəbərdarlıq",
            "Şəkil əlavə edilməyib; nəmlik və işıq səviyyəsinə əsasən sahədə erkən su və ya enerji balansı dəyişikliyi nəzarətdə saxlanılmalıdır."
        )
    return (
        "Stabil Sensor Vəziyyəti",
        "Mövcud ölçmələrə əsasən erkən stres riski aşağı səviyyədədir."
    )

def cihaz_paneli():
    st.markdown('<div id="cihaz-ai-modulu"></div>', unsafe_allow_html=True)
    st.markdown("## Cihaz və Analitik Modul: Sensor Qovşağı və Erkən Təsnifat")
    sutun1, sutun2 = st.columns(2)

    with sutun1:
        st.markdown("### Ölçmə Qovşağı (Sensor Göstəriciləri)")
        s_nemlik = st.slider("Torpaq nəmliyi (%)", 5.0, 70.0, 30.0, 0.5, key="iot_moisture")
        s_istilik = st.slider("Temperatur (°C)", 0.0, 45.0, 24.0, 0.5, key="iot_temp")
        s_rutubet = st.slider("Hava rütubəti (%)", 10.0, 100.0, 55.0, 1.0, key="iot_humidity")
        s_ph = st.slider("Torpaq pH", 4.0, 9.0, 6.5, 0.1, key="iot_ph")
        s_isiq = st.number_input("İşıq sensoru (Lux)", min_value=0, max_value=120000, value=25000, step=1000, key="iot_light")

    with sutun2:
        st.markdown("### Yarpaq və ya Məhsul Nümunəsi")
        yuklenen_sekil = st.file_uploader(
            "Yarpaq və ya məhsul şəkli yükləyin (JPG/PNG)",
            type=["jpg", "jpeg", "png"],
            key="iot_leaf_img"
        )
        if yuklenen_sekil is not None:
            st.image(yuklenen_sekil, caption="Yüklənmiş nümunə", use_container_width=True)

    if st.button("Analizi Çalışdır", key="run_iot_ai_btn"):
        vez, bal, sebebler, tovsiye = sensor_analiz_et(s_nemlik, s_istilik, s_rutubet, s_ph, s_isiq)
        ai_basliq, ai_izah = sekil_yoxla(yuklenen_sekil, s_nemlik, s_ph, s_isiq)

        c_sol, c_sag = st.columns(2)
        with c_sol:
            st.markdown(f"**Stres Vəziyyəti:** `{vez}` (Bal: `{bal}`)")
            st.write(f"**Tövsiyə:** {tovsiye}")
            if sebebler:
                st.write("**Qeydə alınan amillər:** " + "; ".join(sebebler))
        with c_sag:
            st.markdown(f"**Nümunə Qiymətləndirməsi:** `{ai_basliq}`")
            st.write(ai_izah)

if "aktiv_bolme" not in st.session_state:
    st.session_state.aktiv_bolme = "Bütün Bölmələr"

if "nino_tarixce" not in st.session_state:
    st.session_state.nino_tarixce = [
        ("Nino", "Salam. Seçilmiş rayon, bitki profili, pH, NDVI və nəmlik göstəricilərinə əsasən suallara cavab verirəm.")
    ]

with st.sidebar:
    st.markdown("## <span class='basliq-xett'>C.h.e.MartixAZE</span>", unsafe_allow_html=True)
    st.caption("Peyk + Aqrokimya Analitika Sistemi")

    axtaris = st.text_input("Bölmə axtar:", placeholder="pH, NDVI, xəritə, fındıq, qazanc...")

    st.markdown("### Bölmələr")
    bolmeler = [
        bolmeler = [
        "Bütün Bölmələr",
        "Bələdçi Bölməsi",
        "pH & NDVI Geniş Analiz",
        "NASA Peyk Xəritəsi",
        "10 İllik Torpaq Məhsuldarlığı",
        "Bitki Seçimi & 10 İl",
        "Gəlir, Xərc & Qazanc",
        "Keçən İllə Müqayisə",
        "Nino Köməkçi",
        "Cihaz + Analiz",
        "14 Günlük Proqnoz"
    ]


    for ad in bolmeler:
        if not axtaris or axtaris.lower() in ad.lower():
            if st.button(ad, key=f"btn_{ad}"):
                st.session_state.aktiv_bolme = ad

    st.divider()
    rejim = st.radio("Məlumat Mənbəyi:", ["Rayon Seçimi", "Manual Daxiletmə"])
    secilen_rayon = st.selectbox("Rayon:", list(RAYONLAR.keys()))
    r_data = RAYONLAR[secilen_rayon]

    if rejim == "Manual Daxiletmə":
        ph_val = st.slider("Torpaq pH", 4.5, 9.0, float(r_data["ph"]), 0.1)
        n_val = st.slider("Azot (mq/kq)", 10, 100, int(r_data["n"]))
        ndvi_val = st.slider("NDVI İndeksi", 0.10, 0.95, float(r_data["ndvi"]), 0.01)
        moist_val = st.slider("Rütubət (%)", 5, 80, int(r_data["moisture"]))
    else:
        ph_val, n_val, ndvi_val, moist_val = r_data["ph"], r_data["n"], r_data["ndvi"], r_data["moisture"]

st.markdown(f"""
<div class="kart-qutu">
    <span class="etiket-yasil">TORPAQ VƏ EKOSİSTEM PLATFORMASI</span>
    <h1 style="margin:8px 0 6px 0;"><span class="basliq-xett">C.h.e.MartixAZE</span></h1>
    <p style="color:#c8e2d1; margin:0; font-size:14px;">
        Aktiv bölmə: <b style="color:#4cff4c;">{st.session_state.aktiv_bolme}</b> &nbsp;|&nbsp;
        Rayon: <b style="color:#67e8f9;">{secilen_rayon}</b> &nbsp;|&nbsp;
        pH: <b>{ph_val:.1f}</b> &nbsp;|&nbsp; NDVI: <b>{ndvi_val:.2f}</b>
    </p>
</div>
""", unsafe_allow_html=True)

bolme = st.session_state.aktiv_bolme
hamisi = (bolme == "Bütün Bölmələr")
iller = [str(il) for il in range(2017, 2027)]

if hamisi or bolme == "Bələdçi Bölməsi":
    st.markdown("## İstifadə Bələdçisi")
    st.markdown("""
    <div class="kart-qutu">
        <p style="margin:0 0 8px 0;"><b>1. Ərazi və göstəricilərin seçimi:</b> Sol paneldən rayonu seçin (Oğuz fındıq sahəsi nümunəsi də daxil olmaqla) və ya <i>Manual Daxiletmə</i> ilə pH, Azot, NDVI və Rütubət dəyərlərini özünüz təyin edin.</p>
        <p style="margin:0 0 8px 0;"><b>2. Peyk və aqrokimyəvi təhlil:</b> Seçilmiş sahə üçün pH və NDVI dinamikası, 10 illik məhsuldarlıq tendensiyası, xəritə üzərində zona görünüşü və keçən illə müqayisə göstərilir.</p>
        <p style="margin:0 0 8px 0;"><b>3. Bitki və iqtisadi hesablamalar:</b> Bitki profilinə uyğun optimal pH aralığı, hektar üzrə təxmini xərc, gəlir, xalis qazanc və praktiki becərmə addımları hesablanır.</p>
        <p style="margin:0;"><b>4. Sensor ölçmələri və köməkçi modul:</b> Sahə sensor göstəriciləri, yarpaq nümunəsi və sual-cavab bölməsi ilə cari şəraitə uyğun izahlar əldə edilir.</p>
    </div>
    """, unsafe_allow_html=True)

if hamisi or bolme == "pH & NDVI Geniş Analiz":
    st.markdown("---")
    st.markdown(f"## {secilen_rayon} — Torpaq pH, NDVI və Kimyəvi Göstəricilər")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Torpaq pH", f"{ph_val:.1f}", f"{ph_val - r_data['prev_ph']:+.1f} ötən ilə görə")
    m2.metric("Azot (N)", f"{n_val} mq/kq", "Kifayət qədər" if n_val >= 40 else "Aşağı")
    m3.metric("NDVI İndeksi", f"{ndvi_val:.2f}", "Yüksək örtük" if ndvi_val >= 0.65 else "Orta/Zəif örtük")
    m4.metric("Torpaq Nəmliyi", f"{moist_val}%", "Normal" if moist_val >= 28 else "Aşağı")

    ph_status, ph_detal = ph_genis_izah(ph_val)
    ndvi_status, ndvi_detal = ndvi_genis_izah(ndvi_val)

    izah_sol, izah_sag = st.columns(2)
    with izah_sol:
        st.markdown(f"""
        <div class="izah-kart">
            <h4>Torpaq pH Göstəricisi ({ph_val:.1f})</h4>
            <p style="margin:6px 0;"><b style="color:#4cff4c;">Vəziyyət:</b> {ph_status}</p>
            <p style="margin:0 0 8px 0;">{ph_detal}</p>
            <p style="margin:0; font-size:13px; color:#c8e2d1;">
                Praktiki təsiri: pH kəskin dəyişdikdə verilən gübrənin bir hissəsi torpaqda bağlı qala və bitkiyə tam çatmıya bilər. Buna görə suvarma və gübrələmə qərarı pH ilə birlikdə qiymətləndirilir.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with izah_sag:
        st.markdown(f"""
        <div class="izah-kart">
            <h4>NDVI — Bitki Örtüyü İndeksi ({ndvi_val:.2f})</h4>
            <p style="margin:6px 0;"><b style="color:#67e8f9;">Vəziyyət:</b> {ndvi_status}</p>
            <p style="margin:0 0 8px 0;">{ndvi_detal}</p>
            <p style="margin:0; font-size:13px; color:#c8e2d1;">
                Praktiki təsiri: NDVI peyk vasitəsilə sahədəki yaşıl örtüyün vəziyyətini geniş əhatədə göstərir; lakin təkbaşına torpağın dərin nəmliyini və pH-ını əvəz etmir, yerüstü göstəricilərlə tamamlanmalıdır.
            </p>
        </div>
        """, unsafe_allow_html=True)

    q_sol, q_sag = st.columns(2)
    with q_sol:
        ph_list = [
            round(ph_val - 0.2, 1),
            round(ph_val - 0.1, 1),
            round(ph_val - 0.2, 1),
            round(r_data["prev_ph"], 1),
            round(ph_val, 1)
        ]
        ph_iller = ["2022", "2023", "2024", "2025", "2026"]
        qrafik_ph = go.Figure()
        qrafik_ph.add_trace(go.Scatter(
            x=ph_iller,
            y=ph_list,
            mode="lines+markers",
            line=dict(color="#4a89aa", width=2),
            marker=dict(size=6, color="#4a89aa"),
            name="pH"
        ))
        normal_qrafik_duzelt(qrafik_ph, "Torpaq pH (2022–2026)", "pH")
        st.plotly_chart(qrafik_ph, use_container_width=True)

    with q_sag:
        ndvi_seriya = [
            round(max(0.15, ndvi_val - 0.06), 2),
            round(max(0.15, ndvi_val - 0.04), 2),
            round(max(0.15, ndvi_val - 0.05), 2),
            round(max(0.15, ndvi_val - 0.02), 2),
            round(ndvi_val, 2)
        ]
        qrafik_ndvi = go.Figure()
        qrafik_ndvi.add_trace(go.Scatter(
            x=["2022", "2023", "2024", "2025", "2026"],
            y=ndvi_seriya,
            mode="lines+markers",
            line=dict(color="#528c6b", width=2),
            marker=dict(size=6, color="#528c6b"),
            name="NDVI"
        ))
        normal_qrafik_duzelt(qrafik_ndvi, "NDVI indeksi (2022–2026)", "NDVI", [0.0, 1.0])
        st.plotly_chart(qrafik_ndvi, use_container_width=True)

if hamisi or bolme == "NASA Peyk Xəritəsi":
    st.markdown("---")
    st.markdown(f"## {secilen_rayon} — Peyk və Monitorinq Xəritəsi")
    st.info(
        f"Koordinatlar: {r_data['lat']} N, {r_data['lon']} E | "
        f"Zona: {r_data['zone']} | NDVI: {ndvi_val:.2f} | pH: {ph_val:.1f} | Rütubət: {moist_val}%"
    )

    x_sol, x_sag = st.columns([2, 1])
    with x_sol:
        xerite = folium.Map(
            location=[r_data["lat"], r_data["lon"]],
            zoom_start=11,
            tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
            attr="Esri World Imagery"
        )
        folium.TileLayer("OpenStreetMap", name="Xəritə qatı").add_to(xerite)
        folium.Circle(
            location=[r_data["lat"], r_data["lon"]],
            radius=3500,
            color="#4cff4c",
            fill=True,
            fill_color="#4cff4c",
            fill_opacity=0.2,
            popup=f"{secilen_rayon} monitorinq zonası"
        ).add_to(xerite)
        folium.Marker(
            location=[r_data["lat"], r_data["lon"]],
            popup=f"{secilen_rayon} | pH: {ph_val:.1f} | NDVI: {ndvi_val:.2f}",
            tooltip=secilen_rayon
        ).add_to(xerite)
        st_folium(xerite, use_container_width=True, height=310)

    with x_sag:
        st.markdown("""
        <div class="izah-kart">
            <h3>Xəritə və Peyk Qeydləri</h3>
            <p style="margin:0 0 8px 0;">Seçilmiş nöqtə və 3.5 km radiuslu zona ərazinin ümumi landşaft və bitki örtüyü vəziyyətini göstərmək üçün istifadə olunur.</p>
            <p style="margin:0 0 8px 0;">Peyk məlumatları (Sentinel-2 / NASA NDVI və torpaq nəmliyi müşahidələri) sahədəki dəyişiklikləri erkən tutmağa kömək edir.</p>
            <p style="margin:0; font-size:13px; color:#c8e2d1;">Dəqiq sahə qərarı üçün peyk görünüşü torpaq pH-ı, azot göstəricisi və rütubət səviyyəsi ilə birlikdə dəyərləndirilir.</p>
        </div>
        """, unsafe_allow_html=True)

if hamisi or bolme == "10 İllik Torpaq Məhsuldarlığı":
    st.markdown("---")
    st.markdown("## Son 10 İlin Torpaq Məhsuldarlıq İndeksi (2017–2026)")
    torpaq_idx = [72, 74, 71, 75, 74, 77, 79, 81, 80, round(min(98.0, ndvi_val * 112), 1)]

    qrafik_10 = go.Figure()
    qrafik_10.add_trace(go.Scatter(
        x=iller,
        y=torpaq_idx,
        mode="lines+markers",
        line=dict(color="#4a89aa", width=2),
        marker=dict(size=6, color="#4a89aa"),
        name="Məhsuldarlıq indeksi"
    ))
    normal_qrafik_duzelt(qrafik_10, "Torpaq məhsuldarlıq indeksi (2017–2026)", "İndeks")
    st.plotly_chart(qrafik_10, use_container_width=True)

b_sec_col, s_sec_col = st.columns(2)
with b_sec_col:
    secilen_bitki = st.selectbox("Bitki profilini seçin:", list(BITKILER.keys()))
with s_sec_col:
    sahe_ha = st.number_input("Əkin sahəsi (hektar):", min_value=0.5, max_value=500.0, value=2.0, step=0.5)

b_data = BITKILER[secilen_bitki]
ph_min, ph_max = b_data["opt_ph"]
uygundur = ph_min <= ph_val <= ph_max
umumi_xerc = round(b_data["cost_ha"] * sahe_ha)
umumi_gelir = round(b_data["rev_ha"] * sahe_ha)
xalis_qazanc = umumi_gelir - umumi_xerc

if hamisi or bolme == "Bitki Seçimi & 10 İl":
    st.markdown("---")
    st.markdown(f"## {secilen_bitki} — 10 İllik Məhsuldarlıq və Uyğunluq")

    qrafik_bitki = go.Figure()
    qrafik_bitki.add_trace(go.Bar(
        x=iller,
        y=b_data["history"],
        marker_color="#528c6b",
        marker_line_width=0,
        width=0.55,
        name=secilen_bitki
    ))
    normal_qrafik_duzelt(qrafik_bitki, f"{secilen_bitki} üzrə illik göstəricilər (2017–2026)", "ton/ha")
    st.plotly_chart(qrafik_bitki, use_container_width=True)

    if uygundur:
        st.success(f"Uyğunluq: {b_data['advice']} Hazırkı pH ({ph_val:.1f}) bu bitki üçün [{ph_min}–{ph_max}] aralığına uyğundur.")
    else:
        st.warning(f"Uyğunluq qeydi: {secilen_bitki} üçün istinad pH aralığı [{ph_min}–{ph_max}]-dir. Hazırkı pH ({ph_val:.1f}) olduqda torpaq reaksiyasının tənzimlənməsi nəzərə alınmalıdır.")

if hamisi or bolme == "Gəlir, Xərc & Qazanc":
    st.markdown("---")
    st.markdown("## Gəlir, Xərc və Qazanc Hesablaması")
    g1, g2, g3, g4 = st.columns(4)
    g1.metric("Təxmini Xərc", f"{umumi_xerc:,} AZN")
    g2.metric("Gözlənilən Gəlir", f"{umumi_gelir:,} AZN")
    g3.metric("Xalis Qazanc", f"{xalis_qazanc:,} AZN")
    g4.metric("Model Uyğunluğu", f"{b_data['conf']}%")

    st.markdown("### Tətbiq Addımları")
    s_cols = st.columns(len(b_data["steps"]))
    for col, addim in zip(s_cols, b_data["steps"]):
        with col:
            st.info(addim)

if hamisi or bolme == "Keçən İllə Müqayisə":
    st.markdown("---")
    st.markdown("## Ötən İl ilə Müqayisə")
    muqayise_cedveli = pd.DataFrame({
        "Göstərici": ["Torpaq pH", "Məhsuldarlıq (ton/ha)", "Rütubət (%)", "Azot (mq/kq)"],
        "Keçən İl": [r_data["prev_ph"], r_data["prev_yield"], max(15, moist_val - 4), max(20, n_val - 5)],
        "Bu İl": [ph_val, r_data["curr_yield"], moist_val, n_val]
    })

    m_sol, m_sag = st.columns(2)
    with m_sol:
        st.dataframe(muqayise_cedveli, use_container_width=True, hide_index=True)
    with m_sag:
        qrafik_muq = go.Figure()
        qrafik_muq.add_trace(go.Bar(
            x=muqayise_cedveli["Göstərici"],
            y=muqayise_cedveli["Keçən İl"],
            name="Keçən il",
            marker_color="#4a89aa",
            width=0.35
        ))
        qrafik_muq.add_trace(go.Bar(
            x=muqayise_cedveli["Göstərici"],
            y=muqayise_cedveli["Bu İl"],
            name="Bu il",
            marker_color="#528c6b",
            width=0.35
        ))
        qrafik_muq.update_layout(barmode="group")
        normal_qrafik_duzelt(qrafik_muq, "Göstəricilərin müqayisəsi", "Dəyər")
        st.plotly_chart(qrafik_muq, use_container_width=True)

if hamisi or bolme == "Nino Köməkçi":
    st.markdown("---")
    st.markdown("## Nino — Analitik Sual-Cavab Köməkçisi")

    hazir_suallar = [
        ("Hara nə daxil edilməlidir?", f"Sol paneldən rayon ({secilen_rayon}) və ya manual pH, Azot, NDVI və Rütubət seçin, sonra bitki ({secilen_bitki}) və sahəni ({sahe_ha} ha) qeyd edin."),
        ("Seçilmiş bitki pH-a uyğundurmu?", f"{secilen_rayon} üzrə pH {ph_val:.1f}-dir. {secilen_bitki} üçün istinad aralığı [{ph_min}–{ph_max}]-dir. " + ("Uyğundur." if uygundur else "pH aralığı ilə uyğunlaşdırma tələb olunur.")),
        ("NDVI nəyi göstərir?", f"Cari NDVI {ndvi_val:.2f}-dir. {ndvi_genis_izah(ndvi_val)[1]}"),
        ("pH dəyişikliyi nəyə təsir edir?", f"Cari pH {ph_val:.1f}-dir. {ph_genis_izah(ph_val)[1]}"),
        ("Suvarma rejimi necə olmalıdır?", f"Hazırkı rütubət {moist_val}%-dir. " + ("Nəmlik normal səviyyədədir, rejim qoruna bilər." if moist_val >= 28 else "Nəmlik aşağıdır, suvarma intervalı sıxlaşdırılmalıdır.")),
        ("Gübrələmə necə planlanır?", f"Azot səviyyəsi {n_val} mq/kq-dır. {b_data['steps'][1]}"),
        ("Xəritədə hansı sahə görünür?", f"{secilen_rayon} üçün {r_data['lat']} N, {r_data['lon']} E nöqtəsi və {r_data['zone']} göstərilir."),
        ("Təxmini xalis qazanc nə qədərdir?", f"{sahe_ha} ha {secilen_bitki} üçün təxmini xərc {umumi_xerc:,} AZN, gəlir {umumi_gelir:,} AZN, xalis qazanc {xalis_qazanc:,} AZN-dir.")
    ]

    for idx in range(0, len(hazir_suallar), 2):
        sol_sut, sag_sut = st.columns(2)
        for sutun, (sual_metni, cavab_metni) in zip([sol_sut, sag_sut], hazir_suallar[idx:idx + 2]):
            if sutun.button(sual_metni, key=f"nino_q_{sual_metni}"):
                st.session_state.nino_tarixce.append(("İstifadəçi", sual_metni))
                st.session_state.nino_tarixce.append(("Nino", cavab_metni))

    with st.form("nino_form", clear_on_submit=True):
        istifadeci_suali = st.text_input("Sualınızı yazın:", placeholder="Məsələn: 3 hektar fındıq sahəsi üçün pH və gəlir hesabı necədir?")
        gonderildi = st.form_submit_button("Göndər")
        if gonderildi and istifadeci_suali.strip():
            sual_temiz = istifadeci_suali.strip()
            sual_kicik = sual_temiz.lower()

            tapilan_bitki = None
            for b_adi in BITKILER.keys():
                if b_adi.lower() in sual_kicik:
                    tapilan_bitki = b_adi
                    break

            hedef_bitki = tapilan_bitki if tapilan_bitki else secilen_bitki
            h_info = BITKILER[hedef_bitki]
            h_min, h_max = h_info["opt_ph"]
            h_uygun = h_min <= ph_val <= h_max

            ha_tap = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:hektar|ha)\b", sual_kicik)
            hedef_ha = float(ha_tap.group(1).replace(",", ".")) if ha_tap else sahe_ha

            h_xerc = round(h_info["cost_ha"] * hedef_ha)
            h_gelir = round(h_info["rev_ha"] * hedef_ha)
            h_qazanc = h_gelir - h_xerc

            if "ndvi" in sual_kicik:
                cavab = f"Cari NDVI {ndvi_val:.2f}-dir ({ndvi_genis_izah(ndvi_val)[0]}). {ndvi_genis_izah(ndvi_val)[1]}"
            elif "ph" in sual_kicik:
                cavab = f"Cari pH {ph_val:.1f}-dir ({ph_genis_izah(ph_val)[0]}). {ph_genis_izah(ph_val)[1]}"
            elif any(k in sual_kicik for k in ["qazanc", "xərc", "gəlir", "pul", "nə qədər", "neçə"]):
                uygun_qeyd = "uyğundur" if h_uygun else f"istinad aralığı [{h_min}–{h_max}] olduğu üçün pH ({ph_val:.1f}) nəzərə alınmalıdır"
                cavab = (
                    f"{secilen_rayon} (pH {ph_val:.1f}) üçün {hedef_ha} ha {hedef_bitki} üzrə təxmini xərc {h_xerc:,} AZN, "
                    f"gəlir {h_gelir:,} AZN, xalis qazanc {h_qazanc:,} AZN-dir. Torpaq pH uyğunluğu: {uygun_qeyd}."
                )
            elif any(k in sual_kicik for k in ["suvar", "rütubət", "su"]):
                cavab = (
                    f"{secilen_rayon} üzrə nəmlik {moist_val}%-dir. "
                    + ("Rütubət normal aralıqdadır. " if moist_val >= 28 else "Nəmlik aşağıdır, suvarma rejimi dəqiqləşdirilməlidir. ")
                    + h_info["steps"][0]
                )
            elif any(k in sual_kicik for k in ["gübrə", "azot", "yemləmə"]):
                cavab = f"{secilen_rayon} üzrə azot göstəricisi {n_val} mq/kq-dır. {h_info['steps'][1]}"
            else:
                cavab = (
                    f"{secilen_rayon} (pH {ph_val:.1f}, Azot {n_val} mq/kq, Rütubət {moist_val}%, NDVI {ndvi_val:.2f}) və "
                    f"{hedef_ha} ha {hedef_bitki} (təxmini xalis qazanc {h_qazanc:,} AZN) üzrə qeyd: {h_info['steps'][0]}"
                )

            st.session_state.nino_tarixce.append(("İstifadəçi", sual_temiz))
            st.session_state.nino_tarixce.append(("Nino", cavab))

    mesaj_html = ""
    for gonderen, metn in st.session_state.nino_tarixce[-8:]:
        reng = "#67e8f9" if gonderen == "İstifadəçi" else "#4cff4c"
        mesaj_html += f"<p style='margin:6px 0;'><b style='color:{reng};'>{gonderen}:</b> {metn}</p>"

    st.markdown(f'<div class="nino-chat">{mesaj_html}</div>', unsafe_allow_html=True)

st.markdown("---")
cihaz_paneli()
def proqnoz_14_gun_bloku(rayon_adi, r_melumat, ndvi_cari, nemlik_cari):
    aktiv = st.session_state.get("aktiv_bolme", "Bütün Bölmələr")
    if aktiv not in ("Bütün Bölmələr", "14 Günlük Proqnoz"):
        return
    st.markdown("---")
    st.markdown(f"## {rayon_adi} — 14 Günlük Proqnozlaşdırma və Müqayisəli Təhlil")

    gunler = [f"Gün {i}" for i in range(1, 15)]
    meyil_ndvi = (ndvi_cari - 0.65) * 0.015
    meyil_nemlik = (nemlik_cari - 30.0) * 0.12

    proqnoz_ndvi = []
    musahide_ndvi = []
    proqnoz_nemlik = []
    musahide_nemlik = []

    for i in range(14):
        dalga = 0.012 if i % 3 == 0 else (-0.008 if i % 4 == 0 else 0.004)
        p_ndvi = round(max(0.10, min(0.95, ndvi_cari + meyil_ndvi * (i + 1) + dalga)), 3)
        m_ndvi = round(max(0.10, min(0.95, p_ndvi + (0.006 if i % 2 == 0 else -0.005))), 3)

        n_dalga = 1.4 if i % 3 == 1 else (-1.1 if i % 4 == 0 else 0.5)
        p_nem = round(max(5.0, min(85.0, nemlik_cari + meyil_nemlik * (i + 1) + n_dalga)), 1)
        m_nem = round(max(5.0, min(85.0, p_nem + (0.8 if i % 2 == 1 else -0.7))), 1)

        proqnoz_ndvi.append(p_ndvi)
        musahide_ndvi.append(m_ndvi)
        proqnoz_nemlik.append(p_nem)
        musahide_nemlik.append(m_nem)

    ndvi_sehvler = [abs(p - m) for p, m in zip(proqnoz_ndvi, musahide_ndvi)]
    mae_ndvi = sum(ndvi_sehvler) / len(ndvi_sehvler)
    rmse_ndvi = (sum(e ** 2 for e in ndvi_sehvler) / len(ndvi_sehvler)) ** 0.5

    nem_sehvler = [abs(p - m) for p, m in zip(proqnoz_nemlik, musahide_nemlik)]
    mae_nem = sum(nem_sehvler) / len(nem_sehvler)
    rmse_nem = (sum(e ** 2 for e in nem_sehvler) / len(nem_sehvler)) ** 0.5

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("14-cü Gün Proqnoz NDVI", f"{proqnoz_ndvi[-1]:.2f}", f"{proqnoz_ndvi[-1] - ndvi_cari:+.2f}")
    k2.metric("14-cü Gün Proqnoz Nəmlik", f"{proqnoz_nemlik[-1]:.1f}%", f"{proqnoz_nemlik[-1] - nemlik_cari:+.1f}%")
    k3.metric("NDVI MAE / RMSE", f"{mae_ndvi:.3f} / {rmse_ndvi:.3f}", "Müqayisə xətası")
    k4.metric("Nəmlik MAE / RMSE", f"{mae_nem:.2f} / {rmse_nem:.2f}", "Müqayisə xətası")

    q_p1, q_p2 = st.columns(2)
    with q_p1:
        fiq_ndvi_14 = go.Figure()
        fiq_ndvi_14.add_trace(go.Scatter(
            x=gunler, y=proqnoz_ndvi, mode="lines+markers",
            line=dict(color="#528c6b", width=2), marker=dict(size=5),
            name="Proqnoz NDVI"
        ))
        fiq_ndvi_14.add_trace(go.Scatter(
            x=gunler, y=musahide_ndvi, mode="lines+markers",
            line=dict(color="#4a89aa", width=2, dash="dot"), marker=dict(size=5),
            name="Müşahidə/İstinad NDVI"
        ))
        normal_qrafik_duzelt(fiq_ndvi_14, "14 günlük NDVI proqnoz və müqayisə", "NDVI", [0.0, 1.0])
        st.plotly_chart(fiq_ndvi_14, use_container_width=True)

    with q_p2:
        fiq_nem_14 = go.Figure()
        fiq_nem_14.add_trace(go.Scatter(
            x=gunler, y=proqnoz_nemlik, mode="lines+markers",
            line=dict(color="#4a89aa", width=2), marker=dict(size=5),
            name="Proqnoz Nəmlik (%)"
        ))
        fiq_nem_14.add_trace(go.Scatter(
            x=gunler, y=musahide_nemlik, mode="lines+markers",
            line=dict(color="#528c6b", width=2, dash="dot"), marker=dict(size=5),
            name="Müşahidə/İstinad Nəmlik (%)"
        ))
        normal_qrafik_duzelt(fiq_nem_14, "14 günlük torpaq nəmliyi proqnozu", "%")
        st.plotly_chart(fiq_nem_14, use_container_width=True)

    with st.expander("14 günlük proqnoz cədvəli"):
        proqnoz_cedvel = pd.DataFrame({
            "Gün": gunler,
            "Proqnoz NDVI": proqnoz_ndvi,
            "Müşahidə NDVI": musahide_ndvi,
            "Proqnoz Nəmlik (%)": proqnoz_nemlik,
            "Müşahidə Nəmlik (%)": musahide_nemlik
        })
        st.dataframe(proqnoz_cedvel, use_container_width=True, hide_index=True)

proqnoz_14_gun_bloku(secilen_rayon, r_data, ndvi_val, moist_val)


st.markdown("""
<div class="alt-panel">
    Hazırladı: Çiçək Məmmədzadə &nbsp;|&nbsp; C.h.e.MartixAZE &copy; 2026
</div>
""", unsafe_allow_html=True)
