# Gerenciador de Campeonatos de Futebol

Projeto final da disciplina **Banco de Dados** (Departamento de Ciência da Computação — Universidade de Brasília), desenvolvido com **MySQL**, **Python** e **Streamlit**.

## Integrantes
- Fábio Alves (251020487)
- João Francisco (251037072)
- Igor Melo (251004438)
- João Rafael (251004429)

## Estrutura do Projeto
- `database/`: scripts SQL de criação do esquema (`01_schema.sql`), rotinas avançadas (`02_routines.sql` com *Views*, *Procedure* e *Trigger*) e carga inicial (`03_seed.sql`).
- `src/config/`: configuração de conexão com o MySQL (`db_connection.py`).
- `src/models/`: classes de mapeamento objeto-relacional (`jogador.py`).
- `src/repositories/`: camada de persistência (DAO) responsável por todas as operações SQL.
- `src/ui/`: interface gráfica multipágina em Streamlit (dashboard, CRUD, operações relacionais, consultas/rotinas, laboratório SQL e explorador de esquema).
- `docs/`: arquivos do Modelo Relacional (`.mwb` e `.pdf`).

## Funcionalidades da Interface
- **Dashboard:** indicadores (partidas, gols, média de gols, times, jogadores e contratos ativos) e gráficos gerados a partir de consultas agregadas ao MySQL.
- **CRUD Básico:** cadastro, atualização e exclusão de jogadores (com foto), times e partidas.
- **Operações Relacionais:** cadastro de partidas e registro de gols, com placar atualizado automaticamente pelo *trigger*.
- **Consultas e Rotinas:** relatórios das *views* (`vw_resumo_partidas` e `vw_artilharia`) e transferência de jogadores via *stored procedure*.
- **Laboratório SQL:** execução de consultas livres somente leitura (`SELECT`, `WITH`, `SHOW`, `DESCRIBE`, `EXPLAIN`) com visualização do plano de execução.
- **Explorador de Esquema:** tabelas, colunas, chaves estrangeiras, índices e diagrama do modelo lidos de `information_schema`.
- **Exportação CSV:** todas as listagens e resultados podem ser baixados em CSV.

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
   ```

   > **Nota (Windows PowerShell):** *Caso apareça o erro `PSSecurityException` ("a execução de scripts foi desabilitada neste sistema") ao executar `.\venv\Scripts\Activate.ps1`, rode o comando abaixo no PowerShell para liberar scripts locais para o seu usuário e tente ativar o ambiente virtual novamente:*
   > ```powershell
   > Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   > ```

3. **Configurar as credenciais do MySQL:**
   Crie um arquivo `.env` na raiz do projeto (ele não é versionado):
   ```env
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=root
   DB_PASSWORD=sua_senha
   DB_NAME=campeonato
   ```

4. **Executar a aplicação:**
   ```bash
   streamlit run src/ui/app.py
   ```
