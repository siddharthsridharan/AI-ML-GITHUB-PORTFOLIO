"""Plotly charts used by the dashboard."""

from __future__ import annotations

from typing import Any

import plotly.graph_objects as go

BLUE, ORANGE, INK, MUTED = "#257de0", "#f47230", "#191919", "#666666"
NAMES = {
    "grade_rule": "Grade rule",
    "logistic_regression": "Logistic Regression",
    "random_forest": "Random Forest",
    "neural_network": "Neural network",
}
FEATURES = {"G1": "First-period grade", "failures": "Past failures"}


def _style(figure: go.Figure, x_title: str, y_title: str, height: int = 340) -> go.Figure:
    figure.update_layout(
        barmode="stack",
        bargap=0.3,
        height=height,
        margin={"l": 10, "r": 30, "t": 40, "b": 10},
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        font={"color": INK, "size": 14},
        legend={"orientation": "h", "y": 1.02, "yanchor": "bottom", "x": 0, "traceorder": "normal"},
    )
    axis = {"title_font": {"color": MUTED}, "tickfont": {"color": MUTED}, "zeroline": False}
    figure.update_xaxes(title=x_title, showgrid=False, **axis)
    figure.update_yaxes(title=y_title, gridcolor="#ececec", **axis)
    figure.update_traces(marker_line={"color": "#ffffff", "width": 2})
    return figure


def grade_distribution(counts: dict[str, int], pass_mark: int = 10) -> go.Figure:
    """Number of students at each final grade."""
    grades = {int(grade): count for grade, count in counts.items()}
    figure = go.Figure()
    for name, color, low, high in (
        (f"Below {pass_mark}", ORANGE, 0, pass_mark),
        (f"{pass_mark} or above", BLUE, pass_mark, 21),
    ):
        x = list(range(low, high))
        figure.add_bar(
            x=x,
            y=[grades.get(grade, 0) for grade in x],
            name=name,
            marker_color=color,
            hovertemplate="Final grade %{x}: %{y} students<extra></extra>",
        )
    return _style(figure, "Final grade (0-20)", "Students")


def share_by_first_grade(rows: list[dict[str, Any]]) -> go.Figure:
    """Share of each first-grade band that finished below the pass mark."""
    share = [row["below_pass_mark"] / row["students"] for row in rows]
    figure = go.Figure(
        go.Bar(
            x=[row["first_grade"] for row in rows],
            y=share,
            marker_color=BLUE,
            text=[f"{value:.0%}" for value in share],
            textposition="outside",
            cliponaxis=False,
            customdata=[[row["below_pass_mark"], row["students"]] for row in rows],
            hovertemplate="Grade %{x}: %{customdata[0]} of %{customdata[1]}<extra></extra>",
        )
    )
    _style(figure, "First-period grade", "Finished below 10")
    figure.update_xaxes(type="category")
    return figure.update_yaxes(tickformat=".0%", range=[0, 1])


def flagged_students(rows: list[dict[str, Any]]) -> go.Figure:
    """Useful and unnecessary check-ins for each method."""
    labels = [NAMES[row["model"]] for row in rows]
    figure = go.Figure()
    for name, key, color, ink in (
        ("Finished below 10", "correctly_flagged", ORANGE, INK),
        ("Finished at 10 or above", "unnecessary_checks", BLUE, "#ffffff"),
    ):
        values = [row[key] for row in rows]
        figure.add_bar(
            y=labels,
            x=values,
            name=name,
            orientation="h",
            marker_color=color,
            text=values,
            textposition="inside",
            insidetextanchor="middle",
            textangle=0,
            textfont_color=ink,
            hovertemplate="%{y}: %{x} students<extra>" + name + "</extra>",
        )
    _style(figure, "Students flagged", "", 300)
    figure.update_xaxes(showgrid=True, gridcolor="#ececec")
    return figure.update_yaxes(autorange="reversed", showgrid=False, tickfont_color=INK)


def importance(values: dict[str, float]) -> go.Figure:
    """F1 lost when each input is shuffled."""
    ordered = sorted(values.items(), key=lambda item: item[1])
    figure = go.Figure(
        go.Bar(
            y=[FEATURES.get(name, name) for name, _ in ordered],
            x=[value for _, value in ordered],
            orientation="h",
            marker_color=BLUE,
            text=[f"{value:.2f}" for _, value in ordered],
            textposition="outside",
            cliponaxis=False,
            hovertemplate="%{y}: F1 falls by %{x:.3f}<extra></extra>",
        )
    )
    _style(figure, "Average drop in F1 when shuffled", "", 220)
    return figure.update_yaxes(showgrid=False, tickfont_color=INK)
