import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st
from src.repositories.relatorios_repository import RelatoriosRepository
from src.repositories.contrato_repository import ContratoRepository
from src.repositories.jogador_repository import JogadorRepository
from src.repositories.time_repository import TimeRepository

st.title("Consultas e Rotinas")

aba_partidas, aba_artilharia, aba_transferencia = st.tabs([
    "Resumo de Partidas", "Artilharia", "Transferir Jogador"
])

# VIEW: vw_resumo_partidas 
with aba_partidas:
    st.subheader("Resumo de Partidas")
    st.caption("Consulta a view vw_resumo_partidas — substitui todos os IDs pelos nomes reais.")
    try:
        dados = RelatoriosRepository().consultar_resumo_partidas()
        if dados:
            st.dataframe(dados, use_container_width=True, hide_index=True)
        else:
            st.info("Nenhuma partida encontrada.")
    except Exception as e:
        st.toast(str(e), icon="❌")

# VIEW: vw_artilharia
with aba_artilharia:
    st.subheader("Ranking de Artilharia")
    st.caption("Consulta a view vw_artilharia — gols marcados por jogador em cada competição (gols contra excluídos).")
    try:
        dados = RelatoriosRepository().consultar_artilharia()
        if dados:
            st.dataframe(dados, use_container_width=True, hide_index=True)
        else:
            st.info("Nenhum gol registrado ainda.")
    except Exception as e:
        st.toast(str(e), icon="❌")

# PROCEDURE: sp_transferir_jogador
with aba_transferencia:
    st.subheader("Transferir Jogador")
    st.caption("Executa a procedure sp_transferir_jogador — encerra o contrato ativo e cria um novo no time de destino.")
    try:
        jogadores = JogadorRepository().listar_todos()
        times = TimeRepository().listar_todos()
        contratos = ContratoRepository().listar_contratos_jogadores(apenas_ativos=True)
    except Exception as e:
        st.toast(str(e), icon="❌")
        st.stop()

    ids_jog_ativos = {c["id_jogador"] for c in contratos}
    jogadores_ativos = [j for j in jogadores if j["id_jogador"] in ids_jog_ativos]

    if not jogadores_ativos or not times:
        st.warning("É necessário ter jogadores com contrato ativo e times cadastrados.")
    else:
        ids_j = {f"{j['id_jogador']} – {j['nome_conhecido']}": j["id_jogador"] for j in jogadores_ativos}
        ids_t = {f"{t['id_time']} – {t['nome_fantasia']}": t["id_time"] for t in times}

        sel_j   = st.selectbox("Jogador", list(ids_j.keys()))
        sel_t   = st.selectbox("Novo time", list(ids_t.keys()))
        camisa  = st.number_input("Número da camisa", min_value=1, max_value=99, value=10)
        vinculo = st.selectbox("Tipo de vínculo", ["Definitivo", "Empréstimo"])

        if st.button("Transferir"):
            try:
                ContratoRepository().transferir_jogador(
                    id_jogador=ids_j[sel_j],
                    id_novo_time=ids_t[sel_t],
                    numero_camisa=camisa,
                    tipo_vinculo=vinculo,
                )
                st.toast("Transferência realizada com sucesso!", icon="✅")
                st.rerun()
            except Exception as e:
                st.toast(str(e), icon="❌")

        st.divider()
        st.subheader("Contratos ativos")
        if contratos:
            st.dataframe(contratos, use_container_width=True, hide_index=True)
