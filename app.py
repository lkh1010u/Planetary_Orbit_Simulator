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
    st.header("⚙️ 시뮬레이터 제어")
    selected_name = st.selectbox("중심 천체 선택", list(CELESTIAL_DATA.keys()), index=0)

    st.divider()
    speed_factor = st.slider(
        "초기 공전 속도 배율 (v)",
        min_value=0.1,
        max_value=2.0,
        value=1.0,
        step=0.05,
        help="1.0x가 안정적인 원 궤도입니다. 너무 낮으면 충돌하고, 너무 높으면(1.42x 이상) 궤도를 이탈합니다!",
    )
    show_orbit = st.checkbox("기준 원궤도 표시", value=True)
    show_trail = st.checkbox("실제 이동 궤적(잔상) 표시", value=True)

    st.divider()
    if speed_factor < 0.7:
        st.error("⚠️ 속도가 너무 느립니다!\n중력을 이기지 못하고 **충돌**합니다.")
    elif speed_factor >= 1.41:
        st.warning("🚀 탈출 속도에 도달!\n위성(행성)이 **궤도를 이탈**합니다.")
    elif 0.95 <= speed_factor <= 1.05:
        st.success("✅ **안정적인 등속 원운동**\n중력과 원심력이 완벽히 균형을 이룹니다.")
    else:
        st.info("🔄 **타원 궤도 운동**\n속도 변화에 따라 궤도가 찌그러집니다.")

center = CELESTIAL_DATA[selected_name]
is_saturn = selected_name == "토성 (Saturn)"

# 메인 상단 타이틀
st.title(f"🪐 태양계 중력·공전 시뮬레이터 — {selected_name}")
st.markdown(f"**{center['desc']}**")

# HTML5 Canvas 기반 60fps 실시간 물리 시뮬레이터
payload = {
    "centerName": selected_name.split(" ")[0],
    "centerColor": center["color"],
    "centerRadius": center["radius"],
    "isSaturn": is_saturn,
    "satellites": center["satellites"],
    "speedFactor": speed_factor,
    "showOrbit": show_orbit,
    "showTrail": show_trail,
}
payload_json = json.dumps(payload, ensure_ascii=False)

