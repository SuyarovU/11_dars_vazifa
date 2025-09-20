from pydantic import BaseModel


class CreateIqtibos(BaseModel):
    matn: str
    muallif: str


class IqtibosResponse(BaseModel):
    pass