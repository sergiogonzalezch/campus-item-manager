/** Catalog HTTP calls: the backend's routes/catalogs.py seen from the client. One method per endpoint. */
import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { apiUrl } from '../../core/api/api-base';
import { CatalogListQuery, CatalogPage, CatalogType } from './catalogs.models';

@Injectable({ providedIn: 'root' })
export class CatalogsApi {
  private readonly http = inject(HttpClient);

  /** GET /catalogs/{type}. Only the parameters that were given travel in the query string. */
  list(type: CatalogType, query: CatalogListQuery = {}): Observable<CatalogPage> {
    const params: Record<string, string | number | boolean> = {};
    for (const [key, value] of Object.entries(query)) {
      if (value !== undefined && value !== null) params[key] = value;
    }
    return this.http.get<CatalogPage>(apiUrl(`catalogs/${type}`), { params });
  }
}
