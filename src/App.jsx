import { useEffect, useRef, useState } from 'react'
import { ArrowLeft, ArrowRight, ArrowUpRight, Check, Heart, Home, Minus, Plus, RotateCcw, Shirt, ShoppingBag, Shuffle, Sparkles, Sun, X } from 'lucide-react'
import { art, G, GARMENTS, LOOKS, OCCASIONS, rupee, SLOTS, STYLE_IMG, STYLES } from './data.js'
import { useReveal } from './useReveal.js'

const reduced = () => window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
const TABS = [['foryou', 'For you', Home], ['style', 'Style me', Sparkles], ['wardrobe', 'Wardrobe', Shirt], ['bag', 'Bag', ShoppingBag]]

export default function App() {
  // navigation inside the phone
  const [screen, setScreen] = useState('foryou')
  const [dir, setDir] = useState('tab')
  const [lookId, setLookId] = useState('commute')
  const [occ, setOcc] = useState('All')
  const [quizStep, setQuizStep] = useState(0)
  const [quiz, setQuiz] = useState({ styles: ['Quiet classics', 'Indo-western'], occ: ['Office & workdays'], fit: 'Either', colour: 'A mix' })
  // shared state
  const [saved, setSaved] = useState(['commute', 'kurta'])
  const [board, setBoard] = useState(LOOKS[0].pieces)
  const [boardEntry, setBoardEntry] = useState(LOOKS[0].pieces)
  const [slotTab, setSlotTab] = useState('top')
  const [ownedOnly, setOwnedOnly] = useState(false)
  const [swap, setSwap] = useState({})
  const [bag, setBag] = useState({ tote: 1 })
  const [toast, setToast] = useState(null)
  const [wTab, setWTab] = useState('pieces')
  const [wFilter, setWFilter] = useState('all')
  const [bump, setBump] = useState(0)
  const [heartPop, setHeartPop] = useState('')
  const bagIcon = useRef(null)
  const toastT = useRef(0)
  useReveal([])

  const look = LOOKS.find((l) => l.id === lookId)
  const go = (s, d = 'fwd') => { setDir(d); setScreen(s) }
  const say = (msg, action) => { setToast({ msg, action }); clearTimeout(toastT.current); toastT.current = setTimeout(() => setToast(null), 3000) }
  const toggleSave = (id) => {
    setHeartPop(id)
    setSaved((s) => (s.includes(id) ? s.filter((x) => x !== id) : [...s, id]))
    if (!saved.includes(id)) say('Saved to your looks.', { label: 'Undo', fn: () => setSaved((s) => s.filter((x) => x !== id)) })
  }
  const bagCount = Object.values(bag).reduce((a, b) => a + b, 0)
  const bagLines = Object.entries(bag).map(([id, q]) => ({ ...G[id], qty: q }))
  const subtotal = bagLines.reduce((a, l) => a + l.price * l.qty, 0)

  const addToBag = (id, fromEl) => {
    setBag((b) => ({ ...b, [id]: (b[id] || 0) + 1 }))   // state first, animation after
    const to = bagIcon.current
    if (fromEl && to && !reduced() && fromEl.animate) {
      const a = fromEl.getBoundingClientRect(), b = to.getBoundingClientRect()
      const g = document.createElement('img'); g.src = G[id].img; g.className = 'flyer'; g.alt = ''
      g.style.left = a.left + a.width / 2 - 28 + 'px'; g.style.top = a.top + a.height / 2 - 28 + 'px'
      document.body.appendChild(g)
      const dx = b.left + b.width / 2 - (a.left + a.width / 2), dy = b.top + b.height / 2 - (a.top + a.height / 2)
      g.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 }, { transform: `translate(${dx * .5}px, ${dy * .5 - 80}px) scale(.8)`, offset: .5 }, { transform: `translate(${dx}px, ${dy}px) scale(.3)`, opacity: .5 }], { duration: 500, easing: 'cubic-bezier(0.65,0,0.35,1)' }).onfinish = () => { g.remove(); setBump((x) => x + 1) }
    } else setBump((x) => x + 1)
    say('Added to your bag.', { label: 'View bag', fn: () => go('bag', 'tab') })
  }

  // Style me: swap one slot with the 0-80-180-340ms choreography
  const pickPiece = (gid) => {
    const g = G[gid]
    if (board[g.slot] === gid) return
    setSwap((s) => ({ ...s, [g.slot]: (s[g.slot] || 0) + 1 }))
    setBoard((b) => ({ ...b, [g.slot]: gid }))
  }
  const surprise = () => {
    const owned = GARMENTS.filter((g) => g.owned)
    const pick = (slot) => { const opts = (ownedOnly ? owned : GARMENTS).filter((g) => g.slot === slot && g.id !== board[slot]); return (opts[Math.floor(Math.random() * opts.length)] || G[board[slot]]).id }
    const order = ['bottom', 'top', 'shoes', 'extra']
    order.forEach((slot, i) => setTimeout(() => { const id = pick(slot); setSwap((s) => ({ ...s, [slot]: (s[slot] || 0) + 1 })); setBoard((b) => ({ ...b, [slot]: id })) }, reduced() ? 0 : i * 70))
    say('A fresh combination for you.')
  }
  const match = LOOKS.find((l) => l.exact && SLOTS.every(([s]) => l.pieces[s] === board[s]))
  const saveBoard = () => {
    if (match) { if (!saved.includes(match.id)) toggleSave(match.id); else say('Already in your saved looks.') }
    else say('Saved to your board drafts. (demo)')
  }
  const makeMine = () => { setBoard(look.pieces); setBoardEntry(look.pieces); go('style') }

  const shownLooks = occ === 'All' ? LOOKS.slice(1) : LOOKS.filter((l) => l.occ === occ)
  const wardrobe = GARMENTS.filter((g) => g.owned && (wFilter === 'all' || g.slot === wFilter))
  const tabActive = ['look'].includes(screen) ? 'foryou' : ['checkout', 'done'].includes(screen) ? 'bag' : screen

  useEffect(() => { if (heartPop) { const t = setTimeout(() => setHeartPop(''), 340); return () => clearTimeout(t) } }, [heartPop])

  const phoneTo = (s) => { go(s, 'tab'); document.getElementById('prototype')?.scrollIntoView({ behavior: reduced() ? 'auto' : 'smooth', block: 'center' }) }

  return (
    <div className="page">
      <header className="wrap top">
        <a href="#" className="wordmark">fancymee<span>.</span></a>
        <nav className="nav"><a href="#features">The experience</a><a href="#notes">Design notes</a></nav>
        <a href="#prototype" className="explore">Explore prototype <ArrowUpRight size={17} /></a>
      </header>

      <section className="wrap hero" id="prototype">
        <div className="hero-copy">
          <p className="kicker ld1">Your personal style edit</p>
          <h1><span className="ln"><span className="ld2">Wear</span></span><span className="ln"><span className="ld3">your</span></span><span className="ln it"><span className="ld4">mood.</span></span></h1>
          <p className="lead ld5">Outfits for your day, styled around your wardrobe.</p>
          <div className="row ld5"><button className="btn" onClick={() => phoneTo('foryou')}>Explore the app <ArrowRight size={17} /></button><a href="#features" className="btn ghost">How it works</a></div>
          <div className="htabs ld5" role="tablist" aria-label="Show an app screen">
            {TABS.map(([k, l]) => <button key={k} role="tab" aria-selected={tabActive === k} className={tabActive === k ? 'on' : ''} onClick={() => go(k, 'tab')}>{l}</button>)}
          </div>
        </div>
        <img className="hero-woman" src={art('hero-woman')} alt="Fashion illustration of a woman in an ivory kurta-palazzo with a mulberry printed dupatta" />

        <div className="phone-col">
          <div className="phone" aria-label="Fancymee interactive prototype">
            <div className="island" />
            <div className="status"><span>9:41</span><span className="sig" /></div>
            <div className={'screen ' + dir} key={screen}>

              {screen === 'welcome' && (
                <div className="scr center">
                  <p className="wm">fancymee.</p>
                  <img className="welcome-img" src={art('look-cafe')} alt="" />
                  <h2>Let’s find your kind of style.</h2>
                  <p className="muted">A little inspiration. A lot more you.</p>
                  <button className="btn wide" onClick={() => { setQuizStep(0); go('quiz') }}>Find my style</button>
                  <button className="tlink" onClick={() => go('foryou', 'tab')}>Skip for now</button>
                </div>
              )}

              {screen === 'quiz' && (
                <div className="scr">
                  <div className="qhead"><button className="icon" aria-label="Back" onClick={() => (quizStep ? setQuizStep(quizStep - 1) : go('welcome', 'back'))}><ArrowLeft size={20} /></button><div className="prog">{[0, 1, 2].map((i) => <i key={i} className={i <= quizStep ? 'on' : ''} />)}</div><small>Step {quizStep + 1} of 3</small></div>
                  <div className="qbody" key={quizStep}>
                    {quizStep === 0 && <><h2>What feels like you?</h2><p className="muted">Choose the styles you’re naturally drawn to.</p>
                      <div className="qgrid">{STYLES.map((s) => { const on = quiz.styles.includes(s); return <button key={s} className={'qopt' + (on ? ' on' : '')} aria-pressed={on} onClick={() => setQuiz((q) => ({ ...q, styles: on ? q.styles.filter((x) => x !== s) : [...q.styles, s] }))}><span className={'qimg' + (STYLE_IMG[s].startsWith('g-') ? ' flat' : '')}><img src={art(STYLE_IMG[s])} alt="" /></span><span className="qlab">{s}</span>{on && <span className="qchk"><Check size={12} strokeWidth={3} /></span>}</button> })}</div></>}
                    {quizStep === 1 && <><h2>Where does life take you?</h2><p className="muted">We’ll make your outfits work for real life.</p>
                      <div className="qlist">{OCCASIONS.map((s) => { const on = quiz.occ.includes(s); return <button key={s} className={'qrow' + (on ? ' on' : '')} aria-pressed={on} onClick={() => setQuiz((q) => ({ ...q, occ: on ? q.occ.filter((x) => x !== s) : [...q.occ, s] }))}>{s}<span className="tick">{on && <Check size={13} />}</span></button> })}</div></>}
                    {quizStep === 2 && <><h2>Make it comfortable.</h2><p className="muted">A few details help us style around you.</p>
                      {[['fit', 'Preferred fit', ['Relaxed', 'Tailored', 'Either']], ['colour', 'Colour preference', ['Neutrals', 'Colourful', 'A mix']]].map(([k, l, opts]) => (
                        <div key={k} className="qseg"><b>{l}</b><div>{opts.map((o) => <button key={o} className={quiz[k] === o ? 'on' : ''} aria-pressed={quiz[k] === o} onClick={() => setQuiz((q) => ({ ...q, [k]: o }))}>{o}</button>)}</div></div>
                      ))}
                      <div className="qcity"><Sun size={16} /> Personalise for Bhubaneswar weather</div></>}
                  </div>
                  <button className="btn wide sticky" onClick={() => (quizStep < 2 ? setQuizStep(quizStep + 1) : go('foryou'))}>{quizStep < 2 ? 'Continue' : 'Create my style edit'}</button>
                </div>
              )}

              {screen === 'foryou' && (
                <div className="scr">
                  <div className="apphead"><span className="wm">fancymee.</span><button className="avatar" aria-label="Restart onboarding" onClick={() => go('welcome', 'back')}>R</button></div>
                  <p className="weather"><Sun size={14} /> Bhubaneswar · 24°C · light layers <em>sample</em></p>
                  <h2 className="ed">Your day, styled.</h2>
                  <article className="hero-look" style={{ background: LOOKS[0].bg }}>
                    <span className="lbl">Today’s edit</span>
                    <button className={'heart' + (saved.includes('commute') ? ' on' : '') + (heartPop === 'commute' ? ' pop' : '')} aria-label="Save look" aria-pressed={saved.includes('commute')} onClick={() => toggleSave('commute')}><Heart size={18} /></button>
                    <img src={LOOKS[0].img} alt="" />
                    <span className="chip-own">3 of 4 pieces from your wardrobe</span>
                  </article>
                  <h3 className="lt">{LOOKS[0].title}</h3>
                  <p className="meta">{LOOKS[0].tag}</p>
                  <button className="btn wide" onClick={() => { setLookId('commute'); go('look') }}>View the look <ArrowRight size={16} /></button>
                  <h4 className="sub">More ways to wear today</h4>
                  <div className="occ">{['All', 'Work', 'Casual', 'Date', 'Festive'].map((o) => <button key={o} className={occ === o ? 'on' : ''} aria-pressed={occ === o} onClick={() => setOcc(o)}>{o}</button>)}</div>
                  <div className="rail" key={occ}>
                    {shownLooks.map((l) => (
                      <button key={l.id} className="mini" onClick={() => { setLookId(l.id); go('look') }}>
                        <span className="mini-img" style={{ background: l.bg }}><img src={l.img} alt="" /></span>
                        <b>{l.title}</b><small>{l.tag}</small>
                      </button>
                    ))}
                  </div>
                </div>
              )}

              {screen === 'look' && (
                <div className="scr">
                  <div className="bar"><button className="icon" aria-label="Back" onClick={() => go('foryou', 'back')}><ArrowLeft size={20} /></button><b>The look</b><button className={'icon heart-s' + (saved.includes(look.id) ? ' on' : '') + (heartPop === look.id ? ' pop' : '')} aria-label="Save look" aria-pressed={saved.includes(look.id)} onClick={() => toggleSave(look.id)}><Heart size={20} /></button></div>
                  <div className="look-img" style={{ background: look.bg }}><img src={look.img} alt="" /></div>
                  <h2 className="ed sm">{look.title}</h2>
                  <p className="muted">{look.desc}</p>
                  <p className="why">{look.why.join(' · ')}</p>
                  <h4 className="sub">{look.exact ? 'Get the look' : 'Recreate it with your pieces'}</h4>
                  {!look.exact && <p className="inspo">Editorial inspiration. The illustration is a mood; these are the closest pieces in your wardrobe.</p>}
                  <ul className="pieces">
                    {SLOTS.map(([s]) => { const g = G[look.pieces[s]]; return (
                      <li key={s}><img src={g.img} alt="" /><div><b>{g.name}</b><small>{g.owned ? 'In your wardrobe' : `Optional addition · ${rupee(g.price)}`}</small></div>
                        {!g.owned && (bag[g.id] ? <span className="added"><Check size={14} /> Added</span> : <button className="add" onClick={(e) => addToBag(g.id, e.currentTarget.closest('li').querySelector('img'))}>Add</button>)}</li>
                    ) })}
                  </ul>
                  <button className="btn wide sticky" onClick={makeMine}>Make this look mine</button>
                </div>
              )}

              {screen === 'style' && (
                <div className="scr">
                  <h2 className="ed">Style me</h2>
                  <p className="muted">Make a little magic with your wardrobe.</p>
                  <div className="board" aria-label="Styling board">
                    {SLOTS.map(([s, l]) => { const g = G[board[s]]; return (
                      <div key={s} className={'cell c-' + s}>
                        <img key={g.id + (swap[s] || 0)} className={swap[s] ? 'swap-in' : ''} src={g.img} alt={g.name} />
                        <span className="cap">{g.name}{!g.owned && <em> · {rupee(g.price)}</em>}</span>
                      </div>
                    ) })}
                  </div>
                  <div className="match-slot">{match && <div className="match" key={match.id}><img src={match.img} alt="" /><span>Matches “{match.title}”</span></div>}</div>
                  <div className="studio-tabs" role="tablist">{SLOTS.map(([s, l]) => <button key={s} role="tab" aria-selected={slotTab === s} className={slotTab === s ? 'on' : ''} onClick={() => setSlotTab(s)}>{l}</button>)}</div>
                  <div className="carousel">
                    {GARMENTS.filter((g) => g.slot === slotTab && (!ownedOnly || g.owned)).map((g) => (
                      <button key={g.id} className={'gopt' + (board[g.slot] === g.id ? ' on' : '')} aria-pressed={board[g.slot] === g.id} onClick={() => pickPiece(g.id)}>
                        <img src={g.img} alt="" /><small>{g.owned ? 'Owned' : rupee(g.price)}</small>
                      </button>
                    ))}
                  </div>
                  <div className="studio-row">
                    <label className="switch"><input type="checkbox" checked={ownedOnly} onChange={(e) => setOwnedOnly(e.target.checked)} /><span /> Owned pieces</label>
                    <button className="icon-txt" onClick={() => setBoard(boardEntry)}><RotateCcw size={15} /> Reset</button>
                    <button className="icon-txt" onClick={surprise}><Shuffle size={15} className="shuf" /> Surprise me</button>
                  </div>
                  <button className="btn wide" onClick={saveBoard}>Save this look</button>
                  <p className="fine">A styled flat-lay of real pieces, not a virtual try-on.</p>
                </div>
              )}

              {screen === 'wardrobe' && (
                <div className="scr">
                  <h2 className="ed">Your wardrobe</h2>
                  <p className="muted">Good style starts with what you own.</p>
                  <div className="stats"><div><b>{GARMENTS.filter((g) => g.owned).length}</b><small>pieces</small></div><div><b>{saved.length}</b><small>saved looks</small></div></div>
                  <div className="wtabs">{[['pieces', 'My pieces'], ['looks', 'Saved looks']].map(([k, l]) => <button key={k} className={wTab === k ? 'on' : ''} aria-pressed={wTab === k} onClick={() => setWTab(k)}>{l}</button>)}</div>
                  {wTab === 'pieces' ? (<>
                    <div className="occ">{[['all', 'All'], ['top', 'Tops'], ['bottom', 'Bottoms'], ['shoes', 'Shoes']].map(([k, l]) => <button key={k} className={wFilter === k ? 'on' : ''} onClick={() => setWFilter(k)}>{l}</button>)}</div>
                    <div className="wgrid">{wardrobe.map((g) => <div key={g.id} className="wi"><img src={g.img} alt="" /><small>{g.name}</small></div>)}</div>
                    <button className="btn ghost wide" onClick={() => go('style', 'tab')}>Style my wardrobe</button>
                  </>) : saved.length === 0 ? (
                    <div className="empty"><img src={art('rail')} alt="" /><b>Nothing saved just yet.</b><p className="muted">Find a look you love and we’ll keep it here.</p><button className="btn" onClick={() => go('foryou', 'tab')}>Discover looks</button></div>
                  ) : (
                    <div className="wgrid looks">{saved.map((id) => { const l = LOOKS.find((x) => x.id === id); return (
                      <div key={id} className="wl"><button className="wl-img" style={{ background: l.bg }} onClick={() => { setLookId(id); go('look') }}><img src={l.img} alt="" /></button><b>{l.title}</b>
                        <div className="wl-act"><button onClick={() => { setBoard(l.pieces); setBoardEntry(l.pieces); go('style') }}>Edit</button><button aria-label={'Remove ' + l.title} onClick={() => setSaved((s) => s.filter((x) => x !== id))}><X size={14} /></button></div></div>
                    ) })}</div>
                  )}
                </div>
              )}

              {screen === 'bag' && (
                <div className="scr">
                  <h2 className="ed">Your bag</h2>
                  {bagLines.length === 0 ? (
                    <div className="empty"><img src={art('gift')} alt="" /><b>Room for something lovely.</b><p className="muted">Add a finishing touch to a look you love.</p><button className="btn" onClick={() => go('foryou', 'tab')}>Explore looks</button></div>
                  ) : (<>
                    <p className="muted">A little something to complete the look.</p>
                    <ul className="bag">{bagLines.map((l) => (
                      <li key={l.id}><img src={l.img} alt="" /><div><b>{l.name}</b><small>{rupee(l.price)}</small></div>
                        <div className="qty"><button aria-label="Fewer" onClick={() => setBag((b) => { const n = { ...b }; n[l.id] > 1 ? n[l.id]-- : delete n[l.id]; return n })}><Minus size={14} /></button><span>{l.qty}</span><button aria-label="More" onClick={() => setBag((b) => ({ ...b, [l.id]: b[l.id] + 1 }))}><Plus size={14} /></button></div></li>
                    ))}</ul>
                    <div className="sum"><span>Subtotal</span><span>{rupee(subtotal)}</span></div>
                    <div className="sum"><span>Delivery</span><span>₹0</span></div>
                    <div className="sum tot"><span>Total</span><span>{rupee(subtotal)}</span></div>
                    <p className="fine">You’ve chosen pieces that work with your wardrobe.</p>
                    <button className="btn wide sticky" onClick={() => go('checkout')}>Checkout — {rupee(subtotal)}</button>
                  </>)}
                </div>
              )}

              {screen === 'checkout' && (
                <div className="scr">
                  <div className="bar"><button className="icon" aria-label="Back" onClick={() => go('bag', 'back')}><ArrowLeft size={20} /></button><b>Checkout</b><span /></div>
                  {[['Delivery address', 'Riya S. · Saheed Nagar, Bhubaneswar (sample)'], ['Delivery method', 'Standard · 2–3 days · Free'], ['Payment', 'Simulated payment (demo)']].map(([h, v]) => <div key={h} className="co"><small>{h}</small><b>{v}</b></div>)}
                  <div className="sum tot"><span>Order total</span><span>{rupee(subtotal)}</span></div>
                  <button className="btn wide" onClick={() => { go('done'); setBag({}) }}>Place demo order — {rupee(subtotal)}</button>
                  <p className="fine">This is an interactive concept. No payment will be collected.</p>
                </div>
              )}

              {screen === 'done' && (
                <div className="scr center">
                  <img className="gift" src={art('gift')} alt="" />
                  <h2>Good taste looks good on you.</h2>
                  <p className="muted">Your demo order is complete.</p>
                  <button className="btn wide" onClick={() => go('foryou', 'tab')}>Back to my style edit</button>
                  <button className="tlink" onClick={() => go('wardrobe', 'tab')}>View wardrobe</button>
                </div>
              )}
            </div>

            {toast && <div className="toast" role="status">{toast.msg}{toast.action && <button onClick={() => { toast.action.fn(); setToast(null) }}>{toast.action.label}</button>}</div>}

            {!['welcome', 'quiz'].includes(screen) && (
              <nav className="tabbar" aria-label="App">
                {TABS.map(([k, l, I]) => (
                  <button key={k} className={tabActive === k ? 'on' : ''} aria-current={tabActive === k ? 'page' : undefined} onClick={() => go(k, 'tab')}>
                    <span className="ti" ref={k === 'bag' ? bagIcon : null} key={k === 'bag' ? 'b' + bump : k}><I size={21} strokeWidth={1.6} />{k === 'bag' && bagCount > 0 && <em>{bagCount}</em>}</span>{l}
                  </button>
                ))}
              </nav>
            )}
          </div>
          <p className="cap-under">Interactive prototype · Tap to explore · <button className="tlink inline" onClick={() => go('welcome', 'back')}>Restart onboarding</button></p>
        </div>
      </section>

      <section id="features" className="wrap features">
        {[['Dress for the day', 'Weather-aware styling for wherever life takes you.', 'foryou', 'look-commute'], ['Make it yours', 'Mix pieces, discover combinations and find your own style.', 'style', 'g-shirt'], ['Shop thoughtfully', 'Build more looks from what you already love.', 'bag', 'g-tote']].map(([t, s, k, img], i) => (
          <button key={t} className="feat" data-reveal style={{ '--d': i * 100 + 'ms' }} onClick={() => phoneTo(k)}>
            <img src={art(img)} alt="" loading="lazy" /><h3>{t}</h3><p>{s}</p><span className="go">See it in the app <ArrowRight size={15} /></span>
          </button>
        ))}
      </section>

      <section id="notes" className="showcase">
        <div className="wrap show-in">
          <img src={art('rail')} alt="An open wardrobe rail with garments in ivory, sage and mulberry" loading="lazy" data-reveal />
          <div data-reveal>
            <h2>The good stuff is already in your <em>wardrobe.</em></h2>
            <p>Discover new combinations before discovering new clothes. Fancymee starts with what you own, and only suggests a purchase when it genuinely completes a look.</p>
            <button className="btn" onClick={() => phoneTo('wardrobe')}>Open your wardrobe <ArrowRight size={16} /></button>
          </div>
        </div>
      </section>

      <footer className="foot">
        <div className="wrap">
          <p className="foot-wm">fancymee<span>.</span></p>
          <p className="foot-line">Make every day a good outfit day.</p>
          <div className="foot-links"><a href="#prototype">Explore prototype</a><a href="#notes">Design notes</a><a href="#">Back to top</a></div>
          <p className="credit">Concept & art direction — Purnananda Mishra · Fictional fashion app · UI/UX portfolio concept · 2026</p>
        </div>
      </footer>
    </div>
  )
}
