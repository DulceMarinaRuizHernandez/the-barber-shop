import json
import os
from datetime import datetime

ARCHIVO_CITAS = "citas.json"

def guardar_cita(fecha, hora, barbero, servicio):
    """Guarda la cita agendada en un archivo JSON (acumula múltiples citas)"""
    cita = {
        "id": datetime.now().strftime("%Y%m%d%H%M%S"),
        "fecha": fecha,
        "hora": hora,
        "barbero": barbero,
        "servicio": servicio,
        "fecha_creacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    try:
        # Cargar citas existentes
        citas = []
        if os.path.exists(ARCHIVO_CITAS):
            with open(ARCHIVO_CITAS, "r") as f:
                citas = json.load(f)
        
        # Agregar nueva cita
        citas.append(cita)
        
        # Guardar todas las citas
        with open(ARCHIVO_CITAS, "w") as f:
            json.dump(citas, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error al guardar cita: {e}")
        return False

def cargar_citas():
    """Carga todas las citas guardadas"""
    try:
        if os.path.exists(ARCHIVO_CITAS):
            with open(ARCHIVO_CITAS, "r") as f:
                return json.load(f)
    except Exception as e:
        print(f"Error al cargar citas: {e}")
    
    return []

def cancelar_cita(cita_id):
    """Elimina una cita específica por ID"""
    try:
        citas = cargar_citas()
        citas = [c for c in citas if c["id"] != cita_id]
        
        if citas:
            with open(ARCHIVO_CITAS, "w") as f:
                json.dump(citas, f, indent=2, ensure_ascii=False)
        else:
            if os.path.exists(ARCHIVO_CITAS):
                os.remove(ARCHIVO_CITAS)
        return True
    except Exception as e:
        print(f"Error al cancelar cita: {e}")
    
    return False

def hay_citas():
    """Verifica si existen citas agendadas"""
    return len(cargar_citas()) > 0

def obtener_horarios_ocupados(fecha):
    """Devuelve los horarios ocupados para una fecha específica"""
    citas = cargar_citas()
    horarios_ocupados = [c["hora"] for c in citas if c["fecha"] == fecha]
    return horarios_ocupados

def obtener_horarios_disponibles(fecha, todos_los_horarios):
    """Devuelve los horarios disponibles para una fecha"""
    ocupados = obtener_horarios_ocupados(fecha)
    return [h for h in todos_los_horarios if h not in ocupados]

def obtener_cita_por_id(cita_id):
    """Obtiene una cita específica por ID"""
    citas = cargar_citas()
    for cita in citas:
        if cita["id"] == cita_id:
            return cita
    return None

def actualizar_cita(cita_id, fecha, hora, barbero, servicio):
    """Actualiza una cita existente"""
    try:
        citas = cargar_citas()
        cita_actualizada = False
        
        for cita in citas:
            if cita["id"] == cita_id:
                cita["fecha"] = fecha
                cita["hora"] = hora
                cita["barbero"] = barbero
                cita["servicio"] = servicio
                cita_actualizada = True
                break
        
        if cita_actualizada:
            with open(ARCHIVO_CITAS, "w") as f:
                json.dump(citas, f, indent=2, ensure_ascii=False)
            return True
        return False
    except Exception as e:
        print(f"Error al actualizar cita: {e}")
        return False
