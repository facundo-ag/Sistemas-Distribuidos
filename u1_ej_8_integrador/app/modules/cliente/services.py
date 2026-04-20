from typing import List, Optional
from .schemas import ClienteCreate, ClienteRead, ClienteUpdate

db_clientes: List[ClienteRead] = []
id_counter = 1


def crear(data: ClienteCreate) -> ClienteRead:
    global id_counter
    nuevo = ClienteRead(id=id_counter, **data.model_dump())
    db_clientes.append(nuevo)
    id_counter += 1
    return nuevo


def obtener_todos(skip: int, limit: int, nombre: Optional[str] = None, activo: Optional[bool] = None) -> List[ClienteRead]:
    resultado = db_clientes
    if nombre:
        resultado = [c for c in resultado if nombre.lower() in c.nombre.lower()]
    if activo is not None:
        resultado = [c for c in resultado if c.activo == activo]
    return resultado[skip : skip + limit]


def obtener_por_id(id: int) -> Optional[ClienteRead]:
    for c in db_clientes:
        if c.id == id:
            return c
    return None


def actualizar_total(id: int, data: ClienteCreate) -> Optional[ClienteRead]:
    for index, c in enumerate(db_clientes):
        if c.id == id:
            cliente_actualizado = ClienteRead(id=id, **data.model_dump())
            db_clientes[index] = cliente_actualizado
            return cliente_actualizado
    return None


def actualizar_parcial(id: int, data: ClienteUpdate) -> Optional[ClienteRead]:
    for index, c in enumerate(db_clientes):
        if c.id == id:
            update_data = data.model_dump(exclude_unset=True)
            cliente_existente_dict = c.model_dump()
            cliente_existente_dict.update(update_data)
            cliente_actualizado = ClienteRead(**cliente_existente_dict)
            db_clientes[index] = cliente_actualizado
            return cliente_actualizado
    return None


def desactivar(id: int) -> Optional[ClienteRead]:
    for index, c in enumerate(db_clientes):
        if c.id == id:
            c_dict = c.model_dump()
            c_dict["activo"] = False
            cliente_actualizado = ClienteRead(**c_dict)
            db_clientes[index] = cliente_actualizado
            return cliente_actualizado
    return None


def calcular_descuento_compra(id: int, monto_compra: float) -> Optional[dict]:
    cliente = obtener_por_id(id)
    if not cliente:
        return None

    descuento_aplicable = 0.0
    if cliente.activo:
        descuento_aplicable += 5.0
        
    if monto_compra > 1000:
        descuento_aplicable += cliente.descuento_vip

    descuento_aplicable = min(descuento_aplicable, 50.0)

    return {
        "cliente_id": cliente.id,
        "descuento_aplicable": descuento_aplicable,
        "activo": cliente.activo,
    }
