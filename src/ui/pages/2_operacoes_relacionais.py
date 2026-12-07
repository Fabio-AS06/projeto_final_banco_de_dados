"""Página de operações relacionais: cadastro de partidas e registro de gols."""

import sys
from datetime import date, datetime, time
from pathlib import Path

import streamlit as st

# Garante que o pacote "src" seja importável quando o app é iniciado de ui/.
ROOT_DIR = Path(__file__).resolve().parents[3]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.repositories.contrato_repository import ContratoRepository  # noqa: E402
from src.repositories.jogador_repository import JogadorRepository  # noqa: E402
from src.repositories.partida_repository import PartidaRepository  # noqa: E402
from src.repositories.time_repository import TimeRepository  # noqa: E402
from src.ui_utils import botao_download_csv, mensagem_erro_banco  # noqa: E402

st.title("Operações Relacionais")
st.caption(
    "Cadastre partidas relacionando fase, times e estádio e registre gols para "
    "ver o placar ser atualizado automaticamente pelo trigger do MySQL."
)

# Mensagens de sucesso sobrevivem ao st.rerun() usado para recarregar as tabelas.
if "flash_sucesso" in st.session_state:
    st.success(st.session_state.pop("flash_sucesso"))

# ---------------------------------------------------------------------------
# Carregamento dos dados auxiliares
# ---------------------------------------------------------------------------
try:
    times = TimeRepository().listar_todos()
    estadios = TimeRepository().listar_estadios()
    fases = TimeRepository().listar_fases()
    jogadores = JogadorRepository().listar_todos()
    contratos_ativos = ContratoRepository().listar_contratos_jogadores(apenas_ativos=True)
    partidas = PartidaRepository().listar_partidas()
except Exception as erro:
    st.error(mensagem_erro_banco(erro))
    st.stop()

times_por_id = {time["id_time"]: time for time in times}
estadios_por_id = {estadio["id_estadio"]: estadio for estadio in estadios}
fases_por_id = {fase["id_fase"]: fase for fase in fases}
jogadores_por_id = {jogador["id_jogador"]: jogador for jogador in jogadores}
partidas_por_id = {partida["id_partida"]: partida for partida in partidas}
ids_times_por_nome = {time["nome_fantasia"]: time["id_time"] for time in times}

contratos_por_jogador: dict[int, list[dict]] = {}
for contrato in contratos_ativos:
    contratos_por_jogador.setdefault(contrato["id_jogador"], []).append(contrato)


def rotulo_time(id_time: int) -> str:
    time = times_por_id[id_time]
    return f"{time['sigla']} - {time['nome_fantasia']}"


def rotulo_estadio(id_estadio: int) -> str:
    estadio = estadios_por_id[id_estadio]
    return (
        f"{estadio['cidade']} - {estadio['estado']} | "
        f"{estadio['tipo_gramado']} ({estadio['capacidade_maxima']} lugares)"
    )


def rotulo_fase(id_fase: int) -> str:
    fase = fases_por_id[id_fase]
    return f"{fase['nome_competicao']} {fase['ano']} - {fase['nome_fase']}"


def rotulo_jogador(id_jogador: int) -> str:
    jogador = jogadores_por_id[id_jogador]
    return f"{jogador['nome_conhecido']} ({jogador['posicao_principal']})"


def rotulo_partida(id_partida: int) -> str:
    partida = partidas_por_id[id_partida]
    data = partida["data_hora"].strftime("%d/%m/%Y %H:%M")
    return (
        f"#{partida['id_partida']} - {partida['mandante']} "
        f"{partida['placar_mandante']} x {partida['placar_visitante']} "
        f"{partida['visitante']} ({data})"
    )


# ---------------------------------------------------------------------------
# Formulário: cadastrar partida
# ---------------------------------------------------------------------------
st.subheader("Cadastrar partida")

if len(times) < 2 or not estadios or not fases:
    st.warning(
        "Para cadastrar uma partida é necessário ter pelo menos dois times, "
        "um estádio e uma fase cadastrados."
    )
