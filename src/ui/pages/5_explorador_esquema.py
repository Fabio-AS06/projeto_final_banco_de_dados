"""Explorador do esquema: mostra metadados do banco e o diagrama do modelo."""

import re
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parents[3]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.repositories.metadados_repository import MetadadosRepository  # noqa: E402
from src.ui_utils import (  # noqa: E402
    botao_download_csv,
    mensagem_erro_banco,
    sanitizar_linhas,
)

st.title("🗂️ Explorador do Esquema")
st.caption(
    "Leitura direta de `information_schema`: tabelas, colunas, relacionamentos "
    "e índices do banco `campeonato`."
)

try:
    repo = MetadadosRepository()
    tabelas = repo.listar_tabelas()
    views = repo.listar_views()
    colunas_totais = repo.listar_todas_colunas()
    relacionamentos = repo.listar_relacionamentos()
    indices = repo.listar_indices()
except Exception as erro:
    st.error(mensagem_erro_banco(erro))
    st.stop()

total_indices = len({(indice["tabela"], indice["indice"]) for indice in indices})
col_tabelas, col_views, col_fks, col_indices = st.columns(4)
col_tabelas.metric("Tabelas", len(tabelas))
col_views.metric("Views", len(views))
col_fks.metric("Chaves estrangeiras", len(relacionamentos))
col_indices.metric("Índices", total_indices)

aba_tabelas, aba_views, aba_relacionamentos, aba_indices, aba_diagrama = st.tabs(
    ["Tabelas", "Views", "Relacionamentos", "Índices", "Diagrama"]
)

# ---------------------------------------------------------------------------
# Tabelas e colunas
# ---------------------------------------------------------------------------
with aba_tabelas:
    if not tabelas:
        st.warning("Nenhuma tabela encontrada no banco `campeonato`.")
    else:
        nomes = [tabela["tabela"] for tabela in tabelas]
        indice_padrao = next(
            (i for i, nome in enumerate(nomes) if nome.upper() == "JOGADOR"), 0
        )
        selecionada = st.selectbox(
            "Selecione uma tabela", nomes, index=indice_padrao, key="esquema_tabela"
        )

        try:
            total_linhas = repo.contar_linhas(selecionada)
            colunas = repo.listar_colunas(selecionada)
        except Exception as erro:
            st.error(mensagem_erro_banco(erro))
        else:
            col_qtd, col_registros = st.columns(2)
            col_qtd.metric("Colunas", len(colunas))
            col_registros.metric("Registros", total_linhas)

            df_colunas = pd.DataFrame(colunas)
            st.dataframe(df_colunas, use_container_width=True, hide_index=True)
            botao_download_csv(
                "⬇️ Baixar colunas (CSV)",
                df_colunas,
                f"colunas_{selecionada.lower()}.csv",
                f"dl_colunas_{selecionada}",
            )

        st.divider()
        st.subheader("Todas as tabelas")
        st.caption("`linhas_estimadas` vem do InnoDB e pode variar; o número exato aparece acima.")
        df_tabelas = pd.DataFrame(tabelas)
        st.dataframe(df_tabelas, use_container_width=True, hide_index=True)
        botao_download_csv(
            "⬇️ Baixar tabelas (CSV)",
            df_tabelas,
            "tabelas.csv",
            "dl_esquema_tabelas",
        )

# ---------------------------------------------------------------------------
# Views
# ---------------------------------------------------------------------------
with aba_views:
    if not views:
        st.warning("Nenhuma view encontrada no banco `campeonato`.")
    else:
        nomes_views = [view["view_name"] for view in views]
        view_selecionada = st.selectbox(
            "Selecione uma view", nomes_views, key="esquema_view"
        )

        try:
            definicao = repo.definicao_view(view_selecionada)
            preview = repo.previsualizar_view(view_selecionada)
        except Exception as erro:
            st.error(mensagem_erro_banco(erro))
        else:
            st.subheader("Definição (SHOW CREATE VIEW)")
            st.code(definicao or "Definição indisponível.", language="sql")

            st.subheader("Prévia (20 primeiras linhas)")
            preview_seguro = sanitizar_linhas(preview)
            if preview_seguro:
                df_preview = pd.DataFrame(preview_seguro)
                st.dataframe(df_preview, use_container_width=True, hide_index=True)
                botao_download_csv(
                    "⬇️ Baixar prévia (CSV)",
                    df_preview,
                    f"preview_{view_selecionada.lower()}.csv",
                    f"dl_view_{view_selecionada}",
                )
            else:
                st.info("A view não retornou linhas.")

