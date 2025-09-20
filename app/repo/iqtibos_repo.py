from schemas.iqtibos_schemas import CreateIqtibos
from db.base import Session
from models.iqtibos import Iqtibos
import random


session = Session()



def create_iqtibos(data: CreateIqtibos):
    iqtibos_db =Iqtibos(**data.model_dump())
    session.add(iqtibos_db)
    session.commit()
    session.refresh(iqtibos_db)
    return  iqtibos_db
    

def get_iqtiboslar():
    return session.query(Iqtibos).all()


def random_iqtibos():
    iqtiboslar = session.query(Iqtibos).all()
    iqtibos = random.choice(iqtiboslar)
    return iqtibos


def filter_author(muallif: str):
    return session.query(Iqtibos).filter_by(muallif = muallif).all()
    

def delete_iqtibos(iqtibos_id: int):
    iqtibos_db = session.query(Iqtibos).filter_by(id = iqtibos_id).first()
    if iqtibos_db:
        session.delete(iqtibos_db)
        session.commit()
        return "Iqtibos o'chirildi!"
    

def update_iqtibos(iqtibos_id: int ,data: dict):
    iqtibos_db = session.query(Iqtibos).filter_by(id = iqtibos_id).first()
    if iqtibos_db:
        for k, v in data.items():
            setattr(iqtibos_db, k, v)
            session.commit()
        return "Iqtibos yangilandi!"
    
