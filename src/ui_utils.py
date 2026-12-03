"""Utilitários de interface compartilhados entre as páginas Streamlit."""

import pandas as pd
import streamlit as st


def _percorrer_causas(erro: Exception):
    """Percorre a cadeia de exceções (__cause__/__context__)."""
    atual: Exception | None = erro
    while atual is not None:
        yield atual
        atual = atual.__cause__ or atual.__context__


def _extrair_errno(erro: Exception) -> int | None:
    """Procura o código de erro do MySQL, inclusive em exceções encadeadas."""
    for causa in _percorrer_causas(erro):
        errno = getattr(causa, "errno", None)
        if isinstance(errno, int):
            return errno
    return None


def _detalhe_mysql(erro: Exception, errno_alvo: int) -> str:
    """Retorna a mensagem original do MySQL para o código de erro informado."""
    for causa in _percorrer_causas(erro):
        if getattr(causa, "errno", None) == errno_alvo:
            return getattr(causa, "msg", "") or ""
    return ""


def mensagem_erro_banco(erro: Exception) -> str:
    """Traduz erros técnicos do MySQL em mensagens amigáveis para a tela."""
    errno = _extrair_errno(erro)

    if errno == 1451:
        return (
            "Operação bloqueada pela integridade referencial do MySQL (erro 1451): "
            "este registro está vinculado a outros dados e não pode ser excluído. "
            "Remova ou atualize os registros dependentes antes de tentar novamente."
        )

    if errno == 1452:
        return (
            "Operação bloqueada pela integridade referencial do MySQL (erro 1452): "
            "um dos registros relacionados informado não existe. "
            "Verifique os IDs selecionados e tente novamente."
        )

    if errno == 1062:
        detalhe = _detalhe_mysql(erro, 1062)
        mensagem = (
            "Registro duplicado (erro 1062): já existe um registro com os mesmos "
            "valores de chave única. Verifique os dados informados (por exemplo, "
            "sigla do time, número de camisa ou outra combinação já cadastrada)."
        )
        return f"{mensagem} Detalhe do banco: {detalhe}" if detalhe else mensagem

    if errno == 1644:
        detalhe = _detalhe_mysql(erro, 1644)
        mensagem = (
            "Operação recusada por uma validação do banco de dados (erro 1644, "
            "lançado por SIGNAL SQLSTATE '45000' em trigger ou procedure)."
        )
        return f"{mensagem} Detalhe: {detalhe}" if detalhe else mensagem

    if isinstance(erro, ConnectionError):
        return str(erro)

    return f"Erro ao acessar o banco de dados: {erro}"


def linhas_para_csv(linhas) -> bytes:
    """Converte linhas (lista de dicts ou DataFrame) em CSV compatível com Excel."""
    if isinstance(linhas, pd.DataFrame):
        df = linhas
    else:
        df = pd.DataFrame(linhas)
    return df.to_csv(index=False).encode("utf-8-sig")


def botao_download_csv(
    rotulo: str, dados, nome_arquivo: str, key: str
) -> None:
    """Renderiza um botão de download CSV apenas quando há dados."""
    if dados is None or len(dados) == 0:
        return
    st.download_button(
        rotulo,
        data=linhas_para_csv(dados),
        file_name=nome_arquivo,
        mime="text/csv",
        key=key,
    )


def sanitizar_linhas(linhas: list[dict]) -> list[dict]:
    """Troca valores binários por um resumo textual, evitando bytes na tela."""
    resultado = []
    for linha in linhas:
        nova = {}
        for coluna, valor in linha.items():
            if isinstance(valor, (bytes, bytearray, memoryview)):
                nova[coluna] = f"<binário: {len(bytes(valor))} bytes>"
            else:
                nova[coluna] = valor
        resultado.append(nova)
    return resultado
