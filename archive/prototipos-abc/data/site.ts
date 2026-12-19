// Put the real number here (country code first, e.g. 50255555555). Empty = WhatsApp asks who to send to.
export const whatsappNumber = '';
export const wa = (text = 'Hola, quisiera información sobre los muebles Maden.') =>
  `https://wa.me/${whatsappNumber}?text=${encodeURIComponent(text)}`;

export type StoreId = 'elektra' | 'way' | 'americana';
export const stores: Record<StoreId, { name: string; url: string; cta: string; tip: string; branches?: string }> = {
  elektra: {
    name: 'Elektra',
    url: 'https://www.elektra.com.gt/maden',
    cta: 'Ver muebles en Elektra',
    tip: 'Encuentra nuestros comedores en su tienda en línea y en sus sucursales.',
  },
  way: {
    name: 'Agencias Way',
    url: 'https://agenciasway.com.gt/categorias/muebles/',
    cta: 'Ver muebles en Agencias Way',
    tip: 'Entra a Muebles y elige comedores o roperos. Nuestras piezas están junto a las de otras marcas.',
  },
  americana: {
    name: 'Americana 2000',
    url: 'https://americana2000.com/',
    cta: 'Ver muebles en Americana 2000',
    tip: 'Entra a Muebles y elige comedor o clósets. Nuestras piezas están junto a las de otras marcas.',
    branches: 'https://americana2000.com/ubicaciones-y-horarios/',
  },
};

export const options = [
  { id: 'a', name: 'La vitrina' },
  { id: 'b', name: 'Hecho por Maden' },
  { id: 'c', name: 'El catálogo' },
] as const;

export const navs: Record<string, { href: string; label: string }[]> = {
  a: [
    { href: '/a#muebles', label: 'Muebles' },
    { href: '/a#respaldo', label: 'Garantía' },
    { href: '/a#maden', label: 'Quiénes somos' },
    { href: '/a#preguntas', label: 'Preguntas' },
    { href: '/a#donde-comprar', label: 'Dónde comprar' },
  ],
  b: [
    { href: '/b', label: 'Inicio' },
    { href: '/b/nosotros', label: 'Nosotros' },
    { href: '/b/muebles', label: 'Muebles' },
    { href: '/b/donde-comprar', label: 'Dónde comprar' },
  ],
  c: [
    { href: '/c', label: 'Inicio' },
    { href: '/c/catalogo', label: 'Catálogo' },
    { href: '/c/nosotros', label: 'Nosotros' },
    { href: '/c/donde-comprar', label: 'Dónde comprar' },
  ],
};
