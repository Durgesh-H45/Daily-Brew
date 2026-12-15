import { useEffect, useRef, useState } from 'react'
import {
  ArrowRight, ChevronLeft, ChevronRight, Clock3, Mail, MapPin, Menu, Pause, Phone, Play, X,
} from 'lucide-react'
import MenuSection from './MenuSection.jsx'
import Footer from './Footer.jsx'
import './App.css'

const base = import.meta.env.BASE_URL
const slideDuration = 5000

const slides = [
  {
    image: 'hero-1.webp',
    eyebrow: 'A Sip of Happiness',
    heading: 'Where Every Sip Tells a Story',
    subtitle: 'Start your day with our freshly brewed coffee and warm ambiance',
  },
  {
    image: 'hero-2.webp',
    eyebrow: 'Traditional & Hygiene',
    heading: 'Brewing Moments, One Cup at a Time',
    subtitle: 'Come and enjoy our delicious coffee with aesthetic area',
  },
  {
    image: 'hero-3.webp',
    eyebrow: 'Crafted with Love',
    heading: 'A Café Experience Like No Other',
    subtitle: 'Experience the perfect blend of flavors in every cup and dish.',
  },
]

const links = [
  { label: 'Home', href: '#home' },
  { label: 'Menu', href: '#menu' },
  { label: 'About Us', href: '#about-us' },
]

function Header({ hero }) {
  const [hidden, setHidden] = useState(false)
  const [drawerOpen, setDrawerOpen] = useState(false)
  const drawer = useRef(null)

  useEffect(() => {
    let previousY = Math.max(0, window.scrollY)
    let frame = 0

    function update() {
      frame = 0
      const currentY = Math.max(0, window.scrollY)
      const pastHero = hero.current.getBoundingClientRect().bottom <= 0
      setHidden(pastHero && currentY > previousY)
      previousY = currentY
    }

    function onScroll() {
      if (!frame) frame = window.requestAnimationFrame(update)
    }

    window.addEventListener('scroll', onScroll, { passive: true })
    window.addEventListener('resize', onScroll)
    return () => {
      window.removeEventListener('scroll', onScroll)
      window.removeEventListener('resize', onScroll)
      window.cancelAnimationFrame(frame)
    }
  }, [hero])

  useEffect(() => {
    const desktop = window.matchMedia('(min-width: 768px)')
    function closeOnDesktop(event) {
      if (event.matches) drawer.current?.close()
    }
    desktop.addEventListener('change', closeOnDesktop)
    return () => desktop.removeEventListener('change', closeOnDesktop)
  }, [])

  function openDrawer() {
    drawer.current.showModal()
    setDrawerOpen(true)
  }

  function closeDrawer() {
    drawer.current.close()
    setDrawerOpen(false)
  }

  return (
    <>
      <div className="info-bar">
        <div className="site-width info-inner">
          <span className="info-item info-address"><MapPin aria-hidden="true" />Gulbai Tekra, EllisBridge, Ahmedabad</span>
          <span className="info-item info-hours"><Clock3 aria-hidden="true" />Daily : 8.00 am to 10.00 pm</span>
          <a className="info-item" href="tel:9876543210"><Phone aria-hidden="true" />9876543210</a>
          <a className="info-item" href="mailto:brewbuddy@gmail.com"><Mail aria-hidden="true" />brewbuddy@gmail.com</a>
        </div>
      </div>

      <header className={`site-nav ${hidden && !drawerOpen ? 'is-hidden' : ''}`}>
        <div className="site-width nav-inner">
          <a className="brand inline-flex items-center gap-2.5" href="#home">
            <img src={`${base}images/daily-brew-mark.svg`} width="38" height="38" alt="" />
            <span>Daily Brew</span>
          </a>
          <nav className="desktop-links" aria-label="Main navigation">
            {links.map(({ label, href }) => <a key={href} href={href}>{label}</a>)}
          </nav>
          <div className="nav-actions flex items-center justify-end gap-2.5">
            <a className="login-button" href="#home">Login</a>
            <button
              className="icon-button menu-toggle"
              type="button"
              aria-label="Open navigation"
              aria-expanded={drawerOpen}
              aria-controls="mobile-navigation"
              onClick={openDrawer}
            >
              <Menu size={20} aria-hidden="true" />
            </button>
          </div>
        </div>
        <dialog
          className="mobile-drawer"
          id="mobile-navigation"
          ref={drawer}
          aria-labelledby="drawer-title"
          onClose={() => setDrawerOpen(false)}
          onClick={(event) => {
            if (event.target === event.currentTarget) closeDrawer()
          }}
        >
          <div className="drawer-panel">
            <div className="mb-6 flex items-center justify-between gap-3">
              <h2 id="drawer-title">Daily Brew</h2>
              <button className="icon-button" type="button" aria-label="Close navigation" onClick={closeDrawer}>
                <X size={20} aria-hidden="true" />
              </button>
            </div>
            <nav className="drawer-links" aria-label="Mobile navigation">
              {links.map(({ label, href }) => (
                <a key={href} href={href} onClick={closeDrawer}>{label}</a>
              ))}
              <a href="#home" onClick={closeDrawer}>Login</a>
            </nav>
          </div>
        </dialog>
      </header>
    </>
  )
}

