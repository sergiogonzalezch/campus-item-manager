/**
 * Environment configuration (real configuration file).
 * `apiBaseUrl` is relative: in development the `proxy.conf.json` proxy serves it;
 * in production (Phase 10) nginx serves it under the same path.
 */
export const environment = {
  apiBaseUrl: '/api/v1',
  timezone: 'America/Mexico_City',
};
