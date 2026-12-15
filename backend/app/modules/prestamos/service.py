# ================================================================================================
# ARCHIVO: app/modules/prestamos/service.py
# CAPA: Servicio   ·   FASE: 1
#   (cambia en: F5 (operador real), F6 (transacción, idempotencia, auditoría))
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   El corazón del sistema: entrega y devolución. Toda la lógica del HOR para préstamos vive aquí.
#
# QUÉ VA AQUÍ
#   - crear(datos, operador_id) → Prestamo. Orden de validaciones, todas ANTES de guardar algo:
#       1) prestatario existe (404) y está activo (RN-02);  2) ubicación existe (404);  3) todos
#       los artículos existen (404);
#       4) todos son aptos (RN-05) y ninguno tiene entrega pendiente (RN-04) → si falla alguno,
#       ConflictoError con los artículos afectados (409);
#       5) se construye el préstamo, sus detalles con condición de entrega, el folio y el servicio
#       de entrega; 6) se guarda todo junto (RN-17).
#   - devolver(prestamo_id, datos, operador_id): carga el préstamo (404); cada detalle debe
#     pertenecer a él (RN-06) y estar pendiente (RN-07);
#       registra fecha, condición y observación; actualiza condición del artículo y lo pasa a
#       revisión si llegó dañado (RN-11);
#       crea un servicio de devolución; recalcula estado: parcial o cerrado (RN-08, RN-09). Nunca
#       cambia condicion_entrega (RN-30).
#   - obtener(id) y listar(filtros, paginacion).
#   - El operador llega como parámetro (RN-18): este service no sabe de dónde sale.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Escribe obtener y listar.
#   2. Escribe crear: primero solo las validaciones, luego la construcción.
#   3. Escribe devolver: primero las validaciones, luego los cambios.
#   4. Dibuja en papel cada método antes de escribirlo y compáralo con los diagramas FL-2 y FL-3.
#
# NO VA AQUÍ
#   - Importar FastAPI o HTTPException.
#   - Consultas SQL.
#   - Calcular indicadores de reportes (van en el módulo de reportes).
#
# REFERENCIAS
#   PT §9.2, §9.3, §10 (RN-02 a RN-11, RN-16, RN-17, RN-18, RN-30) · Workbook S6 L4
# ================================================================================================
