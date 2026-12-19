// Put the real number here (country code first, e.g. 50255555555). Empty = WhatsApp asks who to send to.
export const whatsappNumber = '';
export const wa = (text = 'Hola, quisiera información sobre Muebles Maden.') =>
  `https://wa.me/${whatsappNumber}?text=${encodeURIComponent(text)}`;

export type StoreId = 'elektra' | 'way' | 'americana';
export const stores: Record<StoreId, { name: string; url: string }> = {
  elektra: { name: 'Elektra', url: 'https://www.elektra.com.gt/maden' },
  way: { name: 'Agencias Way', url: 'https://agenciasway.com.gt/categorias/muebles/' },
  americana: { name: 'Americana 2000', url: 'https://americana2000.com/' },
};

export const nav = [
  { href: '/', label: 'Inicio' },
  { href: '/catalogo', label: 'Catálogo' },
  { href: '/#carta', label: 'Nosotros' },
  { href: '/#calidad', label: 'Nuestra calidad' },
  { href: '/#tiendas', label: 'Dónde comprar' },
];
