# Gerenciador de Campeonatos e Profissionais de Futebol

Projeto final da disciplina **Banco de Dados** (Departamento de Ciência da Computação — Universidade de Brasília), desenvolvido com **MySQL**, **Python** e **Streamlit**.

## Integrantes
* Fábio Alves (251020487)
* João Francisco (251037072)
* Igor Melo (251004438)
* João Rafael (251004429)

## Estrutura do Projeto
* `database/`: scripts SQL de criação do esquema (`01_schema.sql`), rotinas avançadas (`02_routines.sql` com *Views*, *Procedure* e *Trigger*) e carga inicial (`03_seed.sql`).
* `src/config/`: configuração de conexão com o MySQL (`db_connection.py`).
* `src/models/`: classes de mapeamento objeto-relacional (`jogador.py`).
* `src/repositories/`: camada de persistência (DAO) responsável por todas as operações SQL.
* `src/ui/`: interface gráfica multipágina desenvolvida em Streamlit.
* `docs/`: arquivos do Modelo Relacional (`.mwb` e `.pdf`).

## Como Executar

1. **Configurar o Banco de Dados (MySQL):**
   Execute os scripts na pasta `database/` nesta ordem:
   1. `database/01_schema.sql`
   2. `database/02_routines.sql`
   3. `database/03_seed.sql`

2. **Configurar o Ambiente Python:**
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
