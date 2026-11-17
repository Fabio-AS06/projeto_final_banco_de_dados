CREATE DATABASE campeonato;
USE	campeonato;

CREATE TABLE COMPETICAO {
    id_competicao   INT PRIMARY_KEY AUTO_INCREMENT,
    tipo_formato    VARCHAR(20),
    organizacao     VARCHAR(10),
    nome            VARCHAR(50),
};

CREATE TABLE EDICAO {
    id_edicao   INT PRIMARY_KEY AUTO_INCREMENT,
    data_inicio DATE,
    data_fim    DATE,
    ano         INT,
};

CREATE TABLE TIME {
    nome_fantasia VARCHAR(30),
    id_time       INT PRIMARY_KEY AUTO_INCREMENT,
    data_fundacao DATE,
    estado_pais   VARCHAR(20),
    nome_oficial  VARCHAR(30),
    cidade        VARCHAR(100),
    sigla         VARCHAR(4),
};

CREATE TABLE FASE {
    id_fase       INT PRIMARY_KEY AUTO_INCREMENT,
    nome          VARCHAR(30),
    ordem         INT,
    tipo_disputa  VARCHAR(20),

};

CREATE TABLE PARTIDA {
    id_partida                INT PRIMARY_KEY AUTO_INCREMENT,
    data_hora                 DATETIME,
    placar_penaltis_visitante INT,
    placar_penaltis_mandante  INT,
    placar_visitante          INT,
    placar_mandante           INT,
    status_partida            VARCHAR(20),
};

CREATE TABLE ESTADIO {
    id_estadio          INT PRIMARY_KEY AUTO_INCREMENT,
    cidade              VARCHAR(20),
    tipo_gramado        VARCHAR(20),
    estado              VARCHAR(20),
    capacidade_maxima   INT,

};

CREATE TABLE TECNICO {
    id_tecnico       INT PRIMARY_KEY AUTO_INCREMENT,
    nome             VARCHAR(100),
    nacionalidade    VARCHAR(40),
    licenca_formacao VARCHAR(15),
    data_nascimento  DATETIME,
};

CREATE TABLE JOGADOR{
    id_jogador          INT PRIMARY_KEY AUTO_INCREMENT,
    pe_preferencial     VARCHAR(8),
    posicao_principal   VARCHAR(10),
    nacionalidade       VARCHAR(20),
    nome_completo       VARCHAR(100),
    nome_conhecido      VARCHAR(20),
    data_nascimento     DATE,
    altura_cm           INT,
};

CREATE TABLE PREMIACAO {
    id_premiacao INT PRIMARY_KEY AUTO_INCREMENT,
    data_entrega DATE,
    categoria_premio VARCHAR(30),
};

CREATE TABLE CARTAO {
    id_cartao   INT PRIMARY_KEY AUTO_INCREMENT,
    tipo_cartao VARCHAR(10),
    minuto      VARCHAR(8),
    motivo      VARCHAR(30),
    data_cartao DATE,
};

CREATE TABLE GOL {
    id_gol  INT PRIMARY_KEY AUTO_INCREMENT,
    minuto  VARCHAR(8),
    tipo    VARCHAR(30),
};

-- fim das entidades fortes

-- inicio entidades fracas 

CREATE TABLE CONTRATO_JOGADOR {
    id_contrato             INT PRIMARY_KEY AUTO_INCREMENT,
    status_contrato_jogador VARCHAR(20),
    data_fim                DATETIME,
    data_inicio             DATETIME,
    numero_camisa           INT,
    tipo_vinculo            VARCHAR(20),
};

CREATE TABLE CONTRATO_TECNICO {
    id_contrato             INT PRIMARY_KEY AUTO_INCREMENT,
    status_contrato_tecnico VARCHAR(20),
    data_fim                DATETIME,
    data_inicio             DATETIME,
    numero_camisa           INT,
    tipo_vinculo            VARCHAR(20),
};