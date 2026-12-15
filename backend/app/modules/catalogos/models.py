# ================================================================================================
# ARCHIVO: app/modules/catalogos/models.py
# CAPA: Modelo   ·   FASE: 1  (cambia en: F4 (clase base SQLAlchemy))
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Entidades de los cuatro catálogos que el HOR conserva como tablas.
#
# QUÉ VA AQUÍ
#   - TipoArticulo: id, nombre (único), activo.
#   - Anaquel: id, codigo (único), descripcion, activo.
#   - UbicacionUso: id, edificio, tipo_area, descripcion, activo.
#   - ProgramaEducativo: id, codigo (único), nombre, activo.
#   - Los nombres de campos son los de las columnas del ER (PT §7) para que la Fase 4 solo cambie
#     la clase base.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define cada entidad como dataclass simple con los campos de arriba.
#   2. Todas incluyen 'activo': los catálogos se desactivan, no se borran (RN-20).
#   3. Define un alias o tipo que agrupe los cuatro catálogos si el servicio genérico lo necesita.
#
# NO VA AQUÍ
#   - Importar FastAPI o Pydantic.
#   - Reglas que dependan de otros módulos.
#
# REFERENCIAS
#   PT §5 y §7 (catálogos) · RN-20
# ================================================================================================
