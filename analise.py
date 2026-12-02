"""
Análises estatísticas com Pandas e NumPy sobre clientes.json e pedidos.json.
Cada função devolve dicionários/listas com tipos nativos do Python,
prontos para serem convertidos em JSON pela API.
"""
import json
import os

import numpy as np
import pandas as pd

PASTA = os.path.dirname(os.path.abspath(__file__))


def carregar_pedidos():
    """Lê pedidos.json e devolve um DataFrame com a data convertida."""
    with open(os.path.join(PASTA, "pedidos.json"), encoding="utf-8") as f:
        df = pd.DataFrame(json.load(f))
    df["data_hora"] = pd.to_datetime(df["data_hora"], format="%d/%m/%Y %H:%M:%S")
    return df


def resumo_vendas():
    """KPIs gerais: total vendido, nº de pedidos, ticket médio e estatísticas do valor dos pedidos."""
    df = carregar_pedidos()
    if df.empty:
        return {"total_vendido": 0, "pedidos": 0, "ticket_medio": 0}

    totais = df["total"].to_numpy()
    return {
        "total_vendido": round(float(totais.sum()), 2),
        "pedidos": int(len(df)),
        "ticket_medio": round(float(np.mean(totais)), 2),
        "mediana": round(float(np.median(totais)), 2),
        "desvio_padrao": round(float(np.std(totais)), 2),
        "p90": round(float(np.percentile(totais, 90)), 2),
        "por_tipo": {k: round(float(v), 2) for k, v in df.groupby("tipo")["total"].sum().items()},
    }


def vendas_por_unidade():
    """Faturamento, pedidos e ticket médio de cada unidade, da que mais vende para a que menos vende."""
    df = carregar_pedidos()
    if df.empty:
        return []
    tabela = (
        df.groupby("unidade")["total"]
        .agg(faturamento="sum", pedidos="count", ticket_medio="mean")
        .round(2)
        .sort_values("faturamento", ascending=False)
        .reset_index()
    )
    return [
        {
            "unidade": r.unidade,
            "faturamento": float(r.faturamento),
            "pedidos": int(r.pedidos),
            "ticket_medio": float(r.ticket_medio),
        }
        for r in tabela.itertuples()
    ]


def ranking_clientes(limite_vip=2000, top=10):
    """Top clientes por gasto total. Quem passa de `limite_vip` reais é VIP (np.where)."""
    pedidos = carregar_pedidos()
    if pedidos.empty:
        return []
    with open(os.path.join(PASTA, "clientes.json"), encoding="utf-8") as f:
        clientes = pd.DataFrame(json.load(f))

    gasto = pedidos.groupby("cpf_cliente")["total"].agg(gasto_total="sum", pedidos="count").reset_index()
    df = gasto.merge(clientes[["cpf", "nome", "bairro"]], left_on="cpf_cliente", right_on="cpf")
    df["nivel"] = np.where(df["gasto_total"] > limite_vip, "VIP", "Regular")
    df["gasto_total"] = df["gasto_total"].round(2)

    colunas = ["nome", "bairro", "pedidos", "gasto_total", "nivel"]
    return df.sort_values("gasto_total", ascending=False).head(top)[colunas].to_dict("records")


