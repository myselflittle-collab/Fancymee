import { useState } from 'react'

// Simple flat clothing drawings, so the concept needs no photos.
function Top({ color, style = 'tee' }) {
  return (
    <svg viewBox="0 0 100 80" width="100%" height="100%" aria-hidden="true">
      {style === 'tee' && <path d="M30 8l-20 12 8 14 8-4v42h48V30l8 4 8-14-20-12c-4 6-10 9-20 9s-16-3-20-9z" fill={color} />}
      {style === 'shirt' && <><path d="M32 6l-22 14 7 16 9-5v41h48V31l9 5 7-16-22-14-8 8h-20z" fill={color} /><path d="M50 14v58" stroke="rgba(0,0,0,.18)" strokeWidth="2" /></>}
      {style === 'kurti' && <path d="M34 6l-18 10 6 14 8-4-6 48h52l-6-48 8 4 6-14-18-10c-3 5-8 8-16 8s-13-3-16-8z" fill={color} />}
    </svg>
  )
}
function Bottom({ color, style = 'jeans' }) {
  return (
    <svg viewBox="0 0 100 90" width="100%" height="100%" aria-hidden="true">
      {style === 'jeans' && <path d="M26 4h48l6 82H58L50 30l-8 56H20z" fill={color} />}
      {style === 'skirt' && <path d="M32 4h36l20 70H12z" fill={color} />}
      {style === 'palazzo' && <path d="M28 4h44l16 82H56L50 34l-6 52H12z" fill={color} />}
    </svg>
  )
}

const LOOKS = [
  { id: 1, name: 'Sunday brunch', top: ['#F2C6C2', 'tee'], bottom: ['#2D3A5C', 'jeans'], bg: '#F7E9E4', price: 2398, by: 'Riya S.' },
  { id: 2, name: 'Office ready', top: ['#FFFFFF', 'shirt'], bottom: ['#3B3B3B', 'palazzo'], bg: '#ECEAE5', price: 3149, by: 'Ankit P.' },
  { id: 3, name: 'Festive glow', top: ['#C2477A', 'kurti'], bottom: ['#E9C46A', 'palazzo'], bg: '#FBEFD9', price: 2899, by: 'Megha D.' },
  { id: 4, name: 'Weekend walk', top: ['#9BB8A0', 'tee'], bottom: ['#E8DCCB', 'skirt'], bg: '#E7F0E8', price: 1999, by: 'Sana K.' },
]
const TOPS = [['#F2C6C2', 'tee', 'Blush tee', 699], ['#FFFFFF', 'shirt', 'White linen shirt', 1299], ['#C2477A', 'kurti', 'Rose kurti', 1199], ['#9BB8A0', 'tee', 'Sage tee', 649]]
const BOTTOMS = [['#2D3A5C', 'jeans', 'Indigo jeans', 1699], ['#3B3B3B', 'palazzo', 'Charcoal palazzo', 1850], ['#E9C46A', 'palazzo', 'Mustard palazzo', 1700], ['#E8DCCB', 'skirt', 'Linen skirt', 1350]]
const rupee = (n) => '₹' + n.toLocaleString('en-IN')
const SCREENS = [['home', 'For you'], ['style', 'Style me'], ['wardrobe', 'Wardrobe'], ['bag', 'Bag']]

function Figure({ top, bottom, bg }) {
  return (
    <div className="figure" style={{ background: bg }}>
      <div className="fig-top"><Top color={top[0]} style={top[1]} /></div>
      <div className="fig-bot"><Bottom color={bottom[0]} style={bottom[1]} /></div>
    </div>
  )
}

function Icon({ d }) {
  return <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={d} /></svg>
}
const TAB_ICONS = {
  home: 'M3 11l9-8 9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z',
  style: 'M12 3l2.5 5.5L20 11l-5.5 2.5L12 19l-2.5-5.5L4 11l5.5-2.5z',
  wardrobe: 'M5 3h14v18H5zM12 3v18M9 11v2M15 11v2',
  bag: 'M5 8h14l-1 13H6zM9 8V6a3 3 0 0 1 6 0v2',
}

