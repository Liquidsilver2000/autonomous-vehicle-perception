import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import streamlit as st


def layers(group, trails):
    box_x, box_y = [], []
    for r in group.dropna(subset=["x"]).itertuples():
        box_x.extend([r.x - 6, r.x + 6, r.x + 6, r.x - 6, r.x - 6, None])
        box_y.extend([r.y - 3, r.y - 3, r.y + 3, r.y + 3, r.y - 3, None])
    path_x, path_y = [], []
    for _, path in trails.groupby("track"):
        path_x.extend([*path.estimate_x, None])
        path_y.extend([*path.estimate_y, None])
    return [
        go.Scatter(
            x=path_x,
            y=path_y,
            mode="lines",
            name="Recent track",
            line=dict(color="#78a9ae", dash="dot"),
        ),
        go.Scatter(x=box_x, y=box_y, mode="lines", name="Detection box", line_color="#50dfe0"),
        go.Scatter(
            x=group.true_x,
            y=group.true_y,
            mode="markers",
            name="Truth",
            marker=dict(symbol="x", size=10),
        ),
        go.Scatter(
            x=group.estimate_x,
            y=group.estimate_y,
            mode="markers+text",
            text=[
                f"T{int(r.track)} · {r.error:.1f} px" if pd.notna(r.track) else ""
                for r in group.itertuples()
            ],
            textposition="top center",
            name="Track estimate",
            marker=dict(symbol="diamond-open", size=12),
        ),
    ]


def charts(result: dict, view: pd.DataFrame, stage: str):
    stride = max(1, view.frame.nunique() // 60)
    scenes = [
        go.Frame(name=str(t), data=layers(g, view.loc[view.frame.between(t - 12, t)]))
        for t, g in view.groupby("frame")
        if t % stride == 0
    ]
    scene = go.Figure(data=scenes[0].data, frames=scenes)
    for y in (52, 79, 105, 128):
        scene.add_hline(y=y, line_dash="dash", line_color="#536779", layer="below")
    scene.update_layout(
        title="Image-plane road scene · pixels",
        xaxis_range=[0, 320],
        yaxis_range=[145, 35],
        height=420,
        showlegend=False,
        updatemenus=[
            dict(
                type="buttons",
                direction="right",
                x=0,
                y=1.15,
                xanchor="left",
                bgcolor="#18313c",
                font=dict(color="#ffffff"),
                showactive=False,
                buttons=[
                    dict(
                        label="Play",
                        method="animate",
                        args=[
                            None,
                            dict(
                                frame=dict(duration=100 * stride, redraw=True),
                                fromcurrent=True,
                                transition=dict(duration=0),
                            ),
                        ],
                    ),
                    dict(
                        label="Pause",
                        method="animate",
                        args=[[None], dict(mode="immediate", frame=dict(duration=0))],
                    ),
                ],
            )
        ],
        sliders=[
            dict(
                ticklen=2,
                font=dict(size=9),
                currentvalue=dict(prefix="Frame "),
                steps=[
                    dict(
                        label=f.name,
                        method="animate",
                        args=[
                            [f.name],
                            dict(
                                mode="immediate",
                                frame=dict(duration=0, redraw=True),
                                transition=dict(duration=0),
                            ),
                        ],
                    )
                    for f in scenes
                ],
            )
        ],
    )
    st.caption("Boxes show detections, crosses mark truth and diamonds mark estimates. Dotted lines trace recent track positions. Labels give track ID and matched error in pixels.")
    st.plotly_chart(scene)
    st.plotly_chart(
        px.line(
            view,
            x="frame",
            y="error",
            color="object",
            line_dash="object",
            title="Matched position error · pixels",
        )
    )
    if stage != "Executive overview":
        st.plotly_chart(
            px.line(
                view,
                x="estimate_x",
                y="estimate_y",
                color="object",
                line_dash="object",
                title="Scored trajectories · image coordinates",
            )
        )
