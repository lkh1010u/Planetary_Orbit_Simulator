import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Solar Orbit Lab", page_icon="🪐", layout="wide")

st.markdown("""<style>
.stApp { background-color: #090b14; color: #f0f2f6; }
div[data-testid="stMetric"] {
    background-color: #14192d;
    border: 1px solid #2b3559;
    padding: 12px 16px;
    border-radius: 10px;
}
</style>""", unsafe_allow_html=True)

DATA = {
    "태양 (Sun)": ["#ffbb33", 26, "1.99e30 kg", "274.0 m/s²", "지구의 약 27.9배", "태양계 질량의 99.8%를 차지하는 항성으로 8개 행성을 붙잡습니다.", [["수성", 55, 4, "#a8a8a8"], ["금성", 80, 6, "#e6be8a"], ["지구", 108, 7, "#4da6ff"], ["화성", 136, 5, "#ff6b4a"], ["목성", 175, 12, "#e3a869"], ["토성", 212, 10, "#f5d78e"], ["천왕성", 244, 8, "#7de3f4"], ["해왕성", 274, 8, "#4b70dd"]]],
    "수성 (Mercury)": ["#a8a8a8", 20, "3.30e23 kg", "3.70 m/s²", "지구의 약 0.38배", "태양에 가장 가까운 행성입니다. 가상 탐사선으로 실험해 보세요.", [["탐사선", 115, 6, "#d9d9d9"]]],
    "금성 (Venus)": ["#e6be8a", 22, "4.87e24 kg", "8.87 m/s²", "지구의 약 0.90배", "지구와 크기가 비슷한 행성입니다. 가상 탐사선으로 실험해 보세요.", [["탐사선", 125, 6, "#ffe0b3"]]],
    "지구 (Earth)": ["#4da6ff", 24, "5.97e24 kg", "9.81 m/s²", "기준 (1.0배)", "달과 인공위성이 중력과 원심력의 균형 속에서 공전하는 행성입니다.", [["달", 145, 9, "#d9d9d9"]]],
    "화성 (Mars)": ["#ff6b4a", 21, "6.42e23 kg", "3.71 m/s²", "지구의 약 0.38배", "포보스와 데이모스라는 두 개의 작은 위성을 거느리고 있습니다.", [["포보스", 100, 5, "#c9a89d"], ["데이모스", 175, 4, "#b0a295"]]],
    "목성 (Jupiter)": ["#e3a869", 30, "1.90e27 kg", "24.79 m/s²", "지구의 약 2.53배", "태양계에서 가장 무거운 행성으로 갈릴레이 4대 위성이 돕니다.", [["이오", 95, 6, "#f4d03f"], ["유로파", 135, 6, "#a9cce3"], ["가니메데", 180, 9, "#bfc9ca"], ["칼리스토", 230, 8, "#808b96"]]],
    "토성 (Saturn)": ["#f5d78e", 26, "5.68e26 kg", "10.44 m/s²", "지구의 약 1.06배", "아름다운 고리와 타이탄 등 다양한 위성을 가진 행성입니다.", [["엔셀라두스", 100, 5, "#eaf2f8"], ["테티스", 135, 6, "#d5dbdb"], ["레아", 175, 7, "#aeb6bf"], ["타이탄", 225, 9, "#f0b27a"]]],
    "천왕성 (Uranus)": ["#7de3f4", 24, "8.68e25 kg", "8.69 m/s²", "지구의 약 0.89배", "청록색의 얼음 거대 행성으로 미란다, 티타니아 등이 공전합니다.", [["미란다", 100, 5, "#d0e4e8"], ["티타니아", 165, 7, "#a8c7cf"], ["오베론", 215, 7, "#89a3ab"]]],
    "해왕성 (Neptune)": ["#4b70dd", 24, "1.02e26 kg", "11.15 m/s²", "지구의 약 1.14배", "태양계 가장 바깥의 행성으로 트리톤 등이 공전합니다.", [["프로테우스", 110, 5, "#9db4d6"], ["트리톤", 190, 8, "#c2d4ea"]]],
}

