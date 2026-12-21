/** Aliases of the generated API types used by the catalogs feature (D-16: never copied by hand). */
import type { components, operations } from '../../api/schema';

export type CatalogType = components['schemas']['CatalogType'];
export type CatalogEntry = components['schemas']['CatalogResponse'];
export type CatalogPage = components['schemas']['CatalogPage'];
export type CatalogListQuery = NonNullable<operations['list_catalog']['parameters']['query']>;
