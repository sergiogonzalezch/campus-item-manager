# ================================================================================================
# ARCHIVO: app/modules/articulos/models.py
# CAPA: Modelo   ·   FASE: 1  (cambia en: F4 (clase base SQLAlchemy))
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   El artículo: una unidad física identificable.
#
# QUÉ VA AQUÍ
#   - Articulo: id, tipo_id, anaquel_id, nombre, etiqueta (única), numero_serie (opcional),
#     codigo_barras (único), descripcion, imagen_clave (opcional), estado_operativo,
#     condicion_actual, fecha_alta.
#   - 'nombre' no aparece en el ER de PT §7 pero sí en PT §14.3: se incluye y se confirma en la
#     Fase 3 (ver docs/Instruction.md §10).
#   - Métodos de dominio simples, sin acceso a datos: es_apto_para_prestar() según estado y
#     condición.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define el dataclass.
#   2. Escribe el método de aptitud con las reglas RN-05 y RN-28 (en revisión, baja o dañado no se
#      prestan).
#
# NO VA AQUÍ
#   - Saber si hay una entrega pendiente (eso depende de los préstamos y lo resuelve el service).
#
# REFERENCIAS
#   PT §5.1, §7, §14.3 · RN-05, RN-28
# ================================================================================================
