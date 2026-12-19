import type { StoreId } from './site';
// Sample data. Names marked (*) were seen in stores; everything else is invented until Maden confirms it.
export const rooms = { comedor: 'Comedor', sala: 'Sala', dormitorio: 'Dormitorio' } as const;
export const collections = {
  colonial: { name: 'Colonial', text: 'Molduras, tonos oscuros y el aire de las casas de antes.', kind: 'closet' },
  contemporanea: { name: 'Contemporánea', text: 'Líneas rectas y tonos claros, para espacios de hoy.', kind: 'comedor' },
} as const;
export const materials = { laminado: 'Madera laminada', pino: 'Pino' } as const;

export interface Piece {
  slug: string; name: string; room: keyof typeof rooms; collection: keyof typeof collections;
  material: keyof typeof materials; kind: string; size: string; finishes: string; text: string;
  stores: StoreId[]; isNew?: boolean;
}
export const pieces: Piece[] = [
  { slug: 'comedor-holanda', name: 'Comedor Holanda', room: 'comedor', collection: 'contemporanea', material: 'laminado', kind: 'comedor', size: '200 × 100 × 76 cm', finishes: 'Nogal, chocolate', stores: ['elektra', 'americana'], text: 'Ocho sillas tapizadas y una mesa amplia para que nadie coma en la cocina. El respaldo alto invita a quedarse en la sobremesa.' }, // *
  { slug: 'comedor-granada', name: 'Comedor Granada', room: 'comedor', collection: 'colonial', material: 'pino', kind: 'comedor', size: '160 × 90 × 76 cm', finishes: 'Caoba, chocolate', stores: ['elektra'], text: 'Seis sillas de respaldo torneado y una mesa firme, de las que pasan de una casa a la siguiente.' }, // *
  { slug: 'comedor-sevilla', name: 'Comedor Sevilla', room: 'comedor', collection: 'contemporanea', material: 'laminado', kind: 'comedor', size: '120 × 80 × 76 cm', finishes: 'Roble claro, gris', stores: ['elektra', 'way'], isNew: true, text: 'Cuatro sillas y una mesa compacta. Pensado para apartamentos y para desayunos con prisa.' }, // *
  { slug: 'modular-lisboa', name: 'Modular Lisboa', room: 'sala', collection: 'contemporanea', material: 'laminado', kind: 'tv', size: '180 × 40 × 55 cm', finishes: 'Nogal, gris', stores: ['way', 'americana'], text: 'Espacio para la televisión, las consolas y los cables que nadie quiere ver. Acepta pantallas de hasta 65 pulgadas.' },
  { slug: 'librera-lisboa', name: 'Librera Lisboa', room: 'sala', collection: 'contemporanea', material: 'laminado', kind: 'librera', size: '80 × 30 × 180 cm', finishes: 'Nogal, roble claro', stores: ['way'], isNew: true, text: 'Cinco repisas para libros, plantas y fotos. También funciona para dividir la sala del comedor.' },
  { slug: 'centro-colonial', name: 'Mesa de centro Colonial', room: 'sala', collection: 'colonial', material: 'pino', kind: 'centro', size: '100 × 60 × 45 cm', finishes: 'Caoba', stores: ['americana'], text: 'Patas torneadas y una repisa inferior para revistas y controles.' },
  { slug: 'closet-colonial', name: 'Clóset Colonial', room: 'dormitorio', collection: 'colonial', material: 'laminado', kind: 'closet', size: '150 × 52 × 210 cm', finishes: 'Caoba, chocolate', stores: ['americana'], text: 'Tres cuerpos con maletero arriba, para lo que solo se usa en diciembre. Con espacio para colgar, doblar y guardar.' }, // *
  { slug: 'ropero-palermo', name: 'Ropero Palermo', room: 'dormitorio', collection: 'contemporanea', material: 'laminado', kind: 'closet', size: '180 × 50 × 190 cm', finishes: 'Chocolate, nogal', stores: ['way'], text: 'Cuatro cuerpos para toda la familia, con gavetas amplias y barra para la ropa larga.' }, // *
  { slug: 'cama-colonial', name: 'Cama Colonial', room: 'dormitorio', collection: 'colonial', material: 'pino', kind: 'cama', size: '160 × 200 cm', finishes: 'Caoba, chocolate', stores: ['way', 'americana'], text: 'Cabecera alta con molduras y una base firme que no rechina. Disponible en matrimonial y queen.' },
  { slug: 'comoda-lisboa', name: 'Cómoda Lisboa', room: 'dormitorio', collection: 'contemporanea', material: 'laminado', kind: 'comoda', size: '100 × 45 × 85 cm', finishes: 'Roble claro, gris', stores: ['way'], isNew: true, text: 'Seis gavetas con rieles metálicos que abren completas, para encontrar también lo que quedó al fondo.' },
];
export const piece = (slug: string) => pieces.find((p) => p.slug === slug)!;
