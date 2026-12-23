import pandas as pd
import plotly.express as px
import streamlit as st

TITLE = "Autonomous Vehicle Perception"
SERIES = "Image-plane tracking"
QUESTION = "Can motion prediction preserve identities as vehicles cross and detections disappear?"
ACTION = "Compare 10% and 40% dropout on the same road scene and noise draws."
SUMMARY = "Watch a simulated sensor lose and reacquire three moving vehicles, then compare two tracking rules."
DATA = "Three fictional vehicles traverse a 320-pixel-wide scene for 180 frames at 10 Hz. Paths intersect. Gaussian measurement jitter and a shared uniform dropout draw perturb each detection. Vehicle 2 also disappears near the crossing."
PREP = "Compute time in seconds; mask occluded measurements and sort surviving detections by horizontal position. Only coordinate arrays enter the trackers."
METHOD = "Predict position with a constant-velocity Kalman filter, then apply one-to-one minimum-distance assignment within 18 pixels. Unmatched detections start tracks. Tracks expire after four consecutive missed frames. The last-observation baseline uses the same assignment, detections and expiry."
INSIGHT = "A low mean error can conceal lost identities because unmatched objects contribute only to match rate. Inspect all three metrics together."
LIMIT = "Scoring is a gated nearest-position comparison in a flat synthetic image plane. Ambiguous crossings can switch assignments. There is no real camera or vehicle control."
FUTURE = "Add variable object sizes and a separate camera-motion model."
DECISION = "Detection dropout"
OPTIONS = ["10% dropout", "40% dropout", "80% dropout"]
SETTING = "Sensor jitter (px std. dev.)"
RANGE = [0, 9, 3, 1]
SELECT = "object"
FILTER = "Object to inspect"
DIGITS = 2


def preview(prepared):
    return prepared


def explore(raw: pd.DataFrame):
    st.plotly_chart(
        px.scatter(
            raw, x="true_x", y="true_y", color="object", title="Simulator truth · image plane"
        )
    )


def interpret(result: dict) -> str:
    scores = result["comparison"]
    return f"The Kalman tracker matched {scores.iloc[0, 1]:.1f}% of object-frames with {scores.iloc[0, 0]:.2f} px mean error and {scores.iloc[0, 2]:.0f} switches; last-observation tracking had {scores.iloc[1, 2]:.0f} switches."
