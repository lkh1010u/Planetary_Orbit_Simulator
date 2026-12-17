import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(
    page_title="행성별 위성 공전 시뮬레이터",
    page_icon="🪐",
    layout="wide",
)

# 어두운 우주 배경 커스텀 CSS
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0b0d17;
        color: #f0f2f6;
    }
    div[data-testid="stMetric"] {
        background-color: #161b2e;
        border: 1px solid #2d375a;
        padding: 12px 16px;
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# 2. 행성 및 위성 데이터
PLANET_DATA = {
    "지구": {
        "color": "#4da6ff",
        "size": 32,
        "mass": "5.97 × 10²⁴ kg",
        "radius_km": "6,371 km",
        "desc": "생명체가 살아가는 푸른 행성으로, 1개의 큰 자연 위성(달)을 가지고 있습니다.",
        "satellites": [
            {
                "name": "달 (Moon)",
                "r": 2.2,
                "period_days": 27.3,
                "speed": 1.0,
                "size": 12,
                "color": "#d9d9d9",
                "feature": "지구의 조석 간만(밀물·썰물)을 일으킴",
            }
        ],
    },
    "화성": {
        "color": "#ff6b4a",
        "size": 26,
        "mass": "6.42 × 10²³ kg",
        "radius_km": "3,390 km",
        "desc": "붉은 행성으로 불리며, 소행성이 포획된 것으로 추정되는 작은 위성 2개를 가지고 있습니다.",
        "satellites": [
            {
                "name": "포보스 (Phobos)",
                "r": 1.5,
                "period_days": 0.32,
                "speed": 3.0,
                "size": 9,
                "color": "#c9a89d",
                "feature": "화성 표면에서 매우 가깝고 빠르게 공전함",
            },
            {
                "name": "데이모스 (Deimos)",
                "r": 2.8,
                "period_days": 1.26,
                "speed": 1.5,
                "size": 8,
                "color": "#b0a295",
                "feature": "포보스보다 멀고 작은 불규칙 모양의 위성",
            },
        ],
    },
    "목성": {
        "color": "#e3a869",
        "size": 42,
        "mass": "1.90 × 10²⁷ kg",
        "radius_km": "69,911 km",
        "desc": "태양계에서 가장 큰 행성으로, 갈릴레이가 발견한 4대 위성을 비롯해 수많은 위성이 있습니다.",
        "satellites": [
            {
                "name": "이오 (Io)",
                "r": 1.7,
                "period_days": 1.77,
                "speed": 4.0,
                "size": 11,
                "color": "#f4d03f",
                "feature": "태양계에서 화산 활동이 가장 활발함",
            },
            {
                "name": "유로파 (Europa)",
                "r": 2.3,
                "period_days": 3.55,
                "speed": 2.5,
                "size": 10,
                "color": "#a9cce3",
                "feature": "두꺼운 얼음 지각 아래 거대한 바다가 존재할 가능성",
            },
            {
                "name": "가니메데 (Ganymede)",
                "r": 3.0,
                "period_days": 7.15,
                "speed": 1.5,
                "size": 15,
                "color": "#bfc9ca",
                "feature": "태양계에서 가장 큰 위성 (수성보다 큼)",
            },
            {
                "name": "칼리스토 (Callisto)",
                "r": 3.8,
                "period_days": 16.69,
                "speed": 1.0,
                "size": 13,
                "color": "#808b96",
                "feature": "오래된 충돌 구덩이(크레이터)가 매우 많음",
            },
        ],
    },
    "토성": {
        "color": "#f5d78e",
        "size": 38,
        "mass": "5.68 × 10²⁶ kg",
        "radius_km": "58,232 km",
        "desc": "아름다운 얼음 고리를 가진 행성으로, 두꺼운 대기를 가진 타이탄 등 개성 있는 위성들이 돕니다.",
        "satellites": [
            {
                "name": "엔셀라두스 (Enceladus)",
                "r": 1.8,
                "period_days": 1.37,
                "speed": 3.5,
                "size": 9,
                "color": "#eaf2f8",
                "feature": "남극에서 얼음 물기둥(간헐천)을 뿜어냄",
            },
            {
                "name": "테티스 (Tethys)",
                "r": 2.3,
                "period_days": 1.89,
                "speed": 2.5,
                "size": 10,
                "color": "#d5dbdb",
                "feature": "대부분 얼음으로 이루어진 밝은 위성",
            },
            {
                "name": "레아 (Rhea)",
                "r": 2.9,
                "period_days": 4.52,
                "speed": 1.5,
                "size": 11,
                "color": "#aeb6bf",
                "feature": "토성에서 두 번째로 큰 위성",
            },
            {
                "name": "타이탄 (Titan)",
                "r": 3.9,
                "period_days": 15.95,
                "speed": 1.0,
                "size": 15,
                "color": "#f0b27a",
                "feature": "짙은 질소 대기와 메탄 강·바다가 존재함",
            },
        ],
    },
}

# 3. 사이드바 설정
with st.sidebar:
    st.header("⚙️ 시뮬레이터 설정")

    selected_planet = st.selectbox(
        "행성 선택",
        list(PLANET_DATA.keys()),
        index=2,
    )

    st.divider()
    speed = st.slider("공전 속도 (프레임 속도)", min_value=0.5, max_value=3.0, value=1.0, step=0.1)
    show_orbit = st.checkbox("공전 궤도선 표시 (원의 방정식)", value=True)
    show_labels = st.checkbox("위성 이름 표시", value=True)

    st.divider()
    st.caption(
        "💡 **수학 원리**\n"
        "각 위성의 위치는 삼각함수로 계산됩니다:\n"
        "- $x = r \\cos(\\theta)$\n"
        "- $y = r \\sin(\\theta)$\n\n"
        "그래프 아래의 **▶️ 재생 / ⏸️ 정지** 버튼을 눌러 공전을 관찰하세요!"
    )

planet = PLANET_DATA[selected_planet]
satellites = planet["satellites"]
max_r = max(s["r"] for s in satellites) + 0.8

# 4. 메인 화면 상단
st.title(f"🪐 행성별 위성 공전 시뮬레이터 — {selected_planet}")
st.markdown(f"**{planet['desc']}**  \n아래 그래프의 **▶️ 재생** 버튼을 누르면 위성들이 공전합니다.")

@st.cache_data
def generate_stars(num_stars=150):
    rng = np.random.default_rng(42)
    return rng.uniform(-6, 6, num_stars), rng.uniform(-6, 6, num_stars)

star_x, star_y = generate_stars()

# 5. Plotly 애니메이션 프레임 생성
num_frames = 120
t_values = np.linspace(0, 2 * np.pi, num_frames)

base_traces = [
    go.Scatter(
        x=star_x,
        y=star_y,
        mode="markers",
        marker=dict(size=2, color="rgba(255,255,255,0.6)"),
        hoverinfo="skip",
        showlegend=False,
    )
]

if show_orbit:
    theta_circle = np.linspace(0, 2 * np.pi, 100)
    for sat in satellites:
        r = sat["r"]
        base_traces.append(
            go.Scatter(
                x=r * np.cos(theta_circle),
                y=r * np.sin(theta_circle),
                mode="lines",
                line=dict(color="rgba(255, 255, 255, 0.25)", width=1, dash="dot"),
                hoverinfo="skip",
                showlegend=False,
            )
        )

if selected_planet == "토성":
    theta_ring = np.linspace(0, 2 * np.pi, 100)
    base_traces.append(
        go.Scatter(
            x=0.85 * np.cos(theta_ring),
            y=0.35 * np.sin(theta_ring),
            mode="lines",
            line=dict(color="rgba(245, 215, 142, 0.6)", width=4),
            hoverinfo="skip",
            showlegend=False,
        )
    )

# 중심 행성
base_traces.append(
    go.Scatter(
        x=[0],
        y=[0],
        mode="markers+text",
        marker=dict(size=planet["size"], color=planet["color"], line=dict(width=2, color="white")),
        text=[selected_planet],
        textposition="bottom center",
        textfont=dict(color="white", size=14),
        name=selected_planet,
        hovertemplate=f"<b>{selected_planet}</b><br>질량: {planet['mass']}<extra></extra>",
    )
)

# 위성 초기 위치
sat_trace_indices = []
for i, sat in enumerate(satellites):
    phase_offset = i * (np.pi / 2)
    x0 = sat["r"] * np.cos(phase_offset)
    y0 = sat["r"] * np.sin(phase_offset)
    sat_trace_indices.append(len(base_traces))
    base_traces.append(
        go.Scatter(
            x=[x0],
            y=[y0],
            mode="markers+text" if show_labels else "markers",
            marker=dict(size=sat["size"], color=sat["color"], line=dict(width=1, color="black")),
            text=[sat["name"].split(" ")[0]],
            textposition="top center",
            textfont=dict(color="#e0e6ed", size=12),
            name=sat["name"],
            hovertemplate=f"<b>{sat['name']}</b><br>공전 주기: {sat['period_days']}일<extra></extra>",
        )
    )

# 애니메이션 프레임 구성
frames = []
for k, t in enumerate(t_values):
    frame_data = []
    for i, sat in enumerate(satellites):
        phase_offset = i * (np.pi / 2)
        theta = sat["speed"] * t + phase_offset
        x = sat["r"] * np.cos(theta)
        y = sat["r"] * np.sin(theta)
        frame_data.append(go.Scatter(x=[x], y=[y]))
    frames.append(go.Frame(data=frame_data, traces=sat_trace_indices, name=str(k)))

frame_duration = int(60 / speed)

fig = go.Figure(data=base_traces, frames=frames)
fig.update_layout(
    plot_bgcolor="#05070e",
    paper_bgcolor="#0b0d17",
    xaxis=dict(range=[-max_r, max_r], showgrid=False, zeroline=False, showticklabels=False),
    yaxis=dict(
        range=[-max_r, max_r],
        showgrid=False,
        zeroline=False,
        showticklabels=False,
        scaleanchor="x",
        scaleratio=1,
    ),
    height=540,
    margin=dict(l=10, r=10, t=40, b=10),
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="center",
        x=0.5,
        font=dict(color="white"),
    ),
    updatemenus=[
        dict(
            type="buttons",
            showactive=False,
            x=0.5,
            xanchor="center",
            y=-0.05,
            yanchor="top",
            direction="left",
            bgcolor="#161b2e",
            font=dict(color="white"),
            buttons=[
                dict(
                    label="▶️ 재생",
                    method="animate",
                    args=[
                        None,
                        {
                            "frame": {"duration": frame_duration, "redraw": False},
                            "fromcurrent": True,
                            "transition": {"duration": 0},
                            "mode": "immediate",
                        },
                    ],
                ),
                dict(
                    label="⏸️ 정지",
                    method="animate",
                    args=[
                        [None],
                        {
                            "frame": {"duration": 0, "redraw": False},
                            "mode": "immediate",
                            "transition": {"duration": 0},
                        },
                    ],
                ),
            ],
        )
    ],
)

st.plotly_chart(fig, use_container_width=True)

# 6. 하단 데이터 요약
st.divider()
st.subheader(f"📊 {selected_planet} 및 위성 데이터")

m1, m2, m3 = st.columns(3)
m1.metric("행성 질량", planet["mass"])
m2.metric("적도 반지름", planet["radius_km"])
m3.metric("표시된 위성 수", f"{len(satellites)}개")

df = pd.DataFrame(
    [
        {
            "위성 이름": s["name"],
            "공전 주기 (일)": s["period_days"],
            "시뮬레이션 궤도 반지름 (r)": s["r"],
            "상대 공전 속도": f"{s['speed']}x",
            "주요 특징": s["feature"],
        }
        for s in satellites
    ]
)
st.dataframe(df, use_container_width=True, hide_index=True)
