CREATE DATABASE IF NOT EXISTS campeonato;
USE	campeonato;

CREATE TABLE COMPETICAO (
    id_competicao   INT PRIMARY KEY AUTO_INCREMENT,
    tipo_formato    VARCHAR(20),
    organizacao     VARCHAR(10),
    nome            VARCHAR(50)
);

CREATE TABLE TIME (
    nome_fantasia VARCHAR(30),
    id_time       INT PRIMARY KEY AUTO_INCREMENT,
    data_fundacao DATE,
    estado_pais   VARCHAR(20),
    nome_oficial  VARCHAR(30),
    cidade        VARCHAR(100),
    sigla         VARCHAR(4)
);

CREATE TABLE ESTADIO (
    id_estadio          INT PRIMARY KEY AUTO_INCREMENT,
    cidade              VARCHAR(20),
    tipo_gramado        VARCHAR(20),
    estado              VARCHAR(20),
    capacidade_maxima   INT
);

CREATE TABLE TECNICO (
    id_tecnico       INT PRIMARY KEY AUTO_INCREMENT,
    nome             VARCHAR(100),
    nacionalidade    VARCHAR(40),
    licenca_formacao VARCHAR(15),
    data_nascimento  DATETIME
);

CREATE TABLE JOGADOR(
    id_jogador          INT PRIMARY KEY AUTO_INCREMENT,
    pe_preferencial     VARCHAR(8),
    posicao_principal   VARCHAR(10),
    nacionalidade       VARCHAR(20),
    nome_completo       VARCHAR(100),
    nome_conhecido      VARCHAR(20),
    data_nascimento     DATE,
    altura_cm           INT
);

CREATE TABLE ARBITRO (
	id_arbitro			INT PRIMARY KEY AUTO_INCREMENT,
    nome				VARCHAR(100),
	data_nascimento 	DATE,
    nacionalidade		VARCHAR(40),
    categoria_federacao VARCHAR(30)
);

-- entidades fortes com chaves estrangeiras

CREATE TABLE EDICAO (
    id_edicao   			INT PRIMARY KEY AUTO_INCREMENT,
    data_inicio 			DATE,
    data_fim    			DATE,
    ano         			INT,
    id_competicao			INT NOT NULL,
    id_time_campeao 		INT NULL,
    id_time_vice_campeao	INT NULL,
    CONSTRAINT fk_edicao_competicao
		FOREIGN KEY (id_competicao) REFERENCES COMPETICAO (id_competicao),
	CONSTRAINT fk_edicao_campeao
		FOREIGN KEY (id_time_campeao) REFERENCES TIME (id_time),
	CONSTRAINT fk_edicao_vice_campeao
		FOREIGN KEY (id_time_vice_campeao) REFERENCES TIME (id_time)
);

CREATE TABLE FASE (
    id_fase       INT PRIMARY KEY AUTO_INCREMENT,
    nome          VARCHAR(30),
    ordem         INT,
    tipo_disputa  VARCHAR(20),
	id_edicao	  INT NOT NULL,
    CONSTRAINT fk_fase_edicao
		FOREIGN KEY (id_edicao) REFERENCES EDICAO (id_edicao)
);

CREATE TABLE PARTIDA (
    id_partida                INT PRIMARY KEY AUTO_INCREMENT,
    data_hora                 DATETIME,
    placar_penaltis_visitante INT,
    placar_penaltis_mandante  INT,
    placar_visitante          INT,
    placar_mandante           INT,
    status_partida            VARCHAR(20),
    id_fase					  INT NOT NULL,
    id_time_mandante		  INT NOT NULL,
    id_time_visitante		  INT NOT NULL,
    id_estadio				  INT NOT NULL,
    CONSTRAINT chk_times_distintos
		CHECK (id_time_mandante <> id_time_visitante),
	CONSTRAINT fk_partida_fase
		FOREIGN KEY (id_fase) REFERENCES FASE (id_fase),
	CONSTRAINT fk_partida_mandante
		FOREIGN KEY (id_time_mandante) REFERENCES TIME (id_time),
	CONSTRAINT fk_partida_visitante
		FOREIGN KEY (id_time_visitante) REFERENCES TIME (id_time),
	CONSTRAINT fk_partida_estadio
		FOREIGN KEY (id_estadio) REFERENCES ESTADIO (id_estadio)
);

CREATE TABLE PREMIACAO (
    id_premiacao 		INT PRIMARY KEY AUTO_INCREMENT,
    data_entrega 		DATE,
    categoria_premio 	VARCHAR(30),
    id_edicao			INT NOT NULL,
    id_jogador			INT NOT NULL,
    CONSTRAINT fk_premiacao_edicao
		FOREIGN KEY (id_edicao) REFERENCES EDICAO (id_edicao),
	CONSTRAINT fk_premicao_jogador
		FOREIGN KEY (id_jogador) REFERENCES JOGADOR (id_jogador)
);

