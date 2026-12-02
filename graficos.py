"""
Geração de gráficos interativos com Plotly a partir das análises do analise.py.
Cada função devolve um dicionário pronto para ser enviado como JSON pela API.
"""
import json

import plotly.graph_objects as go

from analise import vendas_por_unidade


def faturamento_por_unidade():
    """Monta um gráfico de barras com o faturamento de cada unidade."""
    dados = vendas_por_unidade()

    # Extrai listas puras do Python para os eixos X e Y
    unidades = [item["unidade"] for item in dados]
    faturamentos = [float(item["faturamento"]) for item in dados]

    fig = go.Figure(
        data=[
            go.Bar(
                x=unidades,
                y=faturamentos,
                marker_color="#0030D6",
                hovertemplate="<b>%{x}</b><br>Faturamento: R$ %{y:,.2f}<extra></extra>",
            )
        ]
    )

    fig.update_layout(
        margin=dict(l=55, r=16, t=12, b=36),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, system-ui, sans-serif", size=11, color="#4B5563"),
        xaxis=dict(showgrid=False, fixedrange=True),
        yaxis=dict(
            gridcolor="#F0F2F5",
            tickprefix="R$ ",
            separatethousands=True,
            fixedrange=True,
        ),
        height=240,
    )

    # Converte a figura Plotly para dicionário JSON puro
    return json.loads(fig.to_json())


# Mapeia o nome da URL /api/graficos/{nome} para a função geradora
GRAFICOS_DISPONIVEIS = {
    "faturamento-por-unidade": faturamento_por_unidade,
    "faturamento_por_unidade": faturamento_por_unidade,
}