# ---------------------------------------------------------------------------
# Chaves estrangeiras
# ---------------------------------------------------------------------------
with aba_relacionamentos:
    st.subheader("Chaves estrangeiras")
    st.caption(
        "Cada linha é uma coluna que referencia outra tabela — a base da "
        "integridade referencial do modelo."
    )
    if relacionamentos:
        df_fks = pd.DataFrame(relacionamentos)
        st.dataframe(df_fks, use_container_width=True, hide_index=True)
        botao_download_csv(
            "⬇️ Baixar relacionamentos (CSV)",
            df_fks,
            "relacionamentos.csv",
            "dl_esquema_fks",
        )
    else:
        st.info("Nenhuma chave estrangeira encontrada.")

# ---------------------------------------------------------------------------
# Índices
# ---------------------------------------------------------------------------
with aba_indices:
    st.subheader("Índices")
    st.caption(
        "Inclui as chaves primárias (unicidade 'Único') e os índices criados "
        "automaticamente pelas chaves estrangeiras."
    )
    if indices:
        df_indices = pd.DataFrame(indices)
        st.dataframe(df_indices, use_container_width=True, hide_index=True)
        botao_download_csv(
            "⬇️ Baixar índices (CSV)", df_indices, "indices.csv", "dl_esquema_indices"
        )
    else:
        st.info("Nenhum índice encontrado.")

# ---------------------------------------------------------------------------
# Diagrama do modelo
# ---------------------------------------------------------------------------
def gerar_mermaid_er() -> str:
    """Monta um diagrama ER (Mermaid) a partir do information_schema."""
    colunas_por_tabela: dict[str, list[dict]] = {}
    for coluna in colunas_totais:
        colunas_por_tabela.setdefault(coluna["tabela"], []).append(coluna)

    chaves_estrangeiras = {
        (rel["tabela"], rel["coluna"]) for rel in relacionamentos
    }

    linhas = ["erDiagram"]
    for tabela in tabelas:
        nome = tabela["tabela"]
        linhas.append(f"    {nome} {{")
        for coluna in colunas_por_tabela.get(nome, []):
            if coluna["chave"] == "PRI":
                marcador = " PK"
            elif (nome, coluna["coluna"]) in chaves_estrangeiras:
                marcador = " FK"
            else:
                # A aba "Tabelas" já lista todos os atributos; aqui o foco são
                # as chaves que definem os relacionamentos do modelo.
                continue
            # O Mermaid aceita apenas um tipo por coluna (sem tamanho/precisão).
            tipo = re.sub(r"\(.*\)", "", coluna["tipo"]).strip().replace(" ", "_")
            linhas.append(f"        {tipo} {coluna['coluna']}{marcador}")
        linhas.append("    }")

    for rel in relacionamentos:
        linhas.append(
            f"    {rel['tabela']} }}o--|| {rel['tabela_referenciada']} "
            f': "{rel["coluna"]}"'
        )

    return "\n".join(linhas)


with aba_diagrama:
    st.subheader("Diagrama do Modelo Relacional")
    st.caption(
        "Gerado automaticamente a partir do banco. Mostra chaves primárias (PK) "
        "e estrangeiras (FK); os demais atributos estão na aba Tabelas."
    )

    mermaid_er = gerar_mermaid_er()
    if hasattr(st, "mermaid_chart"):
        st.mermaid_chart(mermaid_er)
    else:
        st.info(
            "Esta versão do Streamlit não renderiza diagramas Mermaid. "
            "Atualize o Streamlit ou copie o código abaixo em mermaid.live."
        )

    with st.expander("Código Mermaid do diagrama"):
        st.code(mermaid_er, language="mermaid")

    caminho_pdf = Path(__file__).resolve().parents[3] / "docs" / "MR_Campeonato.pdf"
    if caminho_pdf.exists():
        st.download_button(
            "⬇️ Baixar PDF do modelo",
            data=caminho_pdf.read_bytes(),
            file_name="MR_Campeonato.pdf",
            mime="application/pdf",
            key="dl_pdf_modelo",
        )
    else:
        st.caption("PDF do modelo não encontrado em docs/MR_Campeonato.pdf.")