function slideIndex(slide) {
  return ((slide % slides.length) + slides.length) % slides.length
}

function Hero({ sectionRef }) {
  const [requestedSlide, setRequestedSlide] = useState(0)
  const [{ current: slide, previous }, setVisibleSlide] = useState({ current: 0, previous: null })
  const [paused, setPaused] = useState(() => window.matchMedia('(prefers-reduced-motion: reduce)').matches)
  const timer = useRef({ slide: 0, remaining: slideDuration })
  const photos = useRef([])
  const activeIndex = slideIndex(slide)
  const previousIndex = previous === null ? null : slideIndex(previous)
  const activeSlide = slides[activeIndex]

  useEffect(() => {
    // Decode the backgrounds up front so a later transition usually has no decode work.
    for (const photo of photos.current) photo.decode().catch(() => {})
  }, [])

  useEffect(() => {
    if (requestedSlide === slide) return undefined

    let cancelled = false
    photos.current[slideIndex(requestedSlide)].decode().then(() => {
      if (!cancelled) setVisibleSlide({ current: requestedSlide, previous: slide })
    }, () => {
      if (cancelled) return
      timer.current.remaining = slideDuration
      setRequestedSlide(slide)
    })
    return () => { cancelled = true }
  }, [requestedSlide, slide])

  useEffect(() => {
    if (timer.current.slide !== slide) {
      timer.current = { slide, remaining: slideDuration }
    }
    if (paused || requestedSlide !== slide) return undefined

    const deadline = performance.now() + timer.current.remaining
    const timeout = window.setTimeout(() => setRequestedSlide((current) => current + 1), timer.current.remaining)
    return () => {
      window.clearTimeout(timeout)
      timer.current.remaining = Math.max(0, deadline - performance.now())
    }
  }, [paused, requestedSlide, slide])

  return (
    <section ref={sectionRef} className={`hero ${paused ? 'is-paused' : ''}`} aria-label="Daily Brew featured slides" style={{ '--slide-duration': `${slideDuration}ms` }}>
      <div className="hero-photos" aria-hidden="true">
        {slides.map(({ image }, index) => (
          <div key={image} className={`hero-photo ${activeIndex === index ? 'is-current' : ''} ${previousIndex === index ? 'is-outgoing' : ''}`}>
            <img
              ref={(photo) => { photos.current[index] = photo }}
              src={`${base}images/${image}`}
              alt=""
              fetchPriority={index === 0 ? 'high' : 'auto'}
              decoding="async"
            />
          </div>
        ))}
      </div>

      <div className="hero-content text-center" aria-live={paused ? 'polite' : 'off'}>
        <div className="hero-copy" key={slide}>
          <p className="hero-eyebrow">{activeSlide.eyebrow}</p>
          <h1>{activeSlide.heading}</h1>
          <p className="hero-subtitle">{activeSlide.subtitle}</p>
        </div>
        <a className="menu-cta inline-flex items-center justify-center gap-3" href="#menu">
          <span>View Menu</span><ArrowRight size={16} aria-hidden="true" />
        </a>
      </div>

      <div className="hero-controls flex items-center justify-center gap-3" role="group" aria-label="Slide controls">
        <button className="icon-button" type="button" aria-label="Previous slide" onClick={() => setRequestedSlide((current) => current - 1)}>
          <ChevronLeft size={20} aria-hidden="true" />
        </button>
        <div className="slide-progress" role="img" aria-label={`Slide ${activeIndex + 1} of ${slides.length}`}>
          {slides.map(({ image }, index) => (
            <span key={image} className={index === activeIndex ? 'is-current' : ''}>
              {index === activeIndex ? <span key={slide} className="slide-fill" /> : null}
            </span>
          ))}
        </div>
        <button className="icon-button" type="button" aria-label="Next slide" onClick={() => setRequestedSlide((current) => current + 1)}>
          <ChevronRight size={20} aria-hidden="true" />
        </button>
        <button className="icon-button pause-button" type="button" aria-label={paused ? 'Play slideshow' : 'Pause slideshow'} onClick={() => setPaused((current) => !current)}>
          {paused ? <Play size={15} aria-hidden="true" /> : <Pause size={15} aria-hidden="true" />}
        </button>
      </div>
    </section>
  )
}

function App() {
  const hero = useRef(null)

  return (
    <div id="home">
      <Header hero={hero} />
      <main className="site-width page-content">
        <Hero sectionRef={hero} />
        <MenuSection />
      </main>
      <Footer />
    </div>
  )
}

export default App
