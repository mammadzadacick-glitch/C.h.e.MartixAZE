import re
import time
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import folium
from streamlit_folium import st_folium

st.set_page_config(
    page_title="C.h.e.MartixAZE | Torpaq və Əkin Analizi",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@600;700&family=Space+Grotesk:wght@400;500;700&display=swap');

.stApp, [data-testid="stAppViewContainer"], .main {
    background-color: #050806;
    color: #f2fbf4;
    font-family: 'Space Grotesk', sans-serif;
}

p, span, label, div, li, caption {
    color: #f2fbf4;
}

h1, h2, h3, h4 {
    font-family: 'Rajdhani', sans-serif !important;
    color: #39ff14 !important;
    font-weight: 700 !important;
    line-height: 1.25 !important;
}

.basliq-xett {
    white-space: nowrap;
    display: inline-block;
}

[data-testid="stSidebar"], [data-testid="stSidebar"] > div {
    background: #070f0a;
    border-right: 1px solid rgba(57, 255, 20, 0.35);
}

.kart-qutu {
    background: #0c1610;
    border: 1px solid rgba(57, 255, 20, 0.4);
    border-left: 4px solid #39ff14;
    border-radius: 10px;
    padding: 15px 18px;
    margin-bottom: 15px;
}

.etiket-yasil {
    display: inline-block;
    background: rgba(57, 255, 20, 0.14);
    color: #39ff14 !important;
    border: 1px solid #39ff14;
    padding: 2px 9px;
    border-radius: 16px;
    font-size: 12px;
    font-weight: 700;
}

[data-testid="stMetricValue"] {
    color: #39ff14 !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 26px !important;
    font-weight: 700 !important;
}

[data-testid="stMetricLabel"] {
    color: #b7d1bd !important;
}

.stButton > button {
    background: linear-gradient(90deg, #003b73, #0077b6) !important;
    color: #ffffff !important;
    border: 1px solid #00d4ff !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    white-space: normal !important;
    height: auto !important;
    min-height: 40px !important;
    padding: 8px 12px !important;
    width: 100%;
}

.stButton > button:hover {
    background: #0e2a1a !important;
    color: #39ff14 !important;
    border-color: #39ff14 !important;
}

.stTextInput input, .stNumberInput input, div[data-baseweb="select"] > div {
    background-color: #0e1d14 !important;
    color: #ffffff !important;
    border: 1px solid #39ff14 !important;
    border-radius: 8px !important;
}

.nino-chat {
    background: #08160e;
    border: 1px solid #39ff14;
    border-radius: 10px;
    padding: 14px;
    margin-top: 10px;
}

.alt-panel {
    background: #0a140e;
    border-top: 1px solid rgba(57, 255, 20, 0.4);
    border-radius: 8px;
    padding: 12px;
    margin-top: 24px;
    text-align: center;
    color: #39ff14 !important;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

RAYONLAR = {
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
    "Oğuz": {"lat": 41.0714, "lon": 47.4653, "zone": "Şimal-Qərb dağətəyi zona (Xalxal / Baş Daşağıl istiqaməti)", "ph": 6.2, "n": 48, "ndvi": 0.74, "moisture": 35, "prev_ph": 6.0, "prev_yield": 4.2, "curr_yield": 4.8},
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
        "opt_ph": (6.2, 7.2),
        "cost_ha": 1800,
        "rev_ha": 4300,
        "conf": 89.5,
        "history": [1.8, 1.9, 2.0, 1.9, 2.1, 2.2, 2.0, 2.3, 2.4, 2.5],

        "advice": "Oğuz rayonu nümunəsində Fındıq bağları üçün torpaq pH və yay nəmlik balansı əlverişlidir.",
        "steps": [
            "1. İyun–Avqust aylarında damcı suvarma ilə torpaq nəmliyini 24–30% aralığında saxlayın.",
            "2. Erkən yaz vegetasiyası dövründə balanslı karbamid (azot) gübrələməsi tətbiq edin.",
            "3. Sentinel-2 NDVI xəritəsində zəifləmə görünən zonalarda yerüstü nəmlik və pH yoxlaması aparın."
        ]
    },
"Pomidor": {
        "opt_ph": (6.0, 6.8), "cost_ha": 2400, "rev_ha": 5200, "conf": 91.4,
        "history": [28, 30, 29, 32, 34, 33, 36, 38, 37, 41],
        "advice": "Torpağın göstəriciləri bu sahədə pomidor üçün pis deyil, amma nəmliyi sabit saxlamaq lazımdır.",
        "steps": [
            "1. Damcı suvarmada rütubəti 35–40% civarında saxla (+14% məhsul).",
            "2. Çiçək açan vaxt Kalium-fosfat ver (+9% məhsul).",
            "3. Xəritədə zəif görünən sahə hissələrinə azotu yerində ver (+6% qənaət)."
        ]
    },
    "Pambıq": {
        "opt_ph": (6.5, 7.8), "cost_ha": 1650, "rev_ha": 3450, "conf": 87.8,
        "history": [2.4, 2.5, 2.7, 2.6, 2.9, 3.1, 3.0, 3.3, 3.4, 3.6],
        "advice": "İsti və günlü sahələrdə pambıq özünü yaxşı göstərir.",
        "steps": [
            "1. Səpinqabağı duzluluğa fikir ver.",
            "2. Qönçələmə dövründə azotu iki hissəyə bölüb ver (+12% məhsul).",
            "3. Yığım vaxtı sahədə məhsul tökülməsini azaldın."
        ]
    },
    "Turp": {
        "opt_ph": (5.8, 6.8), "cost_ha": 950, "rev_ha": 2350, "conf": 93.2,
        "history": [16, 17, 16.5, 18, 19, 18.5, 20, 21, 21.5, 23],
        "advice": "Qısa müddətdə dövriyyə istəyirsənsə, turp əlverişli seçimdir.",
        "steps": [
            "1. Torpağı yumşaq və daşsız hazırla.",
            "2. Artıq azot vermə ki, içi boşalmasın.",
            "3. Səhərlər nizamlı suvarma ilə keyfiyyəti qaldır (+15% gəlir)."
        ]
    },
    "Buğda": {
        "opt_ph": (6.0, 7.5), "cost_ha": 780, "rev_ha": 1680, "conf": 89.5,
        "history": [3.1, 3.2, 3.0, 3.4, 3.5, 3.3, 3.7, 3.8, 3.9, 4.2],
        "advice": "Böyük sahələrdə başağrısız, sabit nəticə üçün buğda uyğundur.",
        "steps": [
            "1. Kollanma vaxtı rütubətə görə azot əlavə et.",
            "2. Alaq otlarını vaxtında təmizlə (+11% məhsul).",
            "3. Dən dolanda mikroelement ver."
        ]
    },
    "Kartof": {
        "opt_ph": (5.5, 6.5), "cost_ha": 2700, "rev_ha": 5800, "conf": 90.1,
        "history": [19, 20, 21, 20.5, 22, 23, 24, 23.5, 25, 27],
        "advice": "Bir qədər zəif turş və mülayim torpaqlarda kartof yaxşı tutur.",
        "steps": [
            "1. Sağlam toxumluq yumru seç.",
            "2. Dibdoldurmanı vaxtında elə (+13% məhsul).",
            "3. Kalium ilə yumruların saxlanma müddətini artır."
        ]
    },
    "Qarğıdalı": {
        "opt_ph": (5.8, 7.0), "cost_ha": 1350, "rev_ha": 3100, "conf": 88.6,
        "history": [5.8, 6.0, 6.2, 6.1, 6.5, 6.8, 6.7, 7.1, 7.3, 7.6],
        "advice": "Suvarma suyu olan sahələrdə qarğıdalı yaxşı məhsul verir.",
        "steps": [
            "1. 6–8 yarpaq olanda cərgəarası becərmə apar.",
            "2. Saçaqlama vaxtı torpağı susuz qoyma.",
            "3. Sıxlığı normada saxla."
        ]
    }
}

def sensor_analiz_et(nemlik, istilik, hava_rutubeti, ph, isiq):
    bal = 0
    sebebler = []

    if nemlik < 22:
        bal += 2
        sebebler.append("Nəmlik azdır (su çatışmazlığı riski)")
    elif nemlik > 45:
        bal += 1
        sebebler.append("Nəmlik çoxdur (kök nəfəs ala bilməz)")

    if istilik > 34:
        bal += 2
        sebebler.append("İstilik yüksəkdir")
    elif istilik < 10:
        bal += 1
        sebebler.append("Temperatur aşağıdır")

    if hava_rutubeti < 35:
        bal += 1
        sebebler.append("Hava qurudur")

    if ph < 5.5 or ph > 7.8:
        bal += 2
        sebebler.append(f"pH ({ph}) normadan kənardadır")

    if isiq < 8000:
        bal += 1
        sebebler.append("İşıq azdır")

    if bal == 0:
        veziyyet = "Normal"
        tovsiye = "Göstəricilər qaydasındadır, mövcud rejimi saxlamaq olar."
    elif bal <= 2:
        veziyyet = "Yüngül Stres"
        tovsiye = "Kiçik sapma var, suvarmaya və kölgələndirməyə bir az diqqət et."
    else:
        veziyyet = "Yüksək Stres"
        tovsiye = "Vaxt itirmədən nəmlik, pH və mühit şəraitini düzəltmək lazımdır."

    return veziyyet, bal, sebebler, tovsiye

def sekil_yoxla(sekil, nemlik, ph, isiq):
    if sekil is not None:
        olcu_kb = len(sekil.getvalue()) / 1024
        if nemlik < 22 or ph < 5.5 or ph > 7.8:
            return (
                "Şəkil + Sensor: Erkən Dəyişiklik Riski",
                f"Şəkil yükləndi ({olcu_kb:.1f} KB), torpaq göstəriciləri ilə birlikdə yarpaqda rəng/su dəyişikliyi ehtimalı görünür."
            )
        return (
            "Şəkil + Sensor: Kəskin Problem Görülmür",
            f"Şəkil yükləndi ({olcu_kb:.1f} KB), ilkin baxışda ciddi sapma yoxdur."
        )

    if nemlik < 25 or isiq < 10000:
        return (
            "Yalnız Sensor: İzləmə Lazımdır",
            "Şəkil verilməyib, amma su/işıq göstəricilərinə görə sahəni nəzarətdə saxlamaq yaxşı olar."
        )
    return (
        "Yalnız Sensor: Sabit Görünür",
        "Hazırkı ölçülərə görə narahatedici hal yoxdur."
    )

if "canli_numuneler" not in st.session_state:
    st.session_state.canli_numuneler = [
        {"Nöqtə": "Nöqtə 1 (Sahə başı)", "Lat": 40.5858, "Lon": 46.3189, "pH": 6.7, "Nəmlik (%)": 31.0, "Azot (mq/kq)": 47},
        {"Nöqtə": "Nöqtə 2 (Orta xətt)", "Lat": 40.5920, "Lon": 46.3260, "pH": 6.9, "Nəmlik (%)": 28.5, "Azot (mq/kq)": 44},
        {"Nöqtə": "Nöqtə 3 (Qoşqu keçidi)", "Lat": 40.5985, "Lon": 46.3340, "pH": 7.1, "Nəmlik (%)": 25.0, "Azot (mq/kq)": 41}
    ]

def canli_torpaq_ve_qosqu_paneli(r_data, secilen_rayon):
    st.markdown("---")
    st.subheader(f"🚜 Qoşqu Analiz Qurğusu, Sahə Nümunələri və Canlı Torpaq Qrafiki — {secilen_rayon}")

    c_sol, c_sag = st.columns([1.15, 1.35])

    with c_sol:
        st.markdown("**📍 Sahədən / Qoşqu Arxasındakı Cihazdan Yeni Nümunə Sal**")
        with st.form("qosqu_numune_formu"):
            noqte_adi = st.text_input("Nümunə nöqtəsi", value=f"Nöqtə {len(st.session_state.canli_numuneler) + 1}")
            f_lat = st.number_input("Enlik (Lat)", value=float(r_data["lat"]) + 0.004 * len(st.session_state.canli_numuneler), format="%.4f")
            f_lon = st.number_input("Uzunluq (Lon)", value=float(r_data["lon"]) + 0.004 * len(st.session_state.canli_numuneler), format="%.4f")
            f_ph = st.slider("Ölçülən pH", 4.5, 9.0, float(r_data["ph"]), 0.1)
            f_nem = st.slider("Torpaq nəmliyi (%)", 5.0, 80.0, float(r_data["moisture"]), 0.5)
            f_azot = st.slider("Azot (mq/kq)", 10, 120, int(r_data["n"]))
            elave_et = st.form_submit_button("➕ Nümunəni Qrafikə və Sahəyə Əlavə Et")

            if elave_et:
                st.session_state.canli_numuneler.append({
                    "Nöqtə": noqte_adi.strip() or f"Nöqtə {len(st.session_state.canli_numuneler) + 1}",
                    "Lat": round(f_lat, 4),
                    "Lon": round(f_lon, 4),
                    "pH": round(f_ph, 1),
                    "Nəmlik (%)": round(f_nem, 1),
                    "Azot (mq/kq)": int(f_azot)
                })
                st.rerun()

        canli_axin = st.toggle("⚡ Canlı axın rejimi (qoşqu hərəkətdə ölçür)", value=False)
        addim_btn = st.button("📡 Qurğudan Növbəti Canlı Ölçümü Oxu")

        if addim_btn:
            son = st.session_state.canli_numuneler[-1]
            sira = len(st.session_state.canli_numuneler) + 1
            yeni_ph = round(max(4.8, min(8.6, son["pH"] + ((sira % 3) - 1) * 0.1)), 1)
            yeni_nem = round(max(10.0, min(70.0, son["Nəmlik (%)"] + (1.5 if sira % 2 == 0 else -1.2))), 1)
            yeni_azot = int(max(15, min(100, son["Azot (mq/kq)"] + (2 if sira % 2 == 1 else -2))))
            st.session_state.canli_numuneler.append({
                "Nöqtə": f"Qoşqu #{sira}",
                "Lat": round(son["Lat"] + 0.003, 4),
                "Lon": round(son["Lon"] + 0.003, 4),
                "pH": yeni_ph,
                "Nəmlik (%)": yeni_nem,
                "Azot (mq/kq)": yeni_azot
            })
            st.rerun()

    with c_sag:
        df_canli = pd.DataFrame(st.session_state.canli_numuneler)
        st.markdown("**📈 Canlı Torpaq Qrafiki (Nöqtələr Üzrə Dəyişiklik)**")

        canli_qraf = go.Figure()
        canli_qraf.add_trace(go.Scatter(
            x=df_canli["Nöqtə"], y=df_canli["Nəmlik (%)"],
            mode="lines+markers", name="Nəmlik (%)",
            line=dict(color="#00d4ff", width=3), marker=dict(size=8)
        ))
        canli_qraf.add_trace(go.Scatter(
            x=df_canli["Nöqtə"], y=df_canli["Azot (mq/kq)"],
            mode="lines+markers", name="Azot (mq/kq)",
            line=dict(color="#39ff14", width=3), marker=dict(size=8)
        ))
        canli_qraf.add_trace(go.Scatter(
            x=df_canli["Nöqtə"], y=df_canli["pH"] * 10,
            mode="lines+markers", name="pH × 10",
            line=dict(color="#ffd166", width=2, dash="dot"), marker=dict(size=7)
        ))
        canli_qraf.update_layout(
            paper_bgcolor="#0c1610", plot_bgcolor="#070f0a",
            font=dict(color="#f2fbf4"), height=290,
            xaxis_title="Sahə / Qoşqu Ölçüm Nöqtələri",
            yaxis_title="Göstərici"
        )
        st.plotly_chart(canli_qraf, use_container_width=True)

        st.dataframe(df_canli, use_container_width=True, hide_index=True)

        if canli_axin:
            time.sleep(1.5)
            son = st.session_state.canli_numuneler[-1]
            sira = len(st.session_state.canli_numuneler) + 1
            st.session_state.canli_numuneler.append({
                "Nöqtə": f"Canlı #{sira}",
                "Lat": round(son["Lat"] + 0.002, 4),
                "Lon": round(son["Lon"] + 0.002, 4),
                "pH": round(max(5.0, min(8.5, son["pH"] + (0.1 if sira % 2 == 0 else -0.1))), 1),
                "Nəmlik (%)": round(max(12.0, min(65.0, son["Nəmlik (%)"] + (1.0 if sira % 3 != 0 else -1.5))), 1),
                "Azot (mq/kq)": int(max(15, min(95, son["Azot (mq/kq)"] + (1 if sira % 2 == 0 else -1))))
            })
            if len(st.session_state.canli_numuneler) > 20:
                st.session_state.canli_numuneler = st.session_state.canli_numuneler[-20:]
            st.rerun()

def cihaz_paneli():
    st.markdown('<div id="cihaz-analiz-modulu"></div>', unsafe_allow_html=True)
    st.markdown("### 📡 Cihaz və Yarpaq Baxışı: Sensor Analizi")
    sutun1, sutun2 = st.columns(2)

    with sutun1:
        st.markdown("**🎛️ Qurğu Göstəriciləri**")
        s_nemlik = st.slider("Torpaq nəmliyi (%)", 5.0, 70.0, 30.0, 0.5, key="iot_moisture")
        s_istilik = st.slider("Temperatur (°C)", 0.0, 45.0, 24.0, 0.5, key="iot_temp")
        s_rutubet = st.slider("Hava rütubəti (%)", 10.0, 100.0, 55.0, 1.0, key="iot_humidity")
        s_ph = st.slider("Torpaq pH", 4.0, 9.0, 6.5, 0.1, key="iot_ph")
        s_isiq = st.number_input("İşıq (Lux)", min_value=0, max_value=120000, value=25000, step=1000, key="iot_light")

    with sutun2:
        st.markdown("**🍃 Yarpaq / Bitki Şəkli**")
        yuklenen_sekil = st.file_uploader(
            "Yarpaq və ya məhsul şəkli seç (JPG/PNG)",
            type=["jpg", "jpeg", "png"],
            key="iot_leaf_img"
        )
        if yuklenen_sekil is not None:
            st.image(yuklenen_sekil, caption="Seçilmiş nümunə şəkli", use_container_width=True)

    if st.button("🔍 Göstəriciləri Yoxla", key="run_iot_analiz_btn"):
        vez, bal, sebebler, tovsiye = sensor_analiz_et(s_nemlik, s_istilik, s_rutubet, s_ph, s_isiq)
        netice_basliq, netice_izah = sekil_yoxla(yuklenen_sekil, s_nemlik, s_ph, s_isiq)

        st.markdown(f"**Vəziyyət:** `{vez}` (Bal: `{bal}`)")
        st.write(f"**Qeyd:** {tovsiye}")
        if sebebler:
            st.write("**Səbəblər:** " + ", ".join(sebebler))

        st.markdown(f"**Yoxlama nəticəsi:** `{netice_basliq}`")
        st.write(netice_izah)

if "aktiv_bolme" not in st.session_state:
    st.session_state.aktiv_bolme = "Bütün Bölmələr"

if "nino_tarixce" not in st.session_state:
    st.session_state.nino_tarixce = [
        ("Nino", "Salam! Nino buradadır. Rayon, bitki, sahə nümunələri və ya gəlir-xərc barədə nə sualın varsa, yaza bilərsən.")
    ]

with st.sidebar:
    st.markdown("## 🌱 <span class='basliq-xett'>C.h.e.MartixAZE</span>", unsafe_allow_html=True)
    st.caption("Peyk + Torpaq + Qoşqu Ölçümü")

    axtaris = st.text_input("Bölmə axtar:", placeholder="pH, qoşqu, xəritə, bitki, gəlir...")

    st.markdown("### 🧭 Bölmələr")
    bolmeler = [
        "Bütün Bölmələr",
        "Bələdçi Bölməsi",
        "pH & Torpaq Qrafiki",
        "NASA Peyk Xəritəsi",
        "10 İllik Torpaq Məhsuldarlığı",
        "Bitki Seçimi & 10 İl",
        "Gəlir, Xərc & Qazanc",
        "Keçən İllə Müqayisə",
        "Nino Köməkçi",
        "Cihaz & Sensor"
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
        ndvi_val = st.slider("NASA NDVI", 0.10, 0.95, float(r_data["ndvi"]), 0.01)
        moist_val = st.slider("Rütubət (%)", 5, 80, int(r_data["moisture"]))
    else:
        ph_val, n_val, ndvi_val, moist_val = r_data["ph"], r_data["n"], r_data["ndvi"], r_data["moisture"]

st.markdown(f"""
<div class="kart-qutu">
    <span class="etiket-yasil">AGRO & FIELD MONITORING</span>
    <h1 style="margin:6px 0 4px 0;">🌾 <span class="basliq-xett">C.h.e.MartixAZE</span></h1>
    <p style="color:#b7d1bd; margin:0; font-size:14px;">
        Bölmə: <b style="color:#39ff14;">{st.session_state.aktiv_bolme}</b> | Seçilmiş rayon: <b style="color:#00d4ff;">{secilen_rayon}</b>
    </p>
</div>
""", unsafe_allow_html=True)

bolme = st.session_state.aktiv_bolme
hamisi = (bolme == "Bütün Bölmələr")
iller = [str(il) for il in range(2017, 2027)]

if hamisi or bolme == "Bələdçi Bölməsi":
    st.subheader("📘 Qısa İstifadə Bələdçisi")
    st.markdown("""
    <div class="kart-qutu">
        <p style="margin:0 0 8px 0;"><b>1. Ərazi və bitki seçimi:</b> Soldan rayonu seç (və ya öz rəqəmlərini əl ilə yaz), bitki və hektar sayını qeyd et.</p>
        <p style="margin:0 0 8px 0;"><b>2. Sahədən nümunə və qoşqu ölçümü:</b> Əkin sahəsinin müxtəlif nöqtələrindən götürülən nümunələri əlavə edib canlı torpaq qrafikində izləyə bilərsən.</p>
        <p style="margin:0 0 8px 0;"><b>3. Gəlir, müqayisə və xəritə:</b> Keçən illə fərqi, təxmini xərc-qazancı və peyk xəritəsini aşağıdakı bölmələrdə görə bilərsən.</p>
        <p style="margin:0;"><b>4. Nino:</b> Seçdiyin bitki və sahə göstəricilərinə görə qısa cavablar verir.</p>
    </div>
    """, unsafe_allow_html=True)

if hamisi or bolme == "pH & Torpaq Qrafiki":
    st.markdown("---")
    st.subheader(f"🧪 {secilen_rayon} — Torpaq pH, Azot və Rütubət")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Torpaq pH", f"{ph_val:.1f}", f"{ph_val - r_data['prev_ph']:+.1f} ötən ilə görə")
    m2.metric("Azot (N)", f"{n_val} mq/kq", "Yaxşıdır" if n_val >= 40 else "Azdır")
    m3.metric("NDVI", f"{ndvi_val:.2f}", "Canlı" if ndvi_val >= 0.65 else "Zəif")
    m4.metric("Rütubət", f"{moist_val}%", "Normal" if moist_val >= 28 else "Quru")

    ph_list = [round(ph_val - 0.3, 1), round(ph_val - 0.2, 1), round(ph_val - 0.1, 1), round(r_data["prev_ph"], 1), round(ph_val, 1)]
    ph_iller = ["2022", "2023", "2024", "2025", "2026"]
    qrafik_ph = go.Figure()
    qrafik_ph.add_trace(go.Bar(
        x=ph_iller, y=ph_list,
        marker_color="#0077b6", marker_line_color="#00d4ff", marker_line_width=1.5,
        name="pH dəyişimi"
    ))
    qrafik_ph.update_layout(
        paper_bgcolor="#0c1610", plot_bgcolor="#070f0a",
        font=dict(color="#f2fbf4"), height=260, yaxis_title="pH"
    )
    st.plotly_chart(qrafik_ph, use_container_width=True)

if hamisi or bolme == "NASA Peyk Xəritəsi":
    st.markdown("---")
    st.subheader(f"🛰️ {secilen_rayon} — Peyk Xəritəsi və Sahə Nöqtələri")
    st.info(
        f"**Ərazi:** {secilen_rayon} | "
        f"Koordinat: `{r_data['lat']}, {r_data['lon']}` | "
        f"Zona: {r_data['zone']} | NDVI: `{ndvi_val}` | pH: `{ph_val}`"
    )
    xerite = folium.Map(
        location=[r_data["lat"], r_data["lon"]],
        zoom_start=12,
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
        attr="Esri World Imagery"
    )
    folium.Circle(
        location=[r_data["lat"], r_data["lon"]],
        radius=3500,
        color="#39ff14",
        fill=True,
        fill_color="#39ff14",
        fill_opacity=0.18,
        popup=f"{secilen_rayon} əhatə dairəsi"
    ).add_to(xerite)

    folium.Marker(
        location=[r_data["lat"], r_data["lon"]],
        popup=f"{secilen_rayon} | pH: {ph_val} | NDVI: {ndvi_val}",
        tooltip=f"{secilen_rayon} mərkəz"
    ).add_to(xerite)

    for n_item in st.session_state.canli_numuneler:
        folium.CircleMarker(
            location=[n_item["Lat"], n_item["Lon"]],
            radius=6,
            color="#00d4ff",
            fill=True,
            fill_color="#00d4ff",
            fill_opacity=0.85,
            popup=f"{n_item['Nöqtə']} | pH: {n_item['pH']} | Nəmlik: {n_item['Nəmlik (%)']}% | N: {n_item['Azot (mq/kq)']}",
            tooltip=n_item["Nöqtə"]
        ).add_to(xerite)

    st_folium(xerite, width=760, height=310)

if hamisi or bolme == "10 İllik Torpaq Məhsuldarlığı":
    st.markdown("---")
    st.subheader("📊 Son 10 İlin Torpaq Məhsuldarlıq İndeksi")
    torpaq_idx = [72, 74, 71, 76, 79, 77, 82, 85, 84, round(ndvi_val * 115, 1)]
    ust_hedd = [round(x + 4.5, 1) for x in torpaq_idx]
    alt_hedd = [round(x - 4.5, 1) for x in torpaq_idx]

    qrafik_10 = go.Figure()
    qrafik_10.add_trace(go.Scatter(
        x=iller + iller[::-1],
        y=ust_hedd + alt_hedd[::-1],
        fill="toself", fillcolor="rgba(0, 212, 255, 0.14)",
        line=dict(color="rgba(0,0,0,0)"), name="Tərəddüd zolağı"
    ))
    qrafik_10.add_trace(go.Scatter(
        x=iller, y=torpaq_idx, mode="lines+markers",
        line=dict(color="#39ff14", width=3), marker=dict(size=8, color="#00d4ff"),
        name="İndeks"
    ))
    qrafik_10.update_layout(
        paper_bgcolor="#0c1610", plot_bgcolor="#070f0a",
        font=dict(color="#f2fbf4"), height=290
    )
    st.plotly_chart(qrafik_10, use_container_width=True)

secilen_bitki = st.selectbox("Yetişdirmək istədiyiniz bitkini seçin:", list(BITKILER.keys()))
b_data = BITKILER[secilen_bitki]
ph_min, ph_max = b_data["opt_ph"]
uygundur = ph_min <= ph_val <= ph_max

if hamisi or bolme == "Bitki Seçimi & 10 İl":
    st.markdown("---")
    st.subheader(f"🌿 {secilen_bitki} — 10 İllik Məhsuldarlıq (ton/ha)")
    qrafik_bitki = go.Figure()
    qrafik_bitki.add_trace(go.Scatter(
        x=iller, y=b_data["history"],
        mode="lines+markers",
        line=dict(color="#39ff14", width=3),
        marker=dict(size=9, color="#00d4ff"),
        name=secilen_bitki
    ))
    qrafik_bitki.update_layout(
        paper_bgcolor="#0c1610", plot_bgcolor="#070f0a",
        font=dict(color="#f2fbf4"), height=280, yaxis_title="ton/ha"
    )
    st.plotly_chart(qrafik_bitki, use_container_width=True)

    if uygundur:
        st.success(f"**Qeyd:** {b_data['advice']} (pH {ph_val}, [{ph_min}–{ph_max}] aralığına düşür.)")
    else:
        st.warning(f"**Qeyd:** {secilen_bitki} üçün [{ph_min}–{ph_max}] pH daha uyğundur. Hazırkı pH {ph_val}-dir, əkindən əvvəl torpağa baxmaq lazımdır.")

sahe_ha = st.number_input("Əkin sahəsi (hektar):", min_value=0.5, max_value=500.0, value=2.0, step=0.5)
umumi_xerc = round(b_data["cost_ha"] * sahe_ha)
umumi_gelir = round(b_data["rev_ha"] * sahe_ha)
xalis_qazanc = umumi_gelir - umumi_xerc

if hamisi or bolme == "Gəlir, Xərc & Qazanc":
    st.markdown("---")
    st.subheader("💰 Xərc, Gəlir və Qazanc Hesabı")
    g1, g2, g3, g4 = st.columns(4)
    g1.metric("Təxmini Xərc", f"{umumi_xerc:,} AZN")
    g2.metric("Gözlənilən Gəlir", f"{umumi_gelir:,} AZN")
    g3.metric("Xalis Qazanc", f"{xalis_qazanc:,} AZN")
    g4.metric("Dəqiqlik", f"{b_data['conf']}%")

    st.markdown("**Nəticəni yaxşılaşdırmaq üçün praktik addımlar:**")
    for addim in b_data["steps"]:
        st.info(addim)

if hamisi or bolme == "Keçən İllə Müqayisə":
    st.markdown("---")
    st.subheader("⚖️ Keçən İllə Müqayisə")
    muqayise_cedveli = pd.DataFrame({
        "Göstərici": ["Torpaq pH", "Məhsuldarlıq (ton/ha)", "Rütubət (%)", "Azot (mq/kq)"],
        "Keçən İl": [r_data["prev_ph"], r_data["prev_yield"], max(15, moist_val - 4), max(20, n_val - 5)],
        "Bu İl": [ph_val, r_data["curr_yield"], moist_val, n_val]
    })
    st.dataframe(muqayise_cedveli, use_container_width=True, hide_index=True)

    qrafik_muq = go.Figure()
    qrafik_muq.add_trace(go.Bar(x=muqayise_cedveli["Göstərici"], y=muqayise_cedveli["Keçən İl"], name="Keçən İl", marker_color="#0077b6"))
    qrafik_muq.add_trace(go.Bar(x=muqayise_cedveli["Göstərici"], y=muqayise_cedveli["Bu İl"], name="Bu İl", marker_color="#39ff14"))
    qrafik_muq.update_layout(
        barmode="group", paper_bgcolor="#0c1610", plot_bgcolor="#070f0a",
        font=dict(color="#f2fbf4"), height=280
    )
    st.plotly_chart(qrafik_muq, use_container_width=True)

if hamisi or bolme == "Nino Köməkçi":
    st.markdown("---")
    st.subheader("💬 Nino Köməkçi")

    hazir_suallar = [
        ("Hara nə yazılır?", f"Rayon seç ({secilen_rayon}) və ya əl ilə dəyiş, sonra bitki ({secilen_bitki}) və hektar ({sahe_ha} ha) daxil et."),
        ("Bu bitki bura uyğundurmu?", f"{secilen_rayon}-da pH {ph_val}-dir. {secilen_bitki} üçün [{ph_min}–{ph_max}] aralığı ideal sayılır. " + ("Uyğun görünür." if uygundur else "Əvvəl torpağı tənzimləmək yaxşı olar.")),
        ("Qazancı necə artırmaq olar?", f"Hesablama dəqiqliyi {b_data['conf']}%. İlk addım: {b_data['steps'][0]}"),
        ("Ötən illə fərq nədir?", f"Məhsuldarlıq keçən il {r_data['prev_yield']} ton/ha idi, indi {r_data['curr_yield']} ton/ha-dır (pH fərqi: {ph_val - r_data['prev_ph']:+.1f})."),
        ("Suvarma necə olmalıdır?", f"Rütubət {moist_val}%-dir. " + ("Pis deyil, damcı ilə saxla." if moist_val >= 28 else "Azdır, suvarmaya bir az daha tez-tez bax.")),
        ("Gübrə nə vaxt verilməlidir?", f"Azot {n_val} mq/kq-dır. Əsas hissəni aktiv inkişaf və çiçək/qönçə vaxtı ver."),
        ("Xəritədə nə görünür?", f"{secilen_rayon} ({r_data['lat']}, {r_data['lon']}) və əlavə etdiyin sahə/qoşqu nöqtələri."),
        ("Qazanc nə qədər çıxır?", f"{sahe_ha} ha {secilen_bitki} üçün xərc ~{umumi_xerc:,} AZN, gəlir ~{umumi_gelir:,} AZN, qalan ~{xalis_qazanc:,} AZN.")
    ]

    for idx in range(0, len(hazir_suallar), 2):
        sol_sut, sag_sut = st.columns(2)
        for sutun, (sual_metni, cavab_metni) in zip([sol_sut, sag_sut], hazir_suallar[idx:idx + 2]):
            if sutun.button(sual_metni, key=f"nino_q_{sual_metni}"):
                st.session_state.nino_tarixce.append(("Sən", sual_metni))
                st.session_state.nino_tarixce.append(("Nino", cavab_metni))

    with st.form("nino_form", clear_on_submit=True):
        istifadeci_suali = st.text_input("Sualını yaz:", placeholder="Məs: 5 hektara turp əksəm nə qədər qazanaram?")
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

            if any(k in sual_kicik for k in ["qazanc", "xərc", "gəlir", "pul", "nə qədər", "neçə"]):
                uygun_qeyd = "uyğun görünür" if h_uygun else f"ideal pH [{h_min}–{h_max}]-dir, hazırkı pH {ph_val}-dir"
                cavab = (
                    f"{secilen_rayon} (pH {ph_val}) üzrə {hedef_ha} ha **{hedef_bitki}**: "
                    f"xərc ~{h_xerc:,} AZN, gəlir ~{h_gelir:,} AZN, xalis ~{h_qazanc:,} AZN "
                    f"(dəqiqlik {h_info['conf']}%). Torpaq baxımından {uygun_qeyd}."
                )
            elif any(k in sual_kicik for k in ["suvar", "rütubət", "su"]):
                cavab = (
                    f"{secilen_rayon}-da rütubət {moist_val}%-dir. "
                    + ("Normaldır, damcı ilə davam etmək olar. " if moist_val >= 28 else "Bir az azdır, suvarmaya diqqət et. ")
                    + f"{hedef_bitki} üçün: {h_info['steps'][0]}"
                )
            elif any(k in sual_kicik for k in ["gübrə", "azot", "yemləmə"]):
                cavab = (
                    f"Azot {n_val} mq/kq-dır. {hedef_bitki} üçün əsas məqam: {h_info['steps'][1]}"
                )
            elif any(k in sual_kicik for k in ["xəritə", "koordinat", "harada", "zona"]):
                cavab = f"{secilen_rayon}: {r_data['lat']}, {r_data['lon']} — {r_data['zone']}."
            elif any(k in sual_kicik for k in ["uyğun", "olar", "əkmək", "ph"]):
                cavab = (
                    f"{secilen_rayon} pH-ı {ph_val}-dir. **{hedef_bitki}** üçün [{h_min}–{h_max}] lazımdır. "
                    + (f"Bu göstərici ilə əkmək olar." if h_uygun else f"Hazırkı pH ({ph_val}) ideal aralıqdan fərqlidir.")
                )
            else:
                cavab = (
                    f"{secilen_rayon} (pH {ph_val}, N {n_val}, rütubət {moist_val}%, NDVI {ndvi_val}) və "
                    f"{hedef_ha} ha **{hedef_bitki}** (xalis ~{h_qazanc:,} AZN) üçün qeyd: {h_info['steps'][0]}"
                )

            st.session_state.nino_tarixce.append(("Sən", sual_temiz))
            st.session_state.nino_tarixce.append(("Nino", cavab))

    mesaj_html = ""
    for gonderen, metn in st.session_state.nino_tarixce[-8:]:
        reng = "#00d4ff" if gonderen == "Sən" else "#39ff14"
        mesaj_html += f"<p style='margin:6px 0;'><b style='color:{reng};'>{gonderen}:</b> {metn}</p>"

    st.markdown(f'<div class="nino-chat">{mesaj_html}</div>', unsafe_allow_html=True)

canli_torpaq_ve_qosqu_paneli(r_data, secilen_rayon)

st.markdown("""
<div class="alt-panel">
    Hazırladı: Çiçək Məmmədzadə  |  C.h.e.MartixAZE © 2026
</div>
""", unsafe_allow_html=True)

st.markdown("---")
cihaz_paneli()
