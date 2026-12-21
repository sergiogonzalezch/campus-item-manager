/**
 * API URLs, built from environment.apiBaseUrl ('/api/v1'). Every *.api.ts uses apiUrl();
 * none hard-codes the prefix (DRY).
 */
import { environment } from '../../../environments/environment';

/** Joins the base URL and a path without doubling slashes: apiUrl('catalogs/shelves'). */
export function apiUrl(path: string): string {
  const base = environment.apiBaseUrl.replace(/\/+$/, '');
  return `${base}/${path.replace(/^\/+/, '')}`;
}
