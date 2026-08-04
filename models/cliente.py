from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class Cliente:
    """Representa um cliente no sistema."""
    nome: str
    email: str
    telefone: str
    cpf: str
    id: Optional[int] = None
    criado_em: Optional[datetime] = None