def taxa_de_entrega_arrecadada():
    """
    Analisa a taxa de serviço cobrada nos pedidos (campo 'taxa' do JSON).

    Responde:
      - Quanto entrou no total de taxa (soma de todos os valores de 'taxa')
      - Quantos pedidos tiveram taxa cobrada (taxa > 0)
      - Quantos pedidos ficaram com taxa = 0 (entrega grátis / sem cobrança)
      - Valor médio da taxa nos pedidos que pagaram
      - Detalhamento por tipo de pedido (mesa, delivery, balcão): total e média de taxa
    """
    df = carregar_pedidos()

    # Caso a base esteja vazia, devolve zeros sem dar erro
    if df.empty:
        return {
            "total_taxa_arrecadada": 0.0,
            "pedidos_com_taxa": 0,
            "pedidos_sem_taxa": 0,
            "taxa_media_cobrada": 0.0,
            "por_tipo": [],
        }

    # Garante que a coluna existe; se não existir, assume zero para todos
    if "taxa" not in df.columns:
        df["taxa"] = 0.0

    # Converte a coluna para float do NumPy para cálculos seguros
    taxas = df["taxa"].fillna(0).to_numpy(dtype=float)

    # Máscara booleana: True onde a taxa foi cobrada (> 0)
    cobrados = taxas > 0

    # Valor médio somente entre os pedidos que realmente pagaram taxa
    taxa_media = float(np.mean(taxas[cobrados])) if cobrados.any() else 0.0

    # Detalhamento por tipo: soma e média de taxa de cada canal (mesa, delivery, balcão)
    por_tipo = (
        df.groupby("tipo")["taxa"]
        .agg(total_taxa="sum", media_taxa="mean", pedidos="count")
        .round(2)
        .reset_index()
    )
    por_tipo_lista = [
        {
            "tipo": r.tipo,
            "total_taxa": float(r.total_taxa),
            "media_taxa": float(r.media_taxa),
            "pedidos": int(r.pedidos),
        }
        for r in por_tipo.itertuples()
    ]

    return {
        "total_taxa_arrecadada": round(float(taxas.sum()), 2),
        "pedidos_com_taxa": int(cobrados.sum()),
        "pedidos_sem_taxa": int((~cobrados).sum()),
        "taxa_media_cobrada": round(taxa_media, 2),
        "por_tipo": por_tipo_lista,
    }


def receita_por_tipo_e_unidade():
    """
    Cruza o faturamento por unidade e tipo de pedido (mesa, balcão, delivery)
    usando pivot_table e identifica qual unidade fatura mais em cada canal.
    """
    df = carregar_pedidos()
    canais = ["mesa", "balcão", "delivery"]

    # Trata o caso de base vazia sem gerar erro
    if df.empty:
        return {
            "lideres": {c: {"unidade": None, "faturamento": 0.0} for c in canais},
            "unidades": [],
        }

    # Monta a tabela dinâmica somando o campo 'total' por unidade e tipo
    tabela = pd.pivot_table(
        df,
        values="total",
        index="unidade",
        columns="tipo",
        aggfunc="sum",
        fill_value=0.0,
    )

    # Garante a presença de todos os canais esperados mesmo se algum não tiver vendas
    for canal in canais:
        if canal not in tabela.columns:
            tabela[canal] = 0.0

    tabela = tabela[canais].round(2)

    # Soma os canais por linha com NumPy para obter o total geral de cada unidade
    totais_unidade = np.sum(tabela.to_numpy(dtype=float), axis=1)
    tabela["total_geral"] = np.round(totais_unidade, 2)
    tabela = tabela.sort_values("total_geral", ascending=False)

    # Descobre qual unidade lidera cada canal usando np.argmax
    lideres = {}
    for canal in canais:
        valores = tabela[canal].to_numpy(dtype=float)
        idx_max = int(np.argmax(valores))
        lideres[canal] = {
            "unidade": str(tabela.index[idx_max]),
            "faturamento": round(float(valores[idx_max]), 2),
        }

    unidades = [
        {
            "unidade": str(unidade),
            "mesa": round(float(row["mesa"]), 2),
            "balcão": round(float(row["balcão"]), 2),
            "delivery": round(float(row["delivery"]), 2),
            "total": round(float(row["total_geral"]), 2),
        }
        for unidade, row in tabela.iterrows()
    ]

    return {
        "lideres": lideres,
        "unidades": unidades,
    }


if __name__ == "__main__":
    print(json.dumps(resumo_vendas(), ensure_ascii=False, indent=2))
    print(json.dumps(vendas_por_unidade(), ensure_ascii=False, indent=2))
    print(json.dumps(ranking_clientes(), ensure_ascii=False, indent=2, default=int))
    print(json.dumps(taxa_de_entrega_arrecadada(), ensure_ascii=False, indent=2))
    print(json.dumps(receita_por_tipo_e_unidade(), ensure_ascii=False, indent=2))