else:
    with st.form("form_cadastrar_partida", clear_on_submit=True):
        col_data, col_hora = st.columns(2)
        with col_data:
            data_partida = st.date_input("Data da partida", value=date.today())
        with col_hora:
            hora_partida = st.time_input("Horário da partida", value=time(16, 0))

        col_mandante, col_visitante = st.columns(2)
        with col_mandante:
            id_time_mandante = st.selectbox(
                "Time mandante",
                options=[time["id_time"] for time in times],
                format_func=rotulo_time,
            )
        with col_visitante:
            id_time_visitante = st.selectbox(
                "Time visitante",
                options=[time["id_time"] for time in times],
                format_func=rotulo_time,
                index=1,
            )

        col_fase, col_estadio = st.columns(2)
        with col_fase:
            id_fase = st.selectbox(
                "Fase",
                options=[fase["id_fase"] for fase in fases],
                format_func=rotulo_fase,
            )
        with col_estadio:
            id_estadio = st.selectbox(
                "Estádio",
                options=[estadio["id_estadio"] for estadio in estadios],
                format_func=rotulo_estadio,
            )

        status_partida = st.selectbox(
            "Status da partida",
            options=["Agendada", "Em andamento", "Finalizada"],
        )

        enviar_partida = st.form_submit_button("Cadastrar partida", type="primary")

    if enviar_partida:
        if id_time_mandante == id_time_visitante:
            st.error("O time mandante e o time visitante devem ser diferentes.")
        else:
            try:
                PartidaRepository().criar_partida(
                    data_hora=datetime.combine(data_partida, hora_partida),
                    status_partida=status_partida,
                    id_fase=id_fase,
                    id_time_mandante=id_time_mandante,
                    id_time_visitante=id_time_visitante,
                    id_estadio=id_estadio,
                )
            except Exception as erro:
                st.error(mensagem_erro_banco(erro))
            else:
                st.session_state.flash_sucesso = "Partida cadastrada com sucesso!"
                st.rerun()

# ---------------------------------------------------------------------------
# Formulário: registrar gol
# ---------------------------------------------------------------------------
st.divider()
st.subheader("Registrar gol")

if not partidas:
    st.info("Cadastre uma partida para poder registrar gols.")
