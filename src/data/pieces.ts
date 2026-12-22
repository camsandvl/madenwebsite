import type { StoreId } from './site';
// The catalog: Maden's dining sets, from the owner's photos (retouched; originals in design/fotos/catalogo/).
// The names are provisional until the owner confirms the real ones. Descriptions only say what the photos show;
// add size, finishes and stores when Maden confirms them (the piece page shows them only when they exist).
export const rooms = { comedor: 'Comedor' } as const;
export const tables = { cuadrada: 'Cuadrada', rectangular: 'Rectangular', redonda: 'Redonda' } as const;

export interface Piece {
  slug: string; name: string; room: keyof typeof rooms; text: string;
  table: keyof typeof tables; chairs: number;
  photo: string;        // in public/catalogo/
  stores?: StoreId[];   // where to buy it, once confirmed
  size?: string; finishes?: string;
  featured?: number;    // shown on the home page, in "Algunas de nuestras piezas", in this order (1, 2, 3)
  exclusive?: boolean;
}

const set = (slug: string, name: string, table: Piece['table'], chairs: number, text: string, featured?: number): Piece =>
  ({ slug, name, room: 'comedor', table, chairs, text, photo: `/catalogo/${slug}.webp`, featured });

export const pieces: Piece[] = [
  set('comedor-milan', 'Comedor Milán', 'cuadrada', 6, 'Mesa cuadrada en tono oscuro, con la cubierta dividida por líneas en un diseño geométrico y una base central, y seis sillas de respaldo alto tapizadas en café, con costuras decorativas.'),
  set('comedor-monaco', 'Comedor Mónaco', 'rectangular', 6, 'Mesa rectangular en tono oscuro, con un panel de vidrio al centro de la cubierta y una base central, y seis sillas de respaldo alto tapizadas en color camello, con botones.'),
  set('comedor-holanda', 'Comedor Holanda', 'rectangular', 8, 'Mesa rectangular amplia en tono caoba, con un filete en la cubierta y una base con puertas, y ocho sillas de respaldo alto tapizadas en café, con costuras decorativas.'),
  set('comedor-granada', 'Comedor Granada', 'rectangular', 6, 'Mesa rectangular en tono oscuro, con un filete en la cubierta y una base central, y seis sillas con aros calados en el respaldo y tapizado beige en el respaldo y el asiento.', 2),
  set('comedor-toledo', 'Comedor Toledo', 'cuadrada', 8, 'Mesa cuadrada en tono oscuro, con un filete en la cubierta y una base central curva, y ocho sillas con ventanas en la parte alta del respaldo y tapizado beige en el respaldo y el asiento.'),
  set('comedor-valencia', 'Comedor Valencia', 'rectangular', 6, 'Mesa rectangular en tono oscuro sobre una base central calada, y seis sillas de respaldo alto con franjas tapizadas en tono claro.'),
  set('comedor-sevilla', 'Comedor Sevilla', 'rectangular', 4, 'Mesa rectangular compacta en madera de tono miel y cuatro sillas con respaldo en X y asiento tapizado en gris claro.', 1),
  set('comedor-florencia', 'Comedor Florencia', 'redonda', 4, 'Mesa redonda en tono caoba y cuatro sillas con respaldo en X y asiento tapizado en tono claro.', 3),
];
export const piece = (slug: string) => pieces.find((p) => p.slug === slug)!;
// Short line under the name, e.g. "6 sillas · mesa cuadrada"
export const summary = (p: Piece) => `${p.chairs} sillas · mesa ${tables[p.table].toLowerCase()}`;
