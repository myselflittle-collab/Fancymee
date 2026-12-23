export const art = (n) => `/art/${n}.webp`
export const rupee = (n) => '₹' + n.toLocaleString('en-IN')

// Daily edits. `pieces` refer to GARMENTS ids; owned pieces have no price shown.
export const LOOKS = [
  { id: 'commute', exact: true, title: 'The softer commute', tag: 'Light layers · Office to café', occ: 'Work', img: art('look-commute'), bg: '#DCE3D4',
    why: ['Light fabrics', 'Easy layering', 'All-day comfort'], desc: 'An airy mulberry shirt, relaxed ivory trousers and everyday flats. Comfortable enough for work, polished enough for plans afterwards.',
    pieces: { top: 'shirt', bottom: 'trousers', shoes: 'sandals', extra: 'tote' } },
  { id: 'cafe', exact: false, title: 'A little café romance', tag: 'Soft florals · Weekend', occ: 'Date', img: art('look-cafe'), bg: '#EBD3CA',
    why: ['Breathable cotton', 'Easy movement', 'Sunset ready'], desc: 'A floral midi with a cardigan thrown over the shoulders for when the evening cools.',
    pieces: { top: 'blouse', bottom: 'skirt', shoes: 'juttis', extra: 'earrings' } },
  { id: 'colour', exact: false, title: 'Colour outside the lines', tag: 'Bold co-ord · Casual', occ: 'Casual', img: art('look-colour'), bg: '#F2E2C4',
    why: ['Statement colour', 'One-piece easy', 'Scarf adds play'], desc: 'A mustard co-ord set and a printed scarf: one decision, a whole mood.',
    pieces: { top: 'tee', bottom: 'palazzo', shoes: 'sandals', extra: 'earrings' } },
  { id: 'kurta', exact: true, title: 'The everyday kurta', tag: 'Cotton calm · Work', occ: 'Work', img: art('look-kurta'), bg: '#DCE3D4',
    why: ['Humid-day friendly', 'Classic lines', 'Jhumka sparkle'], desc: 'A sage cotton kurta with straight pants and small jhumkas, made for long, warm days.',
    pieces: { top: 'kurta', bottom: 'trousers', shoes: 'juttis', extra: 'earrings' } },
  { id: 'festive', exact: false, title: 'Festive evening', tag: 'Silk & gold · Festive', occ: 'Festive', img: art('look-festive'), bg: '#EBD3CA',
    why: ['Rich silk', 'Gold border glow', 'Family occasion'], desc: 'Deep wine silk with a quiet gold border, for evenings that deserve a little ceremony.',
    pieces: { top: 'blouse', bottom: 'palazzo', shoes: 'juttis', extra: 'earrings' } },
  { id: 'denim', exact: false, title: 'Weekend denim', tag: 'Easy classic · Casual', occ: 'Casual', img: art('look-denim'), bg: '#E4E7EC',
    why: ['Wear-anywhere denim', 'Tied-shirt ease', 'Low effort'], desc: 'Indigo straight jeans and a crisp white shirt tied at the waist. Done.',
    pieces: { top: 'tee', bottom: 'jeans', shoes: 'sandals', extra: 'tote' } },
]

export const SLOTS = [['top', 'Tops'], ['bottom', 'Bottoms'], ['shoes', 'Shoes'], ['extra', 'Extras']]
export const GARMENTS = [
  { id: 'shirt', slot: 'top', name: 'Mulberry linen shirt', owned: true, img: art('g-shirt') },
  { id: 'kurta', slot: 'top', name: 'Sage cotton kurta', owned: true, img: art('g-kurta') },
  { id: 'tee', slot: 'top', name: 'Ivory relaxed tee', owned: true, img: art('g-tee') },
  { id: 'blouse', slot: 'top', name: 'Floral wrap blouse', owned: false, price: 1299, img: art('g-blouse') },
  { id: 'trousers', slot: 'bottom', name: 'Ivory wide-leg trousers', owned: true, img: art('g-trousers') },
  { id: 'jeans', slot: 'bottom', name: 'Indigo straight jeans', owned: true, img: art('g-jeans') },
  { id: 'skirt', slot: 'bottom', name: 'Pleated midi skirt', owned: false, price: 1499, img: art('g-skirt') },
  { id: 'palazzo', slot: 'bottom', name: 'Mustard palazzo', owned: false, price: 1199, img: art('g-palazzo') },
  { id: 'sandals', slot: 'shoes', name: 'Almond flat sandals', owned: true, img: art('g-sandals') },
  { id: 'juttis', slot: 'shoes', name: 'Embroidered juttis', owned: false, price: 999, img: art('g-juttis') },
  { id: 'tote', slot: 'extra', name: 'Woven everyday tote', owned: false, price: 899, img: art('g-tote') },
  { id: 'earrings', slot: 'extra', name: 'Pearl drop earrings', owned: false, price: 499, img: art('g-earrings') },
]
export const G = Object.fromEntries(GARMENTS.map((g) => [g.id, g]))

export const STYLES = ['Quiet classics', 'Indo-western', 'Soft romance', 'Street chic', 'Colour lover', 'Minimal muse']
export const STYLE_IMG = { 'Quiet classics': 'look-commute', 'Indo-western': 'look-kurta', 'Soft romance': 'look-cafe', 'Street chic': 'look-denim', 'Colour lover': 'look-colour', 'Minimal muse': 'g-tee' }
export const OCCASIONS = ['Office & workdays', 'College & everyday', 'Coffee dates & weekends', 'Festive gatherings', 'Evening plans', 'Travel & holidays']
