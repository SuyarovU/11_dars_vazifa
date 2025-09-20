from fastapi import APIRouter
from repo.iqtibos_repo import get_iqtiboslar, create_iqtibos, filter_author, delete_iqtibos, update_iqtibos, random_iqtibos
from schemas.iqtibos_schemas import CreateIqtibos


router = APIRouter(prefix="/iqtibos")


@router.post("/")
def add_iqtibos_api(data: CreateIqtibos):
    return create_iqtibos(data)
    

@router.get("/")
def get_iqtiboslar_api():
    return get_iqtiboslar()


@router.get("/filter/{muallif}")
def filter_author_api(muallif: str):
    return filter_author(muallif)


@router.get("/random")
def get_random_api():
    print("random ishladi")
    return random_iqtibos()


@router.put("/{iqtibos_id}")
def update_iqtibos_api(iqtibos_id: int, data:dict):
    return update_iqtibos(iqtibos_id, data)


@router.delete("/{iqtibos_id}")
def delete_iqtibos_api(iqtibos_id: int):
    return delete_iqtibos(iqtibos_id)





