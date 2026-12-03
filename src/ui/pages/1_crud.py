import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[3]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st
from datetime import date
from src.repositories.jogador_repository import JogadorRepository
from src.repositories.time_repository import TimeRepository
from src.repositories.partida_repository import PartidaRepository
from src.ui_utils import botao_download_csv

jogador_repo = JogadorRepository()
time_repo = TimeRepository()
partida_repo = PartidaRepository()

st.title("CRUD")
aba_j, aba_t, aba_p = st.tabs(["Jogadores", "Times", "Partidas"])

# jogadores
with aba_j:
    st.subheader("Jogadores")
    jogadores = jogador_repo.listar_todos()
    if jogadores:
        st.dataframe(jogadores, use_container_width=True)
        botao_download_csv(
            "⬇️ Exportar jogadores (CSV)",
            jogadores,
            "jogadores.csv",
            "dl_crud_jogadores",
        )

    op = st.radio("Operação", ["Inserir", "Atualizar", "Excluir"], horizontal=True, key="op_j")

    if op in ("Inserir", "Atualizar"):
        if op == "Atualizar":
            ids = {f"{j['id_jogador']} – {j['nome_conhecido']}": j['id_jogador'] for j in jogadores}
            sel = st.selectbox("Jogador", list(ids.keys()), key="sel_j")
            id_j = ids[sel]
            jog = jogador_repo.buscar_por_id(id_j)
        else:
            jog = {}

        nome_completo   = st.text_input("Nome completo",   value=jog.get("nome_completo", ""))
        nome_conhecido  = st.text_input("Nome conhecido",  value=jog.get("nome_conhecido", ""))
        posicao         = st.selectbox("Posição", ["Goleiro","Zagueiro","Lateral","Volante","Meia","Atacante"],
                                       index=["Goleiro","Zagueiro","Lateral","Volante","Meia","Atacante"].index(jog["posicao_principal"]) if jog.get("posicao_principal") else 0)
        pe              = st.selectbox("Pé preferencial", ["Direito","Esquerdo","Ambos"],
                                       index=["Direito","Esquerdo","Ambos"].index(jog["pe_preferencial"]) if jog.get("pe_preferencial") else 0)
        nacionalidade   = st.text_input("Nacionalidade",   value=jog.get("nacionalidade", ""))
        nasc            = st.date_input("Data de nascimento", value=jog.get("data_nascimento", date(2000, 1, 1)))
        altura          = st.number_input("Altura (cm)", min_value=100, max_value=250, value=int(jog.get("altura_cm", 175)))
        foto_up         = st.file_uploader("Foto (opcional)", type=["jpg","jpeg","png"])

        if st.button("Salvar jogador"):
            if not nome_completo.strip() or not nacionalidade.strip():
                st.toast("Preencha os campos obrigatórios: Nome completo e Nacionalidade.", icon="⚠️")
                st.stop()

            foto = foto_up.read() if foto_up else None
            try:
                if op == "Inserir":
                    jogador_repo.inserir(
                        nome_completo.strip(),
                        nome_conhecido.strip() or None, 
                        posicao,
                        pe,
                        nacionalidade.strip(),
                        nasc,
                        altura,
                        foto
                    )
                    st.toast("Jogador inserido!", icon="✅")
                else:
                    jogador_repo.atualizar(
                        id_j,
                        nome_completo.strip(),
                        nome_conhecido.strip() or None,
                        posicao,
                        pe,
                        nacionalidade.strip(),
                        nasc,
                        altura,
                        foto
                    )
                    st.toast("Jogador atualizado!", icon="✅")
                st.rerun()
            except Exception as e:
                st.toast(str(e), icon="❌")

    else:  # Excluir
        ids = {f"{j['id_jogador']} – {j['nome_conhecido']}": j['id_jogador'] for j in jogadores}
        sel = st.selectbox("Jogador para excluir", list(ids.keys()), key="excl_j")
        if st.button("Excluir jogador"):
            try:
                jogador_repo.excluir(ids[sel])
                st.toast("Jogador excluído!", icon="✅")
                st.rerun()
            except Exception as e:
                st.toast(str(e), icon="❌")

