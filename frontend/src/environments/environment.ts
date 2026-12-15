/**
 * Configuración del entorno (archivo de configuración real).
 * `apiBaseUrl` es relativa: en desarrollo la atiende el proxy de `proxy.conf.json`;
 * en producción (Fase 10) la atiende nginx con la misma ruta.
 */
export const environment = {
  apiBaseUrl: '/api/v1',
  zonaHoraria: 'America/Mexico_City',
};
