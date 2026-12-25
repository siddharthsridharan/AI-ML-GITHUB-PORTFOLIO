"""Plotly charts used by the dashboard."""

from __future__ import annotations

import plotly.graph_objects as go

BLUE, ORANGE, INK, MUTED = "#257de0", "#f47230", "#191919", "#666666"


def _style(figure: go.Figure, height: int) -> go.Figure:
    figure.update_layout(
        height=height,
        margin={"l": 10, "r": 20, "t": 40, "b": 10},
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        font={"color": INK, "size": 14},
        legend={"orientation": "h", "y": 1.02, "yanchor": "bottom", "x": 0},
    )
    figure.update_xaxes(title_font_color=MUTED, showgrid=False, zeroline=False)
    figure.update_yaxes(title_font_color=MUTED, gridcolor="#ececec", zeroline=False)
    return figure


def recognised(validation: dict[str, float], test: dict[str, float]) -> go.Figure:
    """Share of each class recognised in validation and test images."""
    figure = go.Figure()
    for name, row, color, ink in (
        ("Validation", validation, BLUE, "#ffffff"),
        ("Test", test, ORANGE, INK),
    ):
        values = [row["specificity"], row["sensitivity"]]
        figure.add_bar(
            x=["Normal images", "Pneumonia images"],
            y=values,
            name=name,
            marker={"color": color, "line": {"color": "#ffffff", "width": 2}},
            text=[f"{value:.0%}" for value in values],
            textposition="inside",
            textfont_color=ink,
            hovertemplate="%{x}: %{y:.1%} recognised<extra>" + name + "</extra>",
        )
    _style(figure, 340).update_layout(bargap=0.4)
    return figure.update_yaxes(title="Correctly recognised", range=[0, 1], tickformat=".0%")


def confusion(row: dict[str, int]) -> go.Figure:
    """Counts of dataset labels against predictions."""
    counts = [
        [row["true_normal"], row["false_alarms"]],
        [row["missed_pneumonia"], row["found_pneumonia"]],
    ]
    figure = go.Figure(
        go.Heatmap(
            z=counts,
            x=["Predicted normal", "Predicted pneumonia"],
            y=["Normal", "Pneumonia"],
            colorscale=[[0, "#eef5fd"], [1, "#8dbbef"]],
            showscale=False,
            xgap=2,
            ygap=2,
            texttemplate="%{z}",
            textfont={"size": 22, "color": INK},
            hovertemplate="Labelled %{y}, %{x}: %{z} images<extra></extra>",
        )
    )
    _style(figure, 340).update_xaxes(side="top")
    return figure.update_yaxes(autorange="reversed", showgrid=False)


def training_history(history: dict[str, list[float]]) -> go.Figure:
    """Training and validation loss after each epoch."""
    figure = go.Figure()
    for name, key, color in (
        ("Training", "training_loss", BLUE),
        ("Validation", "validation_loss", ORANGE),
    ):
        values = history[key]
        figure.add_scatter(
            x=list(range(1, len(values) + 1)),
            y=values,
            name=name,
            mode="lines",
            line={"color": color, "width": 2},
            hovertemplate="%{y:.3f}",
        )
    _style(figure, 340).update_layout(hovermode="x unified")
    figure.update_xaxes(title="Epoch")
    return figure.update_yaxes(title="Loss (lower is better)", rangemode="tozero")
