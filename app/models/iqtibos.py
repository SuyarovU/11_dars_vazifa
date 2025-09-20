from db.base import Base, engine
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String


class Iqtibos(Base):
    __tablename__ = "iqtibos"

    id: Mapped[int] = mapped_column(Integer, primary_key= True)
    matn: Mapped[String] = mapped_column(String, nullable= False)
    muallif: Mapped[String] = mapped_column(String, nullable= False)

Base.metadata.create_all(engine)