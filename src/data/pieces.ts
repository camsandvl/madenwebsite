import type { StoreId } from './site';
// Real pieces (from the design guide, screen 08) come first. Their photos are cut from that screen.
// The rest are sample data: names marked (*) were seen in stores; everything else is invented until Maden confirms it.
export const rooms = { comedor: 'Comedor', sala: 'Sala', dormitorio: 'Dormitorio', cocina: 'Cocina' } as const;
export const collections = {
  colonial: { name: 'Colonial', text: 'Molduras, tonos oscuros y el aire de las casas de antes.' },
  contemporanea: { name: 'Contemporánea', text: 'Líneas rectas y tonos claros, para espacios de hoy.' },
} as const;
export const materials = { laminado: 'Madera laminada', pino: 'Pino' } as const;

export interface Piece {
  slug: string; name: string; room: keyof typeof rooms; text: string; stores: StoreId[];
  collection?: keyof typeof collections; material?: keyof typeof materials;
  size?: string; finishes?: string;
  detail?: string;      // short line under the name; defaults to the material
  photo?: string;       // real photo in public/
  real?: boolean;       // confirmed by the design guide
  featured?: boolean;   // shown on the home page, in "Algunas de nuestras piezas"
  exclusive?: boolean;
}
export const pieces: Piece[] = [
  { slug: 'recamara-venecia', name: 'Recámara Venecia', room: 'dormitorio', real: true, detail: '6 piezas · fabricada para Way', photo: '/piezas/recamara-venecia.jpg', stores: ['way'], text: 'Recámara de seis piezas, fabricada para Agencias Way.' },
  { slug: 'ropero-roma', name: 'Ropero Roma', room: 'dormitorio', real: true, detail: '3 puertas · fabricado para Way', photo: '/piezas/ropero-roma.jpg', stores: ['way'], text: 'Ropero de tres puertas con espejo al centro, fabricado para Agencias Way.' },
  { slug: 'trinchante-fantasia', name: 'Trinchante Fantasía', room: 'cocina', real: true, detail: 'Mueble de cocina · fabricado para Way', photo: '/piezas/trinchante-fantasia.jpg', stores: ['way'], text: 'Mueble de cocina con vitrina superior, fabricado para Agencias Way.' },
  { slug: 'comedor-holanda', name: 'Comedor Holanda', room: 'comedor', collection: 'contemporanea', material: 'laminado', size: '200 × 100 × 76 cm', finishes: 'Nogal, chocolate', stores: ['elektra', 'americana'], text: 'Ocho sillas tapizadas y una mesa amplia para que nadie coma en la cocina. El respaldo alto invita a quedarse en la sobremesa.' }, // *
  { slug: 'comedor-granada', name: 'Comedor Granada', room: 'comedor', collection: 'colonial', material: 'pino', size: '160 × 90 × 76 cm', finishes: 'Caoba, chocolate', stores: ['elektra'], text: 'Seis sillas de respaldo torneado y una mesa firme, de las que pasan de una casa a la siguiente.' }, // *
  { slug: 'comedor-sevilla', name: 'Comedor Sevilla', room: 'comedor', collection: 'contemporanea', material: 'laminado', size: '120 × 80 × 76 cm', finishes: 'Roble claro, gris', stores: ['elektra', 'way'], featured: true, text: 'Cuatro sillas y una mesa compacta. Pensado para apartamentos y para desayunos con prisa.' }, // *
  { slug: 'modular-lisboa', name: 'Modular Lisboa', room: 'sala', collection: 'contemporanea', material: 'laminado', size: '180 × 40 × 55 cm', finishes: 'Nogal, gris', stores: ['way', 'americana'], text: 'Espacio para la televisión, las consolas y los cables que nadie quiere ver. Acepta pantallas de hasta 65 pulgadas.' },
  { slug: 'librera-lisboa', name: 'Librera Lisboa', room: 'sala', collection: 'contemporanea', material: 'laminado', size: '80 × 30 × 180 cm', finishes: 'Nogal, roble claro', stores: ['way'], featured: true, text: 'Cinco repisas para libros, plantas y fotos. También funciona para dividir la sala del comedor.' },
  { slug: 'centro-colonial', name: 'Mesa de centro Colonial', room: 'sala', collection: 'colonial', material: 'pino', size: '100 × 60 × 45 cm', finishes: 'Caoba', stores: ['americana'], text: 'Patas torneadas y una repisa inferior para revistas y controles.' },
  { slug: 'closet-colonial', name: 'Clóset Colonial', room: 'dormitorio', collection: 'colonial', material: 'laminado', size: '150 × 52 × 210 cm', finishes: 'Caoba, chocolate', stores: ['americana'], text: 'Tres cuerpos con maletero arriba, para lo que solo se usa en diciembre. Con espacio para colgar, doblar y guardar.' }, // *
  { slug: 'ropero-palermo', name: 'Ropero Palermo', room: 'dormitorio', collection: 'contemporanea', material: 'laminado', size: '180 × 50 × 190 cm', finishes: 'Chocolate, nogal', stores: ['way'], text: 'Cuatro cuerpos para toda la familia, con gavetas amplias y barra para la ropa larga.' }, // *
  { slug: 'cama-colonial', name: 'Cama Colonial', room: 'dormitorio', collection: 'colonial', material: 'pino', size: '160 × 200 cm', finishes: 'Caoba, chocolate', stores: ['way', 'americana'], text: 'Cabecera alta con molduras y una base firme que no rechina. Disponible en matrimonial y queen.' },
  { slug: 'comoda-lisboa', name: 'Cómoda Lisboa', room: 'dormitorio', collection: 'contemporanea', material: 'laminado', size: '100 × 45 × 85 cm', finishes: 'Roble claro, gris', stores: ['way'], featured: true, text: 'Seis gavetas con rieles metálicos que abren completas, para encontrar también lo que quedó al fondo.' },
];
export const piece = (slug: string) => pieces.find((p) => p.slug === slug)!;