CREATE TABLE CARTAO (
    id_cartao   	INT PRIMARY KEY AUTO_INCREMENT,
    tipo_cartao 	VARCHAR(10),
    minuto      	VARCHAR(8),
    motivo      	VARCHAR(30),
    data_cartao 	DATE,
    id_partida		INT NOT NULL,
    id_jogador 		INT NULL,
    id_tecnico		INT NULL,
    CONSTRAINT chk_destinatario_cartao
		CHECK ((id_jogador IS NOT NULL AND id_tecnico IS NULL) OR (id_jogador IS NULL AND id_tecnico IS NOT NULL)),
	CONSTRAINT fk_cartao_partida
		FOREIGN KEY (id_partida) REFERENCES PARTIDA (id_partida),
	CONSTRAINT fk_cartao_jogador
		FOREIGN KEY (id_jogador) REFERENCES JOGADOR (id_jogador),
	CONSTRAINT fk_cartao_tecnico
		FOREIGN KEY (id_tecnico) REFERENCES TECNICO (id_tecnico)
);

CREATE TABLE GOL (
    id_gol  				INT PRIMARY KEY AUTO_INCREMENT,
    minuto  				VARCHAR(8),
    tipo    				VARCHAR(30),
    id_partida				INT NOT NULL,
    id_jogador_autor 		INT NOT NULL,
    id_jogador_assistente	INT NULL,
    CONSTRAINT fk_gol_partida
		FOREIGN KEY (id_partida) REFERENCES PARTIDA (id_partida),
    CONSTRAINT fk_gol_autor
		FOREIGN KEY (id_jogador_autor) REFERENCES JOGADOR (id_jogador),
	CONSTRAINT fk_gol_assistente
		FOREIGN KEY (id_jogador_assistente) REFERENCES JOGADOR (id_jogador)
);

-- fim das entidades fortes

-- inicio entidades fracas (Entidades Associativas) 

CREATE TABLE CONTRATO_JOGADOR (
    id_contrato             INT PRIMARY KEY AUTO_INCREMENT,
    status_contrato_jogador VARCHAR(20),
    data_fim                DATETIME,
    data_inicio             DATETIME,
    numero_camisa           INT,
    tipo_vinculo            VARCHAR(20),
    id_time					INT NOT NULL,
    id_jogador				INT NOT NULL,
    CONSTRAINT fk_contrato_jog_time
		FOREIGN KEY (id_time) REFERENCES TIME (id_time),
	CONSTRAINT fk_contrato_jog_jogador
		FOREIGN KEY (id_jogador) REFERENCES JOGADOR (id_jogador)
);

CREATE TABLE CONTRATO_TECNICO (
    id_contrato             INT PRIMARY KEY AUTO_INCREMENT,
    status_contrato_tecnico VARCHAR(20),
    data_fim                DATETIME,
    data_inicio             DATETIME,
    tipo_vinculo            VARCHAR(20),
    id_time					INT NOT NULL,
    id_tecnico				INT NOT NULL,
    CONSTRAINT fk_contrato_tec_time
		FOREIGN KEY (id_time) REFERENCES TIME (id_time),
	CONSTRAINT fk_contrato_tec_tecnico
		FOREIGN KEY (id_tecnico) REFERENCES TECNICO (id_tecnico)
<<<<<<< Updated upstream
);

CREATE TABLE PARTIDA_ARBITRO (
	id_partida INT NOT NULL,
    id_arbitro INT NOT NULL,
    funcao	   VARCHAR(30) DEFAULT 'Principal',
    PRIMARY KEY (id_partida, id_arbitro),
    CONSTRAINT fk_pa_partida
		FOREIGN KEY (id_partida) REFERENCES PARTIDA (id_partida),
	CONSTRAINT fk_pa_arbitro
		FOREIGN KEY (id_arbitro) REFERENCES ARBITRO (id_arbitro)
);

CREATE TABLE PARTIDA_JOGADOR (
	id_partida	INT NOT NULL,
    id_jogador	INT NOT NULL,
    titular		BOOLEAN DEFAULT TRUE,
    PRIMARY KEY (id_partida, id_jogador),
    CONSTRAINT fk_pj_partida
		FOREIGN KEY (id_partida) REFERENCES PARTIDA (id_partida),
	CONSTRAINT fk_pj_jogador
		FOREIGN KEY (id_jogador) REFERENCES JOGADOR (id_jogador)
=======
>>>>>>> Stashed changes
);

CREATE TABLE PARTIDA_ARBITRO (
	id_partida INT NOT NULL,
    id_arbitro INT NOT NULL,
    funcao	   VARCHAR(30) DEFAULT 'Principal',
    PRIMARY KEY (id_partida, id_arbitro),
    CONSTRAINT fk_pa_partida
		FOREIGN KEY (id_partida) REFERENCES PARTIDA (id_partida),
	CONSTRAINT fk_pa_arbitro
		FOREIGN KEY (id_arbitro) REFERENCES ARBITRO (id_arbitro)
);

CREATE TABLE PARTIDA_JOGADOR (
	id_partida	INT NOT NULL,
    id_jogador	INT NOT NULL,
    titular		BOOLEAN DEFAULT TRUE,
    PRIMARY KEY (id_partida, id_jogador),
    CONSTRAINT fk_pj_partida
		FOREIGN KEY (id_partida) REFERENCES PARTIDA (id_partida),
	CONSTRAINT fk_pj_jogador
		FOREIGN KEY (id_jogador) REFERENCES JOGADOR (id_jogador)
);