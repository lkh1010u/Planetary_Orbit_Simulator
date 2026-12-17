import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="태양계 중력·공전 시뮬레이터",
    page_icon="🪐",
    layout="wide",
)

# 어두운 우주 배경 CSS
st.markdown(
    """
    <style>
    .stApp {
        background-color: #090b14;
        color: #f0f2f6;
    }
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

# 태양 및 태양계 행성 데이터
CELESTIAL_DATA = {
    "태양 (Sun)": {
        "color": "#ffbb33",
        "radius": 26,
        "mass": "1.99 × 10³⁰ kg",
        "gravity_ms2": "274.0 m/s²",
        "gravity_ratio": "지구의 약 27.9배",
        "desc": "태양계 전체 질량의 99.8%를 차지하는 거대한 항성으로, 강력한 중력으로 8개 행성을 붙잡고 있습니다.",
        "satellites": [
            {"name": "수성", "r": 55, "size": 4, "color": "#a8a8a8", "period": "88일"},
            {"name": "금성", "r": 80, "size": 6, "color": "#e6be8a", "period": "225일"},
            {"name": "지구", "r": 108, "size": 7, "color": "#4da6ff", "period": "365일"},
            {"name": "화성", "r": 136, "size": 5, "color": "#ff6b4a", "period": "687일"},
            {"name": "목성", "r": 175, "size": 12, "color": "#e3a869", "period": "11.9년"},
            {"name": "토성", "r": 212, "size": 10, "color": "#f5d78e", "period": "29.5년"},
            {"name": "천왕성", "r": 244, "size": 8, "color": "#7de3f4", "period": "84년"},
            {"name": "해왕성", "r": 274, "size": 8, "color": "#4b70dd", "period": "165년"},
        ],
    },
    "수성 (Mercury)": {
        "color": "#a8a8a8",
        "radius": 20,
        "mass": "3.30 × 10²³ kg",
        "gravity_ms2": "3.7 m/s²",
        "gravity_ratio": "지구의 약 0.38배",
        "desc": "태양에 가장 가까운 작은 행성입니다. 실제 자연 위성은 없지만, 가상 탐사 위성을 띄워 중력을 실험해 볼 수 있습니다.",
        "satellites": [
            {"name": "가상 탐사선(베피콜롬보)", "r": 115, "size": 6, "color": "#d9d9d9", "period": "가상 궤도"},
        ],
    },
    "금성 (Venus)": {
        "color": "#e6be8a",
        "radius": 22,
        "mass": "4.87 × 10²⁴ kg",
        "gravity_ms2": "8.87 m/s²",
        "gravity_ratio": "지구의 약 0.90배",
        "desc": "지구와 크기와 중력이 가장 비슷한 행성입니다. 실제 자연 위성은 없으며 가상 궤도선을 띄워 실험할 수 있습니다.",
        "satellites": [
            {"name": "가상 탐사선(아카츠키)", "r": 125, "size": 6, "color": "#ffe0b3", "period": "가상 궤도"},
        ],
    },
    "지구 (Earth)": {
        "color": "#4da6ff",
        "radius": 24,
        "mass": "5.97 × 10²⁴ kg",
        "gravity_ms2": "9.81 m/s²",
        "gravity_ratio": "기준 (1.0배)",
        "desc": "우리가 살아가는 푸른 행성으로, 달을 비롯한 수많은 인공위성이 중력과 원심력의 균형 속에서 공전합니다.",
        "satellites": [
            {"name": "달 (Moon)", "r": 145, "size": 9, "color": "#d9d9d9", "period": "27.3일"},
        ],
    },
    "화성 (Mars)": {
        "color": "#ff6b4a",
        "radius": 21,
        "mass": "6.42 × 10²³ kg",
        "gravity_ms2": "3.71 m/s²",
        "gravity_ratio": "지구의 약 0.38배",
        "desc": "붉은 행성 화성은 포보스와 데이모스라는 두 개의 작은 위성을 거느리고 있습니다.",
        "satellites": [
            {"name": "포보스", "r": 100, "size": 5, "color": "#c9a89d", "period": "7.6시간"},
            {"name": "데이모스", "r": 175, "size": 4, "color": "#b0a295", "period": "30.3시간"},
        ],
    },
    "목성 (Jupiter)": {
        "color": "#e3a869",
        "radius": 30,
        "mass": "1.90 × 10²⁷ kg",
        "gravity_ms2": "24.79 m/s²",
        "gravity_ratio": "지구의 약 2.53배",
        "desc": "태양계에서 가장 크고 무거운 행성으로, 강력한 중력으로 갈릴레이 4대 위성을 단단히 붙잡고 있습니다.",
        "satellites": [
            {"name": "이오", "r": 95, "size": 6, "color": "#f4d03f", "period": "1.77일"},
            {"name": "유로파", "r": 135, "size": 6, "color": "#a9cce3", "period": "3.55일"},
            {"name": "가니메데", "r": 180, "size": 9, "color": "#bfc9ca", "period": "7.15일"},
            {"name": "칼리스토", "r": 230, "size": 8, "color": "#808b96", "period": "16.7일"},
        ],
    },
    "토성 (Saturn)": {
        "color": "#f5d78e",
        "radius": 26,
        "mass": "5.68 × 10²⁶ kg",
        "gravity_ms2": "10.44 m/s²",
        "gravity_ratio": "지구의 약 1.06배",
        "desc": "아름다운 고리를 가진 행성으로, 타이탄·엔셀라두스 같은 개성 있는 위성들이 공전합니다.",
        "satellites": [
            {"name": "엔셀라두스", "r": 100, "size": 5, "color": "#eaf2f8", "period": "1.37일"},
            {"name": "테티스", "r": 135, "size": 6, "color": "#d5dbdb", "period": "1.89일"},
            {"name": "레아", "r": 175, "size": 7, "color": "#aeb6bf", "period": "4.52일"},
            {"name": "타이탄", "r": 225, "size": 9, "color": "#f0b27a", "period": "15.9일"},
        ],
    },
    "천왕성 (Uranus)": {
        "color": "#7de3f4",
        "radius": 24,
        "mass": "8.68 × 10²⁵ kg",
        "gravity_ms2": "8.69 m/s²",
        "gravity_ratio": "지구의 약 0.89배",
        "desc": "청록색으로 빛나는 얼음 거대 행성으로, 자전축이 옆으로 누워 있는 것이 특징입니다.",
        "satellites": [
            {"name": "미란다", "r": 100, "size": 5, "color": "#d0e4e8", "period": "1.41일"},
            {"name": "티타니아", "r": 165, "size": 7, "color": "#a8c7cf", "period": "8.71일"},
            {"name": "오베론", "r": 215, "size": 7, "color": "#89a3ab", "period": "13.5일"},
        ],
    },
    "해왕성 (Neptune)": {
        "color": "#4b70dd",
        "radius": 24,
        "mass": "1.02 × 10²⁶ kg",
        "gravity_ms2": "11.15 m/s²",
        "gravity_ratio": "지구의 약 1.14배",
        "desc": "태양계 가장 바깥쪽의 푸른 행성으로, 강한 바람이 불며 대표 위성 트리톤이 역행 공전합니다.",
        "satellites": [
            {"name": "프로테우스", "r": 110, "size": 5, "color": "#9db4d6", "period": "1.12일"},
            {"name": "트리톤", "r": 190, "size": 8, "color": "#c2d4ea", "period": "5.88일"},
        ],
    },
}

# 사이드바 설정
with st.sidebar:
    st.header("⚙️ 시뮬레이터 설정")
    selected_name = st.selectbox("중심 천체 선택", list(CELESTIAL_DATA.keys()), index=0)

    st.divider()
    show_orbit = st.checkbox("기준 원궤도 표시", value=True)
    show_trail = st.checkbox("실제 이동 궤적(잔상) 표시", value=True)

    st.divider()
    st.caption(
        "💡 **사용
