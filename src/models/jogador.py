from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Jogador:
    nome_completo: str
    nome_conhecido: str
    posicao_principal: str
    pe_preferencial: str
    nacionalidade: str
    data_nascimento: date
    altura_cm: int
    foto: Optional[bytes] = None
    id_jogador: Optional[int] = None

    @classmethod
    def from_dict(cls, row: dict) -> "Jogador":
        foto_raw = row.get("foto")
        foto_bytes = bytes(foto_raw) if foto_raw is not None else None
        return cls(
            id_jogador=row.get("id_jogador"),
            nome_completo=row["nome_completo"],
            nome_conhecido=row["nome_conhecido"],
            posicao_principal=row["posicao_principal"],
            pe_preferencial=row["pe_preferencial"],
            nacionalidade=row["nacionalidade"],
            data_nascimento=row["data_nascimento"],
            altura_cm=row["altura_cm"],
            foto=foto_bytes,
        )