else:
    id_partida_gol = st.selectbox(
        "Partida",
        options=[partida["id_partida"] for partida in partidas],
        format_func=rotulo_partida,
        key="partida_para_gol",
    )
    partida_selecionada = partidas_por_id[id_partida_gol]

    ids_times_partida = {
        ids_times_por_nome[nome]
        for nome in (
            partida_selecionada["mandante"],
            partida_selecionada["visitante"],
        )
        if nome in ids_times_por_nome
    }

    def time_do_jogador_na_partida(id_jogador: int) -> int | None:
        """Time do jogador na partida, seguindo a mesma regra do trigger."""
        contratos = [
            contrato
            for contrato in contratos_por_jogador.get(id_jogador, [])
            if contrato["id_time"] in ids_times_partida
        ]
        if not contratos:
            return None
        return max(
            contratos,
            key=lambda contrato: contrato["data_inicio"] or datetime.min,
        )["id_time"]

    jogadores_elegiveis = [
        jogador
        for jogador in jogadores
        if time_do_jogador_na_partida(jogador["id_jogador"]) is not None
    ]

    if not jogadores_elegiveis:
        st.warning(
            "Nenhum jogador com contrato ativo foi encontrado para os times "
            "desta partida. Cadastre os contratos antes de registrar gols."
        )
    else:
        # O autor fica fora do form para que a lista de assistências seja
        # recalculada assim que o time do autor mudar.
        id_jogador_autor = st.selectbox(
            "Autor do gol",
            options=[jogador["id_jogador"] for jogador in jogadores_elegiveis],
            format_func=rotulo_jogador,
        )
        id_time_autor = time_do_jogador_na_partida(id_jogador_autor)
        jogadores_assistencia = [
            jogador
            for jogador in jogadores_elegiveis
            if jogador["id_jogador"] != id_jogador_autor
            and time_do_jogador_na_partida(jogador["id_jogador"]) == id_time_autor
        ]

        with st.form("form_registrar_gol", clear_on_submit=True):
            col_assistente, col_minuto, col_tipo = st.columns(3)
            with col_assistente:
                id_jogador_assistente = st.selectbox(
                    "Assistência (opcional)",
                    options=[None]
                    + [jogador["id_jogador"] for jogador in jogadores_assistencia],
                    format_func=lambda id_jogador: (
                        "Sem assistência"
                        if id_jogador is None
                        else rotulo_jogador(id_jogador)
                    ),
                )
                st.caption("Apenas jogadores do mesmo time do autor do gol.")
            with col_minuto:
                minuto = st.text_input(
                    "Minuto do gol",
                    placeholder="Ex.: 45+1 ou 78",
                    max_chars=8,
                )
            with col_tipo:
                tipo_gol = st.selectbox(
                    "Tipo do gol",
                    options=["Normal", "Falta", "Pênalti", "Cabeça", "Contra"],
                )

            enviar_gol = st.form_submit_button("Registrar gol", type="primary")

        if enviar_gol:
            if not minuto.strip():
                st.error("Informe o minuto do gol.")
            elif id_jogador_assistente == id_jogador_autor:
                st.error("O autor do gol não pode ser também o assistente.")
            else:
                try:
                    PartidaRepository().registrar_gol(
                        id_partida=id_partida_gol,
                        id_jogador_autor=id_jogador_autor,
                        minuto=minuto.strip(),
                        tipo=tipo_gol,
                        id_jogador_assistente=id_jogador_assistente,
                    )
                except Exception as erro:
                    st.error(mensagem_erro_banco(erro))
                else:
                    st.session_state.flash_sucesso = (
                        "Gol registrado com sucesso! O placar foi atualizado "
                        "automaticamente pelo trigger do banco."
                    )
                    st.rerun()

# ---------------------------------------------------------------------------
# Placar atualizado
# ---------------------------------------------------------------------------
st.divider()
st.subheader("Partidas e placar atual")

if not partidas:
    st.info("Nenhuma partida cadastrada ainda.")
else:
    # Projeção apenas com as colunas exibidas (sem IDs internos) e nomes claros.
    partidas_exibicao = [
        {
            "data_hora": partida["data_hora"],
            "fase": partida["fase"],
            "mandante": partida["mandante"],
            "placar_mandante": partida["placar_mandante"],
            "placar_visitante": partida["placar_visitante"],
            "visitante": partida["visitante"],
            "estadio": partida["estadio"],
            "status_partida": partida["status_partida"],
        }
        for partida in partidas
    ]

    st.dataframe(
        partidas_exibicao,
        use_container_width=True,
        hide_index=True,
        column_config={
            "data_hora": st.column_config.DatetimeColumn(
                "Data/Hora", format="DD/MM/YYYY HH:mm"
            ),
            "fase": st.column_config.TextColumn("Fase"),
            "mandante": st.column_config.TextColumn("Time Mandante"),
            "placar_mandante": st.column_config.NumberColumn(
                "Placar Mandante", width="small"
            ),
            "placar_visitante": st.column_config.NumberColumn(
                "Placar Visitante", width="small"
            ),
            "visitante": st.column_config.TextColumn("Time Visitante"),
            "estadio": st.column_config.TextColumn("Estádio"),
            "status_partida": st.column_config.TextColumn("Status"),
        },
    )
    botao_download_csv(
        "⬇️ Exportar partidas e placares (CSV)",
        partidas_exibicao,
        "partidas_placar.csv",
        "dl_operacoes_partidas",
    )
    st.caption(
        "Os placares são recalculados pelo trigger trg_atualiza_placar_gol "
        "sempre que um gol é inserido na tabela GOL."
    )
