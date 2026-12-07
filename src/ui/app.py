"""Página inicial do sistema MR Campeonato: painel geral (dashboard)."""

import sys
from pathlib import Path

import mysql.connector
import pandas as pd
import streamlit as st

# Garante que o pacote "src" seja importável quando o app é iniciado de ui/.
ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.repositories.estatisticas_repository import EstatisticasRepository  # noqa: E402
from src.repositories.time_repository import TimeRepository  # noqa: E402
from src.ui_utils import (  # noqa: E402
    botao_download_csv,
    mensagem_erro_banco,
)

st.set_page_config(
    page_title="MR Campeonato",
    page_icon="⚽",
    layout="wide",
)

st.title("⚽ Mr. Campeonato")
st.caption(
    "Painel geral do campeonato — indicadores e gráficos calculados "
    "diretamente no MySQL."
)

# ---------------------------------------------------------------------------
# Carregamento dos dados do painel
# ---------------------------------------------------------------------------
try:
    repo = EstatisticasRepository()
    resumo = repo.resumo_geral()
    artilheiros = repo.top_artilheiros()
    gols_time = repo.gols_por_time()
    gols_tipo = repo.gols_por_tipo()
    cartoes_jogador = repo.cartoes_por_jogador(limite=5)
    partidas_status = repo.partidas_por_status()
    ultimas_partidas = repo.ultimas_partidas()
except Exception as erro:
    st.error(mensagem_erro_banco(erro))
    st.stop()

# ---------------------------------------------------------------------------
# Indicadores (KPIs)
# ---------------------------------------------------------------------------
media = resumo.get("media_gols_partida")
linha_1 = st.columns(3)
linha_1[0].metric(
    "Partidas", resumo.get("total_partidas", 0), help="Total de partidas cadastradas."
)
linha_1[1].metric(
    "Gols registrados",
    resumo.get("total_gols", 0),
    help="Total de gols registrados na tabela GOL.",
)
linha_1[2].metric(
    "Média de gols/partida",
    f"{float(media):.2f}".replace(".", ",") if media is not None else "—",
    help="Soma dos placares dividida pelo número de partidas.",
)

linha_2 = st.columns(3)
linha_2[0].metric("Times", resumo.get("total_times", 0), help="Times cadastrados.")
linha_2[1].metric(
    "Jogadores", resumo.get("total_jogadores", 0), help="Jogadores cadastrados."
)
linha_2[2].metric(
    "Contratos ativos",
    resumo.get("contratos_ativos", 0),
    help="Contratos com status 'Ativo'.",
)

st.divider()

# ---------------------------------------------------------------------------
# Gráficos
# ---------------------------------------------------------------------------
col_esq, col_dir = st.columns(2)

with col_esq:
    st.subheader("🏆 Artilharia")
    st.caption("Top 10 por jogador (view `vw_artilharia`).")
    if artilheiros:
        df = pd.DataFrame(artilheiros)
        st.bar_chart(df, x="jogador", y="gols", horizontal=True, height=320)
    else:
        st.info("Nenhum gol registrado ainda.")

with col_dir:
    st.subheader("⚽ Gols por time")
    st.caption("Soma dos placares como mandante e visitante (`UNION ALL` + JOIN).")
    if gols_time:
        df = pd.DataFrame(gols_time)
        st.bar_chart(df, x="time", y="gols", horizontal=True, height=320)
    else:
        st.info("Nenhum gol registrado ainda.")

col_tipo, col_cartoes, col_status = st.columns(3)

with col_tipo:
    st.subheader("🎯 Gols por tipo")
    st.caption("Agregação com `GROUP BY tipo` na tabela GOL.")
    if gols_tipo:
        st.bar_chart(pd.DataFrame(gols_tipo), x="tipo", y="gols", height=280)
    else:
        st.info("Sem dados.")

with col_cartoes:
    st.subheader("🟨 Cartões por jogador")
    st.caption("Top 5 — JOIN entre CARTAO e JOGADOR.")
    if cartoes_jogador:
        st.bar_chart(
            pd.DataFrame(cartoes_jogador),
            x="jogador",
            y="cartoes",
            horizontal=True,
            height=280,
        )
    else:
        st.info("Nenhum cartão registrado.")