html_code = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8" />
<style>
  body {{
    margin: 0;
    background: #05070f;
    color: #fff;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    overflow: hidden;
  }}
  .wrap {{
    position: relative;
    width: 100%;
    height: 600px;
    border: 1px solid #232b47;
    border-radius: 12px;
    overflow: hidden;
    background: radial-gradient(circle at center, #0e1326 0%, #05070f 75%);
  }}
  canvas {{
    display: block;
    width: 100%;
    height: 100%;
  }}
  .controls {{
    position: absolute;
    bottom: 14px;
    left: 50%;
    transform: translateX(-50%);
    display: flex;
    gap: 10px;
    background: rgba(15, 20, 38, 0.85);
    padding: 8px 14px;
    border-radius: 30px;
    border: 1px solid #303c63;
  }}
  button {{
    background: #1f2847;
    color: #f0f2f6;
    border: 1px solid #3e4e82;
    padding: 6px 14px;
    border-radius: 20px;
    cursor: pointer;
    font-size: 13px;
    font-weight: 600;
  }}
  button:hover {{
    background: #2f3c6b;
  }}
  .hud {{
    position: absolute;
    top: 12px;
    left: 16px;
    font-size: 13px;
    color: #cdd6f4;
    background: rgba(10, 14, 28, 0.7);
    padding: 8px 12px;
    border-radius: 8px;
    border: 1px solid #263052;
  }}
</style>
</head>
<body>
<div class="wrap">
  <canvas id="space"></canvas>
  <div class="hud" id="hud">상태: 시뮬레이션 실행 중 | 속도 배율: {speed_factor:.2f}x</div>
  <div class="controls">
    <button id="toggleBtn">⏸️ 일시정지</button>
    <button id="resetBtn">🔄 다시 발사</button>
  </div>
</div>

<script>
const config = {payload_json};
const canvas = document.getElementById("space");
const ctx = canvas.getContext("2d");
const hud = document.getElementById("hud");

let W = 0, H = 0, CX = 0, CY = 0;
function resize() {{
  const rect = canvas.parentElement.getBoundingClientRect();
  W = rect.width;
  H = rect.height;
  canvas.width = W;
  canvas.height = H;
  CX = W / 2;
  CY = H / 2;
}}
resize();
window.addEventListener("resize", resize);

// 배경 별 생성
const stars = Array.from({{length: 140}}, () => ({{
  x: Math.random(),
  y: Math.random(),
  r: Math.random() * 1.4 + 0.3,
  a: Math.random() * 0.6 + 0.3
}}));

// 중력 상수 (시각화 스케일)
const GM = 12000;
let bodies = [];
let running = true;

function initBodies() {{
  bodies = config.satellites.map((s, i) => {{
    const angle = (i * Math.PI * 2) / config.satellites.length;
    const x = s.r * Math.cos(angle);
    const y = s.r * Math.sin(angle);
    // 안정 원궤도 속도 v = sqrt(GM / r)
    const vCircular = Math.sqrt(GM / s.r);
    const v = vCircular * config.speedFactor;
    // 접선 방향 초기 속도
    const vx = -v * Math.sin(angle);
    const vy = v * Math.cos(angle);
    return {{
      ...s,
      x, y, vx, vy,
      status: "orbit", // orbit | crashed | escaped
      trail: []
    }};
  }});
}}
initBodies();

document.getElementById("toggleBtn").addEventListener("click", () => {{
  running = !running;
  document.getElementById("toggleBtn").textContent = running ? "⏸️ 일시정지" : "▶️ 재생";
}});

document.getElementById("resetBtn").addEventListener("click", () => {{
  initBodies();
  running = true;
  document.getElementById("toggleBtn").textContent = "⏸️ 일시정지";
}});

function stepPhysics() {{
  const substeps = 4;
  const dt = 0.25 / substeps;

  for (let b of bodies) {{
    if (b.status !== "orbit") continue;

    for (let k = 0; k < substeps; k++) {{
      const distSq = b.x * b.x + b.y * b.y;
      const dist = Math.sqrt(distSq);

      // 충돌 판정
      if (dist <= config.centerRadius + b.size * 0.7) {{
        b.status = "crashed";
        b.vx = 0;
        b.vy = 0;
        break;
      }}

      // 궤도 이탈 판정
      if (dist > Math.max(W, H) * 0.65) {{
        b.status = "escaped";
        break;
      }}

      // 만유인력 가속도: a = -GM / r^2 (방향 벡터 포함)
      const acc = -GM / (distSq * dist);
      const ax = acc * b.x;
      const ay = acc * b.y;

      b.vx += ax * dt;
      b.vy += ay * dt;
      b.x += b.vx * dt;
      b.y += b.vy * dt;
    }}

    if (config.showTrail) {{
      b.trail.push({{x: b.x, y: b.y}});
      if (b.trail.length > 140) b.trail.shift();
    }}
  }}
}}

function draw() {{
  ctx.clearRect(0, 0, W, H);

  // 배경 별
  for (let st of stars) {{
    ctx.fillStyle = `rgba(255,255,255,${{st.a}})`;
    ctx.beginPath();
    ctx.arc(st.x * W, st.y * H, st.r, 0, Math.PI * 2);
    ctx.fill();
  }}

  // 기준 원궤도선
  if (config.showOrbit) {{
    ctx.save();
    ctx.strokeStyle = "rgba(255, 255, 255, 0.14)";
    ctx.setLineDash([4, 6]);
    ctx.lineWidth = 1;
    for (let s of config.satellites) {{
      ctx.beginPath();
      ctx.arc(CX, CY, s.r, 0, Math.PI * 2);
      ctx.stroke();
    }}
    ctx.restore();
  }}

  // 토성 고리
  if (config.isSaturn) {{
    ctx.save();
    ctx.strokeStyle = "rgba(245, 215, 142, 0.55)";
    ctx.lineWidth = 6;
    ctx.beginPath();
    ctx.ellipse(CX, CY, config.centerRadius + 20, config.centerRadius * 0.42, -0.25, 0, Math.PI * 2);
    ctx.stroke();
    ctx.restore();
  }}

  // 중심 천체
  const grad = ctx.createRadialGradient(CX - 5, CY - 5, 4, CX, CY, config.centerRadius + 10);
  grad.addColorStop(0, "#ffffff");
  grad.addColorStop(0.25, config.centerColor);
  grad.addColorStop(1, "rgba(0,0,0,0)");
  ctx.fillStyle = grad;
  ctx.beginPath();
  ctx.arc(CX, CY, config.centerRadius + 10, 0, Math.PI * 2);
  ctx.fill();

  ctx.fillStyle = config.centerColor;
  ctx.beginPath();
  ctx.arc(CX, CY, config.centerRadius, 0, Math.PI * 2);
  ctx.fill();

  ctx.fillStyle = "#ffffff";
  ctx.font = "bold 13px sans-serif";
  ctx.textAlign = "center";
  ctx.fillText(config.centerName, CX, CY + config.centerRadius + 18);

  // 위성/행성 궤적 및 본체
  let crashedCount = 0;
  let escapedCount = 0;

  for (let b of bodies) {{
    if (b.status === "crashed") crashedCount++;
    if (b.status === "escaped") escapedCount++;

    if (config.showTrail && b.trail.length > 1) {{
      ctx.strokeStyle = b.color;
      ctx.globalAlpha = 0.45;
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.moveTo(CX + b.trail[0].x, CY + b.trail[0].y);
      for (let p of b.trail) {{
        ctx.lineTo(CX + p.x, CY + p.y);
      }}
      ctx.stroke();
      ctx.globalAlpha = 1.0;
    }}

    if (b.status !== "escaped") {{
      ctx.fillStyle = b.status === "crashed" ? "#ff4d4d" : b.color;
      ctx.beginPath();
      ctx.arc(CX + b.x, CY + b.y, b.size, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = b.status === "crashed" ? "#ff8080" : "#e6ecff";
      ctx.font = "12px sans-serif";
      const label = b.status === "crashed" ? `${{b.name}} (충돌!)` : b.name;
      ctx.fillText(label, CX + b.x, CY + b.y - b.size - 6);
    }}
  }}

  hud.textContent = `속도 배율: ${{config.speedFactor.toFixed(2)}}x  |  충돌: ${{crashedCount}}  |  궤도 이탈: ${{escapedCount}}`;
}}

function loop() {{
  if (running) stepPhysics();
  draw();
  requestAnimationFrame(loop);
}}
loop();
</script>
</body>
</html>
"""

components.html(html_code, height=610)

# 하단 중력 정보 및 과학 원리 설명
st.divider()
st.subheader(f"🔬 {selected_name}의 중력 정보")

c1, c2, c3 = st.columns(3)
c1.metric("표면 중력 가속도 (g)", center["gravity_ms2"])
c2.metric("지구 대비 중력", center["gravity_ratio"])
c3.metric("질량 (M)", center["mass"])

st.markdown(
    """
### 💡 왜 특정 속도에서만 안정적으로 공전할까요?
모든 행성과 위성은 서로 끌어당기는 **만유인력(중력)**의 영향을 받습니다.
$$F = G \\frac{M m}{r^2}$$
* **$G$:** 만유인력 상수
* **$M$:** 중심 천체(태양 또는 행성)의 질량
* **$m$:** 위성(또는 행성)의 질량
* **$r$:** 두 천체 사이의 거리

위성이 안쪽으로 떨어지지 않고 원 궤도를 유지하려면 **중력이 구심력 역할**을 해야 하므로, 아래의 **안정 공전 속도**가 필요합니다.
$$v_{\\text{원}} = \\sqrt{\\frac{GM}{r}}$$

* **속도가 너무 느릴 때 ($v < v_{\\text{원}}$):** 중력이 더 강하게 끌어당겨 궤도가 안쪽으로 무너지며 **충돌**합니다.
* **속도가 적당할 때 ($v = v_{\\text{원}}$):** 끊임없이 떨어지지만 곡률을 따라 계속 비껴가며 **안정적인 원·타원 궤도**를 유지합니다.
* **속도가 너무 빠를 때 ($v \\ge \\sqrt{2}\\,v_{\\text{원}} \\approx 1.41\\,v_{\\text{원}}$):** 탈출 속도를 넘어 중력을 뿌리치고 우주 밖으로 **궤도를 이탈**합니다.
"""
)
