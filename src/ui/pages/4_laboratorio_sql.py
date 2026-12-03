"""Laboratório SQL: executa consultas somente leitura no banco."""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parents[3]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.repositories.sql_lab_repository import (  # noqa: E402
    ConsultaNaoPermitida,
    SqlLabRepository,
)
from src.ui_utils import (  # noqa: E402
    botao_download_csv,
    mensagem_erro_banco,
    sanitizar_linhas,
)

st.title("🧪 Laboratório SQL")
st.caption(
    "Execute consultas livres diretamente no MySQL. Somente leitura "
    "(SELECT, WITH, SHOW, DESCRIBE e EXPLAIN), uma instrução por vez e "
    f"máximo de {SqlLabRepository.MAX_LINHAS} linhas por resultado."
)

EXEMPLOS = {
    "Contratos ativos por time": """SELECT
    t.nome_fantasia AS time,
    j.nome_conhecido AS jogador,
    cj.numero_camisa,
    cj.tipo_vinculo,
    cj.data_inicio
FROM CONTRATO_JOGADOR cj
INNER JOIN TIME t ON cj.id_time = t.id_time
INNER JOIN JOGADOR j ON cj.id_jogador = j.id_jogador
WHERE cj.status_contrato_jogador = 'Ativo'
ORDER BY t.nome_fantasia, j.nome_conhecido""",
    "Artilharia (view)": """SELECT *
FROM vw_artilharia
ORDER BY total_gols DESC""",
    "Gols por competição (JOIN + GROUP BY)": """SELECT c.nome AS competicao, COUNT(*) AS gols
FROM GOL g
INNER JOIN PARTIDA p ON g.id_partida = p.id_partida
INNER JOIN FASE f ON p.id_fase = f.id_fase
INNER JOIN EDICAO ed ON f.id_edicao = ed.id_edicao
INNER JOIN COMPETICAO c ON ed.id_competicao = c.id_competicao
GROUP BY c.nome
ORDER BY gols DESC""",
    "Metadados: tabelas do banco": """SELECT table_name, table_rows
FROM information_schema.tables
WHERE table_schema = DATABASE()
ORDER BY table_name""",
}

if "sql_lab_texto" not in st.session_state:
    st.session_state.sql_lab_texto = EXEMPLOS["Contratos ativos por time"]

sql = st.text_area("Consulta SQL", key="sql_lab_texto", height=220)

col_executar, col_plano = st.columns(2)
executar = col_executar.button(
    "▶️ Executar consulta", type="primary", use_container_width=True
)
ver_plano = col_plano.button("🔍 Ver plano (EXPLAIN)", use_container_width=True)

if executar or ver_plano:
    try:
        repo = SqlLabRepository()
        resultado = repo.executar(sql) if executar else repo.explicar(sql)
    except (ConsultaNaoPermitida, ValueError) as erro:
        st.session_state.pop("sql_lab_resultado", None)
        st.error(str(erro))
    except Exception as erro:
        st.session_state.pop("sql_lab_resultado", None)
        st.error(mensagem_erro_banco(erro))
    else:
        st.session_state["sql_lab_resultado"] = {
            "modo": "execucao" if executar else "plano",
            **resultado,
        }

resultado = st.session_state.get("sql_lab_resultado")
if resultado:
    linhas = sanitizar_linhas(resultado["linhas"])
    rotulo_modo = "Plano de execução" if resultado["modo"] == "plano" else "Consulta"
    st.caption(
        f"{rotulo_modo} concluída: {len(linhas)} linha(s) em "
        f"{resultado['duracao_ms']:.1f} ms."
    )
    if resultado["truncado"]:
        st.warning(
            f"O resultado foi limitado a {SqlLabRepository.MAX_LINHAS} linhas. "
            "Use LIMIT ou filtros para refinar a consulta."
        )

    with st.expander("Ver SQL executado"):
        st.code(resultado["consulta"], language="sql")

    if linhas:
        df = pd.DataFrame(linhas)
        st.dataframe(df, use_container_width=True, hide_index=True)
        botao_download_csv(
            "⬇️ Baixar resultado (CSV)", df, "resultado_sql.csv", "dl_sql_lab"
        )
    else:
        st.info("A consulta não retornou linhas.")

st.divider()

with st.expander("💡 Consultas de exemplo"):
    exemplo = st.selectbox("Escolha um exemplo", list(EXEMPLOS))
    if st.button("Carregar exemplo na área de edição"):
        st.session_state.sql_lab_texto = EXEMPLOS[exemplo]
        st.rerun()
    st.code(EXEMPLOS[exemplo], language="sql")

with st.expander("🔒 Como o modo somente leitura é garantido"):
    st.markdown(
        """
        - A consulta precisa começar com `SELECT`, `WITH`, `SHOW`, `DESCRIBE`
          ou `EXPLAIN`.
        - Palavras de escrita (`INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER`,
          `CALL`, etc.) são recusadas antes de chegar ao banco.
        - O driver não habilita múltiplas instruções, e a consulta é limitada
          em memória para evitar resultados gigantes.
        - Para uma proteção adicional em produção, use um usuário MySQL com
          apenas `SELECT` (ex.: `GRANT SELECT ON campeonato.* TO 'leitor'@'%'`).
        """
    )