with st.sidebar:
    st.header("시뮬레이터 설정")
    selected = st.selectbox("중심 천체 선택", list(DATA.keys()), index=0)
    st.divider()
    show_orbit = st.checkbox("기준 원궤도 표시", value=True)
    show_trail = st.checkbox("이동 궤적 표시", value=True)
    st.divider()
    st.write("사용 팁:")
    st.write("- 아래 슬라이더로 속도를 조절하면 위치를 유지합니다.")
    st.write("- 충돌하거나 이탈하면 복귀 버튼을 누르세요.")

info = DATA[selected]
c_color, c_rad, c_mass, c_g, c_ratio, c_desc, raw_sats = info
sats = [{"name": s[0], "r": s[1], "size": s[2], "color": s[3]} for s in raw_sats]

st.title("🪐 태양계 중력·공전 시뮬레이터 - " + selected)
st.write(c_desc)

payload = {
    "centerName": selected.split(" ")[0],
    "centerColor": c_color,
    "centerRadius": c_rad,
    "isSaturn": (selected == "토성 (Saturn)"),
    "satellites": sats,
    "showOrbit": show_orbit,
    "showTrail": show_trail,
}

html = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8" />
<style>
body { margin: 0; background: #05070f; color: #fff; font-family: sans-serif; overflow: hidden; }
.wrap { position: relative; width: 100%; height: 610px; border: 1px solid #232b47; border-radius: 12px; overflow: hidden; background: radial-gradient(circle at center, #0e1326 0%, #05070f 75%); }
canvas { display: block; width: 100%; height: 100%; }
.controls { position: absolute; bottom: 14px; left: 50%; transform: translateX(-50%); display: flex; align-items: center; gap: 12px; background: rgba(15, 20, 38, 0.9); padding: 10px 18px; border-radius: 30px; border: 1px solid #303c63; white-space: nowrap; }
.slider-box { display: flex; align-items: center; gap: 8px; font-size: 13px; }
input[type="range"] { width: 160px; accent-color: #4da6ff; cursor: pointer; }
button { background: #1f2847; color: #f0f2f6; border: 1px solid #3e4e82; padding: 6px 14px; border-radius: 20px; cursor: pointer; font-size: 13px; font-weight: 600; }
.hud { position: absolute; top: 12px; left: 16px; font-size: 13px; color: #cdd6f4; background: rgba(10, 14, 28, 0.78); padding: 8px 14px; border-radius: 8px; border: 1px solid #263052; }
.status-msg { position: absolute; top: 12px; right: 16px; font-size: 13px; font-weight: 600; padding: 8px 14px; border-radius: 8px; background: rgba(20, 35, 30, 0.85); border: 1px solid #2b6b4f; color: #7ef2b8; }
</style>
</head>
<body>
<div class="wrap">
  <canvas id="space"></canvas>
  <div class="hud" id="hud">속도: 1.00x | 충돌: 0 | 이탈: 0</div>
  <div class="status-msg" id="statusMsg">안정적인 원 궤도 운동</div>
  <div class="controls">
    <div class="slider-box">
      <span>공전 속도</span>
      <input type="range" id="speedSlider" min="0.20" max="1.80" step="0.01" value="1.00" />
      <span id="speedVal" style="min-width: 44px; font-weight: bold;">1.00x</span>
    </div>
    <button id="toggleBtn">일시정지</button>
    <button id="resetBtn">복귀</button>
  </div>
</div>
<script>
const config = __PAYLOAD__;
const canvas = document.getElementById("space");
const ctx = canvas.getContext("2d");
const hud = document.getElementById("hud");
const statusMsg = document.getElementById("statusMsg");
const speedSlider = document.getElementById("speedSlider");
const speedVal = document.getElementById("speedVal");
let W = 0, H = 0, CX = 0, CY = 0;
function resize() {
  const rect = canvas.parentElement.getBoundingClientRect();
  W = rect.width; H = rect.height; canvas.width = W; canvas.height = H; CX = W / 2; CY = H / 2;
}