export default function App() {
  const [screen, setScreen] = useState('home')
  const [liked, setLiked] = useState({ 1: true })
  const [ti, setTi] = useState(0)
  const [bi, setBi] = useState(0)
  const [bag, setBag] = useState([])
  const [saved, setSaved] = useState([LOOKS[2]])

  const t = TOPS[ti], b = BOTTOMS[bi]
  const addLook = () => setBag((x) => [...x, { name: t[2], price: t[3] }, { name: b[2], price: b[3] }])
  const total = bag.reduce((a, i) => a + i.price, 0)

  return (
    <div className="stage">
      <section className="copy">
        <div className="logo">fancy<b>mee</b></div>
        <h1>Your personal stylist, in your pocket.</h1>
        <p>Fancymee suggests outfits for your day, lets you mix tops and bottoms before you buy, and keeps your wardrobe organised. This is a UI/UX concept. Tap through the phone to explore it.</p>
        <div className="chips">
          {SCREENS.map(([k, label]) => <button key={k} className={'chip' + (screen === k ? ' on' : '')} onClick={() => setScreen(k)}>{label}</button>)}
        </div>
        <p className="credit">Concept & art direction: Purnananda Mishra · fictional brand</p>
      </section>

      <section className="phone" aria-label="Fancymee app preview">
        <div className="notch" />
        <div className="screen">
          {screen === 'home' && (
            <div className="pad">
              <div className="greet"><div><small>Good evening</small><h2>Hi Riya 👋</h2></div><span className="me">R</span></div>
              <div className="weather">Bhubaneswar · 24°C · light layers today</div>
              <h3>Looks for you</h3>
              <div className="looks">
                {LOOKS.map((l) => (
                  <div key={l.id} className="look">
                    <Figure top={l.top} bottom={l.bottom} bg={l.bg} />
                    <button className={'heart' + (liked[l.id] ? ' on' : '')} onClick={() => setLiked((x) => ({ ...x, [l.id]: !x[l.id] }))} aria-label={'Like ' + l.name}>♥</button>
                    <b>{l.name}</b><small>{rupee(l.price)} · by {l.by}</small>
                  </div>
                ))}
              </div>
            </div>
          )}

          {screen === 'style' && (
            <div className="pad">
              <h2>Style me</h2>
              <p className="muted">Mix a top and a bottom and see them together.</p>
              <Figure top={t} bottom={b} bg="#F7E9E4" />
              <div className="pick-label">Tops</div>
              <div className="swatches">{TOPS.map((x, i) => <button key={x[2]} className={'sw' + (i === ti ? ' on' : '')} style={{ background: x[0] }} onClick={() => setTi(i)} aria-label={x[2]} />)}</div>
              <div className="pick-label">Bottoms</div>
              <div className="swatches">{BOTTOMS.map((x, i) => <button key={x[2]} className={'sw' + (i === bi ? ' on' : '')} style={{ background: x[0] }} onClick={() => setBi(i)} aria-label={x[2]} />)}</div>
              <div className="look-sum"><span>{t[2]} + {b[2]}</span><b>{rupee(t[3] + b[3])}</b></div>
              <div className="two">
                <button className="btn ghost" onClick={() => setSaved((s) => [...s, { id: Date.now(), name: 'My mix', top: t, bottom: b, bg: '#F7E9E4' }])}>Save look</button>
                <button className="btn dark" onClick={addLook}>Add to bag</button>
              </div>
            </div>
          )}

          {screen === 'wardrobe' && (
            <div className="pad">
              <h2>Wardrobe</h2>
              <div className="stats"><div><b>42</b><small>items</small></div><div><b>{saved.length}</b><small>saved looks</small></div><div><b>6</b><small>worn this week</small></div></div>
              <h3>Saved looks</h3>
              <div className="looks">{saved.map((l) => <div key={l.id} className="look"><Figure top={l.top} bottom={l.bottom} bg={l.bg} /><b>{l.name}</b></div>)}</div>
            </div>
          )}

          {screen === 'bag' && (
            <div className="pad">
              <h2>Your bag</h2>
              {bag.length === 0 ? <p className="muted">Nothing here yet. Mix a look in "Style me" and add it.</p> : (
                <ul className="bag">{bag.map((i, n) => <li key={n}><span>{i.name}</span><b>{rupee(i.price)}</b></li>)}</ul>
              )}
              <div className="look-sum"><span>Total</span><b>{rupee(total)}</b></div>
              <button className="btn dark wide" disabled={!bag.length}>Checkout (demo)</button>
            </div>
          )}
        </div>
        <nav className="tabbar">
          {SCREENS.map(([k, label]) => (
            <button key={k} className={screen === k ? 'on' : ''} onClick={() => setScreen(k)}>
              <Icon d={TAB_ICONS[k]} /><span>{label}{k === 'bag' && bag.length ? ` (${bag.length})` : ''}</span>
            </button>
          ))}
        </nav>
      </section>
    </div>
  )
}