# times
with aba_t:
    st.subheader("Times")
    times = time_repo.listar_todos()
    if times:
        st.dataframe(times, use_container_width=True)
        botao_download_csv(
            "⬇️ Exportar times (CSV)", times, "times.csv", "dl_crud_times"
        )

    op = st.radio("Operação", ["Inserir", "Atualizar", "Excluir"], horizontal=True, key="op_t")

    if op in ("Inserir", "Atualizar"):
        if op == "Atualizar":
            ids = {f"{t['id_time']} – {t['nome_fantasia']}": t['id_time'] for t in times}
            sel = st.selectbox("Time", list(ids.keys()), key="sel_t")
            tm = next(t for t in times if t['id_time'] == ids[sel])
        else:
            tm = {}

        nome_fantasia = st.text_input("Nome fantasia",  value=tm.get("nome_fantasia", ""))
        nome_oficial  = st.text_input("Nome oficial",   value=tm.get("nome_oficial", ""))
        sigla         = st.text_input("Sigla (3 letras)", value=tm.get("sigla", ""), max_chars=3)
        fundacao      = st.date_input("Data de fundação", value=tm.get("data_fundacao", date(2000, 1, 1)))
        cidade        = st.text_input("Cidade",  value=tm.get("cidade", ""))
        estado_pais   = st.text_input("Estado/País", value=tm.get("estado_pais", ""))

        if st.button("Salvar time"):
            if not nome_fantasia.strip() or not sigla.strip():
                st.toast("Preencha os campos obrigatórios: Nome fantasia e Sigla.", icon="⚠️")
                st.stop()

            try:
                if op == "Inserir":
                    time_repo.inserir(
                        nome_fantasia.strip(),
                        nome_oficial.strip() or None,
                        sigla.strip().upper(),
                        fundacao,
                        cidade.strip() or None,
                        estado_pais.strip() or None
                    )
                    st.toast("Time inserido!", icon="✅")
                else:
                    time_repo.atualizar(
                        ids[sel],
                        nome_fantasia.strip(),
                        nome_oficial.strip() or None,
                        sigla.strip().upper(),
                        fundacao,
                        cidade.strip() or None,
                        estado_pais.strip() or None
                    )
                    st.toast("Time atualizado!", icon="✅")
                st.rerun()
            except Exception as e:
                st.toast(str(e), icon="❌")

    else:
        ids = {f"{t['id_time']} – {t['nome_fantasia']}": t['id_time'] for t in times}
        sel = st.selectbox("Time para excluir", list(ids.keys()), key="excl_t")
        if st.button("Excluir time"):
            try:
                time_repo.excluir(ids[sel])
                st.toast("Time excluído!", icon="✅")
                st.rerun()
            except Exception as e:
                st.toast(str(e), icon="❌")

# partidas
with aba_p:
    st.subheader("Partidas")
    partidas = partida_repo.listar_partidas()
    if partidas:
        st.dataframe(partidas, use_container_width=True)
        botao_download_csv(
            "⬇️ Exportar partidas (CSV)",
            partidas,
            "partidas.csv",
            "dl_crud_partidas",
        )

    op = st.radio("Operação", ["Criar", "Excluir"], horizontal=True, key="op_p")

    if op == "Criar":
        fases    = time_repo.listar_fases()
        estadios = time_repo.listar_estadios()
        ids_t    = {f"{t['id_time']} – {t['nome_fantasia']}": t['id_time'] for t in times}
        ids_f    = {f"{f['id_fase']} – {f['nome_fase']} ({f['nome_competicao']} {f['ano']})": f['id_fase'] for f in fases}
        ids_e    = {f"{e['id_estadio']} – {e['cidade']}/{e['estado']}": e['id_estadio'] for e in estadios}

        data_hora  = st.datetime_input("Data/hora", value=None) if hasattr(st, "datetime_input") else st.text_input("Data/hora (YYYY-MM-DD HH:MM)")
        status     = st.selectbox("Status", ["Agendada","Em andamento","Encerrada","Suspensa"])
        fase_sel   = st.selectbox("Fase", list(ids_f.keys()))
        mand_sel   = st.selectbox("Time mandante", list(ids_t.keys()), key="mand")
        visit_sel  = st.selectbox("Time visitante", list(ids_t.keys()), key="visit")
        est_sel    = st.selectbox("Estádio", list(ids_e.keys()))

        if st.button("Criar partida"):
            try:
                from datetime import datetime
                dh = datetime.strptime(data_hora, "%Y-%m-%d %H:%M") if isinstance(data_hora, str) else data_hora
                partida_repo.criar_partida(dh, status, ids_f[fase_sel], ids_t[mand_sel], ids_t[visit_sel], ids_e[est_sel])
                st.toast("Partida criada!", icon="✅")
                st.rerun()
            except Exception as e:
                st.toast(str(e), icon="❌")

    else:
        ids = {f"{p['id_partida']} – {p['mandante']} x {p['visitante']} ({p['data_hora']})": p['id_partida'] for p in partidas}
        sel = st.selectbox("Partida para excluir", list(ids.keys()))
        if st.button("Excluir partida"):
            try:
                partida_repo.excluir_partida(ids[sel])
                st.toast("Partida excluída!", icon="✅")
                st.rerun()
            except Exception as e:
                st.toast(str(e), icon="❌")
