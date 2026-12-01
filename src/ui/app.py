"""Página inicial do sistema MR Campeonato.
"""

import sys
from pathlib import Path

import mysql.connector
import streamlit as st

# Garante que o pacote "src" seja importável quando o app é iniciado de ui/.
ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.repositories.time_repository import TimeRepository  # noqa: E402
from src.ui_utils import mensagem_erro_banco  # noqa: E402

st.set_page_config(
    page_title="MR Campeonato",
    page_icon="⚽",
    layout="wide",
)


def testar_conexao() -> None:
    """Executa uma listagem simples na tabela TIME para validar a conexão."""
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
            times_seguros = [
                {
                    coluna: valor
                    for coluna, valor in time.items()
                    if not isinstance(valor, (bytes, bytearray, memoryview))
                }
                for time in times
            ]
            st.dataframe(times_seguros, use_container_width=True, hide_index=True)
        else:
            st.warning(
                "A conexão foi estabelecida, mas a tabela TIME está vazia. "
                "Execute o script database/03_seed.sql para carregar os dados de exemplo."
            )


# ---------------------------------------------------------------------------
# Boas-vindas e instruções
# ---------------------------------------------------------------------------
st.title("Mr. Campeonato")
st.caption("Sistema de gestão de campeonatos de futebol")

st.markdown(
    """
### Bem-vindo(a)!

Este sistema permite administrar competições, times, jogadores, partidas e
contratos de um campeonato de futebol.
"""
)

col1, col2, col3 = st.columns(3)
with col1:
    with st.container(border=True):
        st.subheader("📋 CRUD Básico")
        st.write(
            "Cadastro, consulta, atualização e exclusão dos registros "
            "principais, como times, jogadores, estádios e árbitros."
        )
with col2:
    with st.container(border=True):
        st.subheader("🔗 Operações Relacionais")
        st.write(
            "Cadastro de partidas (com fase, times e estádio) e registro de gols, "
            "com atualização automática do placar disparada pelo trigger do banco."
        )
with col3:
    with st.container(border=True):
        st.subheader("📊 Consultas e Rotinas")
        st.write(
            "Relatórios, consultas analíticas e execução de rotinas "
            "armazenadas no banco de dados."
        )

st.markdown(
    """
### Como usar

1. Selecione um módulo no menu lateral esquerdo.
2. Preencha os formulários ou escolha os filtros desejados.
3. Confirme a operação e acompanhe as mensagens de sucesso ou erro na tela.
4. Em caso de erro de integridade referencial, o sistema explica o motivo e
   indica como corrigir.

"""
)

st.divider()

# ---------------------------------------------------------------------------
# Teste rápido de conexão
# ---------------------------------------------------------------------------
st.subheader("Teste de conexão com o MySQL")
st.write(
    "O teste abaixo executa uma listagem simples na tabela **TIME** apenas para "
    "confirmar que a aplicação está conectada ao banco."
)

if "teste_conexao_executado" not in st.session_state:
    st.session_state.teste_conexao_executado = False

botao_testar = st.button("Testar novamente", type="primary")

if botao_testar or not st.session_state.teste_conexao_executado:
    st.session_state.teste_conexao_executado = True
    with st.spinner("Consultando a tabela TIME..."):
        testar_conexao()

st.divider()
st.caption("MR Campeonato • Interface desenvolvida com Streamlit e MySQL")