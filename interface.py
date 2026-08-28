import json
import os

import pandas as pd
import streamlit as st

VALOR_DIARIA = 250


def extrair_informacoes(mensagem, tipo):
    msg = mensagem.lower()

    if tipo == "reserva":
        categoria = "reserva"
        numero_diarias = 1
        if "3 dias" in msg or "três dias" in msg:
            numero_diarias = 3
        elif "5 dias" in msg or "cinco dias" in msg:
            numero_diarias = 5
        elif "semana" in msg:
            numero_diarias = 7
    else:
        categoria = tipo
        numero_diarias = 0

    return categoria, numero_diarias


def processar_solicitacao(solicitacao):
    mensagem = solicitacao["mensagem"]
    tipo = solicitacao["tipo"]

    categoria, numero_diarias = extrair_informacoes(mensagem, tipo)

    valor_total = numero_diarias * VALOR_DIARIA if categoria == "reserva" else None
    prioritario = solicitacao.get("urgencia") == "alta"

    return {
        "id": solicitacao["id"],
        "cliente": solicitacao["cliente"],
        "categoria": categoria,
        "urgencia": solicitacao.get("urgencia", "baixa"),
        "numero_diarias": numero_diarias,
        "valor_total": valor_total,
        "prioritario": prioritario,
        "mensagem": mensagem,
    }


def carregar_relatorio():
    caminho = os.path.join(os.path.dirname(__file__), "relatorio_processado.json")
    if not os.path.exists(caminho):
        return []
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


st.set_page_config(page_title="Otimização de Processos", page_icon="📋", layout="wide")

st.title("📋 Dashboard de Solicitações de Clientes")
st.caption("Visualização das solicitações processadas e teste rápido da extração de dados.")

relatorio = carregar_relatorio()

st.subheader("📥 Nova mensagem (teste da IA)")
col1, col2 = st.columns([3, 1])
with col1:
    nova_mensagem = st.text_area(
        "Mensagem do cliente",
        placeholder="Ex.: Gostaria de reservar 3 dias para duas pessoas.",
    )
with col2:
    novo_tipo = st.selectbox("Tipo", ["reserva", "reclamacao", "duvida", "cancelamento"])
    nova_urgencia = st.selectbox("Urgência", ["baixa", "media", "alta"])

if st.button("🧪 Testar extração", type="primary"):
    if nova_mensagem.strip():
        categoria, numero_diarias = extrair_informacoes(nova_mensagem, novo_tipo)
        valor_total = numero_diarias * VALOR_DIARIA if categoria == "reserva" else None
        prioritario = nova_urgencia == "alta"

        st.success("Análise da mensagem:")
        col_a, col_b, col_c, col_d = st.columns(4)
        col_a.metric("Categoria", categoria)
        col_b.metric("Urgência", nova_urgencia)
        col_c.metric("Diárias", numero_diarias)
        col_d.metric("Valor total", f"R$ {valor_total:,.2f}" if valor_total else "—")
        st.metric("Prioritário", "✅ Sim" if prioritario else "❌ Não")
    else:
        st.warning("Digite uma mensagem para testar.")

st.divider()

st.subheader(f"📊 Solicitações processadas ({len(relatorio)})")

if not relatorio:
    st.info("Nenhum dado encontrado. Execute app.py para gerar o relatorio_processado.json.")
else:
    df = pd.DataFrame(relatorio)

    opcoes = ["Todas"] + sorted(df["urgencia"].unique().tolist())
    filtro = st.selectbox("Filtrar por urgência", opcoes)

    if filtro != "Todas":
        df = df[df["urgencia"] == filtro]

    df_display = df.copy()
    df_display["valor_total"] = df_display["valor_total"].apply(
        lambda v: f"R$ {v:,.2f}" if pd.notna(v) and v is not None else "—"
    )
    df_display["prioritario"] = df_display["prioritario"].map({True: "✅", False: "—"})

    st.dataframe(
        df_display,
        use_container_width=True,
        hide_index=True,
        column_config={
            "mensagem": st.column_config.TextColumn("Mensagem", width="large"),
            "valor_total": "Valor total",
            "prioritario": "Prioritário",
        },
    )

    contar = df["urgencia"].value_counts()
    st.caption("Distribuição de urgência: " + ", ".join(f"{k} = {v}" for k, v in contar.items()))
