import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Solar Orbit Lab",
    page_icon="🪐",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp { background-color: #090b14; color: #f0f2f6; }
    div[data-testid="stMetric"] {
        background-color: #14192d;
        border: 1px solid #2b3559;
        padding: 12px 16px;
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

CELESTIAL_DATA = {
    "태양 (Sun)": {
        "color": "#ffbb33",
        "radius": 26,
        "mass": "1.99e30 kg",
        "g": "274.0 m/s²",
        "ratio": "지구의 약 27.9배",
        "desc": "태양계 질량의 99.8%를 차지하는 항성으로 8개 행성을 붙잡습니다.",
        "sats": [
            {"name": "수성", "r": 55, "size": 4, "color": "#a8a8a8"},
            {"name": "금성", "r": 80, "size": 6, "color": "#e6be8a"},
            {"name": "지구", "r": 108, "size": 7, "color": "#4da6ff"},
            {"name": "화성", "r": 136, "size": 5, "color": "#ff6b4a"},
            {"name": "목성", "r": 175, "size": 12, "color": "#e3a869"},
            {"name": "토성", "r": 212, "size": 10, "color": "#f5d78e"},
            {"name": "천왕성", "r": 244, "size": 8, "color": "#7de3f4"},
            {"name": "해왕성", "r": 274, "size": 8, "color": "#4b70dd"},
        ],
    },
    "수성 (Mercury)": {
        "color": "#a8a8a8",
        "radius": 20,
        "mass": "3.30e23 kg",
        "g": "3.70 m/s²",
        "ratio": "지구의 약 0.38배",
        "desc": "태양에 가장 가까운 행성입니다. 가상 탐사선으로 실험해 보세요.",
        "sats": [
            {"name": "탐사선", "r": 115, "size": 6, "color": "#d9d9d9"},
        ],
    },
    "금성 (Venus)": {
        "color": "#e6be8a",
        "radius": 22,
        "mass": "4.87e24 kg",
        "g": "8.87 m/s²",
        "ratio": "지구의 약 0.90배",
        "desc": "지구와 크기가 비슷한 행성입니다. 가상 탐사선으로 실험해 보세요.",
        "sats": [
            {"name": "탐사선", "r": 125, "size": 6, "color": "#ffe0b3"},
        ],
    },
    "지구 (Earth)": {
        "color": "#4da6ff",
        "radius": 24,
        "mass": "5.97e24 kg",
        "g": "9.81 m/s²",
        "ratio": "기준 (1.0배)",
        "desc": "달과 인공위성이 중력과 원심력의 균형 속에서 공전하는 행성입니다.",
        "sats": [
            {"name": "달", "r": 145, "size": 9, "color": "#d9d9d9"},
        ],
    },
    "화성 (Mars)": {
        "color": "#ff6b4a",
        "radius": 21,
        "mass": "6.42e23 kg",
        "g": "3.71 m/s²",
        "ratio": "지구의 약 0.38배",
        "desc": "포보스와 데이모스라는 두 개의 작은 위성을 거느리고 있습니다.",
        "sats": [
            {"name": "포보스", "r": 100, "size": 5, "color": "#c9a89d"},
            {"name": "데이모스", "r": 175, "size": 4, "color": "#b0a295"},
        ],
    },
    "목성 (Jupiter)": {
        "color": "#e3a869",
        "radius": 30,
        "mass": "1.90e27 kg",
        "g": "24.79 m/s²",
        "ratio": "지구의 약 2.53배",
        "desc": "태양계에서 가장 무거운 행성으로 갈릴레이 4대 위성이 돕니다.",
        "sats": [
