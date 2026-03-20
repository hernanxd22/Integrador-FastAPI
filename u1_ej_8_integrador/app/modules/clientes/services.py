from typing import List, Optional
from .schemas import ClienteCreate, ClienteRead

db_clientes: List[ClienteRead] = [
    ClienteRead(id=1, nombre="Ana García", email="ana@email.com",
                telefono="+5491112345678", limite_credito=5000.0, activo=True),
    ClienteRead(id=2, nombre="Carlos López", email="carlos@email.com",
                telefono="+5491187654321", limite_credito=15000.0, activo=False),
]
id_counter = 3


def crear(data: ClienteCreate) -> ClienteRead:
    global id_counter
    nuevo = ClienteRead(id=id_counter, **data.model_dump())
    db_clientes.append(nuevo)
    id_counter += 1
    return nuevo


def obtener_todos(skip: int = 0, limit: int = 10,
                  activo: Optional[bool] = None) -> List[ClienteRead]:
    resultado = db_clientes
    if activo is not None:
        resultado = [c for c in resultado if c.activo == activo]
    return resultado[skip: skip + limit]


def obtener_por_id(id: int) -> Optional[ClienteRead]:
    for c in db_clientes:
        if c.id == id:
            return c
    return None


def actualizar_total(id: int, data: ClienteCreate) -> Optional[ClienteRead]:
    for index, c in enumerate(db_clientes):
        if c.id == id:
            actualizado = ClienteRead(id=id, **data.model_dump())
            db_clientes[index] = actualizado
            return actualizado
    return None


def desactivar(id: int) -> Optional[ClienteRead]:
    for index, c in enumerate(db_clientes):
        if c.id == id:
            c_dict = c.model_dump()
            c_dict["activo"] = False
            actualizado = ClienteRead(**c_dict)
            db_clientes[index] = actualizado
            return actualizado
    return None


def verificar_credito(id: int, monto: float) -> Optional[dict]:
    cliente = obtener_por_id(id)
    if not cliente:
        return None
    # Regla de negocio: simulamos que ya usó el 30% del límite
    credito_usado = cliente.limite_credito * 0.30
    credito_disponible = cliente.limite_credito - credito_usado
    return {
        "id": cliente.id,
        "nombre": cliente.nombre,
        "limite_credito": cliente.limite_credito,
        "credito_disponible": round(credito_disponible, 2),
        "tiene_credito_suficiente": credito_disponible >= monto,
    }