with col_status:
    st.subheader("📅 Partidas por status")
    st.caption("Agregação com `GROUP BY status_partida`.")
    if partidas_status:
        st.bar_chart(
            pd.DataFrame(partidas_status), x="status", y="total", height=280
        )
    else:
        st.info("Sem partidas cadastradas.")

# ---------------------------------------------------------------------------
# Últimos resultados
# ---------------------------------------------------------------------------
st.divider()
st.subheader("📋 Últimos resultados")
st.caption("Consulta à view `vw_resumo_partidas`, já com nomes no lugar dos IDs.")

if ultimas_partidas:
    df_ultimas = pd.DataFrame(ultimas_partidas)
    st.dataframe(
        df_ultimas,
        use_container_width=True,
        hide_index=True,
        column_config={
            "data_hora": st.column_config.DatetimeColumn(
                "Data/Hora", format="DD/MM/YYYY HH:mm"
            ),
            "competicao": st.column_config.TextColumn("Competição"),
            "mandante": st.column_config.TextColumn("Mandante"),
            "placar": st.column_config.TextColumn("Placar", width="small"),
            "visitante": st.column_config.TextColumn("Visitante"),
            "status_partida": st.column_config.TextColumn("Status"),
        },
    )
    botao_download_csv(
        "⬇️ Baixar resultados (CSV)",
        df_ultimas,
        "ultimos_resultados.csv",
        "dl_dashboard_resultados",
    )
else:
    st.info("Nenhuma partida cadastrada ainda.")

# ---------------------------------------------------------------------------
# Atalhos para os módulos
# ---------------------------------------------------------------------------
st.divider()
st.subheader("Módulos do sistema")

col1, col2, col3 = st.columns(3)
with col1:
    with st.container(border=True):
        st.markdown("**📋 CRUD**")
        st.caption("Times, jogadores e partidas.")
        st.page_link("pages/1_crud.py", label="Abrir CRUD", icon="➡️")
with col2:
    with st.container(border=True):
        st.markdown("**🔗 Operações Relacionais**")
        st.caption("Partidas, gols e placar automático.")
        st.page_link(
            "pages/2_operacoes_relacionais.py", label="Abrir operações", icon="➡️"
        )
with col3:
    with st.container(border=True):
        st.markdown("**📊 Consultas e Rotinas**")
        st.caption("Views, artilharia e transferências.")
        st.page_link(
            "pages/3_consultas_e_rotinas.py", label="Abrir consultas", icon="➡️"
        )

col4, col5, _ = st.columns(3)
with col4:
    with st.container(border=True):
        st.markdown("**🧪 Laboratório SQL**")
        st.caption("Consultas SELECT com validação e limite de linhas.")
        st.page_link(
            "pages/4_laboratorio_sql.py", label="Abrir laboratório", icon="➡️"
        )
with col5:
    with st.container(border=True):
        st.markdown("**🗂️ Explorador de Esquema**")
        st.caption("Tabelas, views, chaves, índices e diagrama ER.")
        st.page_link(
            "pages/5_explorador_esquema.py", label="Abrir explorador", icon="➡️"
        )

# ---------------------------------------------------------------------------
# Diagnóstico de conexão (sob demanda)
# ---------------------------------------------------------------------------
st.divider()
with st.expander("🔌 Diagnóstico de conexão com o MySQL"):
    st.caption(
        "O painel acima já consulta o banco. Use o botão abaixo para validar a "
        "conexão com uma listagem simples da tabela TIME."
    )
    if st.button("Testar conexão", key="btn_testar_conexao"):
        try:
            times = TimeRepository().listar_todos()
        except mysql.connector.Error as erro:
            st.error(mensagem_erro_banco(erro))
        except (ValueError, ConnectionError) as erro:
            st.error(mensagem_erro_banco(erro))
        except Exception as erro:
            st.error(mensagem_erro_banco(erro))
        else:
            st.success(
                f"Conexão com o MySQL funcionando! "
                f"A tabela TIME respondeu com {len(times)} registro(s)."
            )
            if times:
                st.dataframe(
                    pd.DataFrame(times), use_container_width=True, hide_index=True
                )
            else:
                st.warning(
                    "A conexão foi estabelecida, mas a tabela TIME está vazia. "
                    "Execute o script database/03_seed.sql para carregar os dados "
                    "de exemplo."
                )

st.caption("MR Campeonato • Interface desenvolvida com Streamlit e MySQL")
