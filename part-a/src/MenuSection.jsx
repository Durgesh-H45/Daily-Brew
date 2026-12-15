import { useEffect, useState } from 'react'
import { ChevronDown, Tag } from 'lucide-react'
import classic from './data/classic-cold-brew.json'
import hazelnut from './data/hazelnut-cold-brew.json'
import latte from './data/cafe-latte.json'
import espresso from './data/espresso.json'
import offer from './data/offer.json'
import './MenuSection.css'

const products = [classic, hazelnut, latte, espresso]
const priceFormat = new Intl.NumberFormat('en-IN', {
  style: 'currency', currency: 'INR', maximumFractionDigits: 0,
})

function calendarDate(date) {
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')
  return `${date.getFullYear()}-${month}-${day}`
}

function OfferBanner() {
  const [today, setToday] = useState(() => calendarDate(new Date()))

  useEffect(() => {
    let timeout
    function scheduleMidnight() {
      const now = new Date()
      const midnight = new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1)
      timeout = window.setTimeout(() => {
        setToday(calendarDate(new Date()))
        scheduleMidnight()
      }, midnight - now)
    }
    scheduleMidnight()
    return () => window.clearTimeout(timeout)
  }, [])

  if (today < offer.startDate || today > offer.endDate) return null

  return (
    <div className="menu-offer flex items-center justify-center gap-3 text-center">
      <Tag size={19} aria-hidden="true" />
      <p>{offer.text}</p>
    </div>
  )
}

function ProductDetails({ product }) {
  return (
    <article id="menu-product" className="product-details" aria-labelledby="menu-product-title">
      <div className="product-overview">
        <div>
          <h3 id="menu-product-title" aria-live="polite">{product.name}</h3>
          <div className="product-price flex flex-wrap items-baseline gap-3">
            <strong>{priceFormat.format(product.price)}</strong>
            {product.mrp ? <span>MRP <s>{priceFormat.format(product.mrp)}</s></span> : null}
          </div>
          <h4>Benefits</h4>
          <ul className="product-benefits">
            {product.benefits.map((benefit) => <li key={benefit}>{benefit}</li>)}
          </ul>
        </div>
        <div className="product-facts">
          <div>
            <h4>Ingredients</h4>
            <p>{product.ingredients}</p>
          </div>
          <div>
            <h4>How to serve</h4>
            <p>{product.howToServe}</p>
          </div>
        </div>
      </div>

      <div className="product-extras">
        <div className="product-faqs" key={product.id}>
          <h4>FAQs</h4>
          {product.faqs.map(({ question, answer }) => (
            <details key={question}>
              <summary>{question}<ChevronDown size={16} aria-hidden="true" /></summary>
              <p>{answer}</p>
            </details>
          ))}
        </div>
        <div className="product-reviews">
          <h4>Reviews</h4>
          {product.reviews.map(({ name, rating, text }) => (
            <figure key={name}>
              <blockquote>{text}</blockquote>
              <figcaption><span>{name}</span><span aria-label={`${rating} out of 5 stars`}>{rating}/5</span></figcaption>
            </figure>
          ))}
        </div>
      </div>
    </article>
  )
}

export default function MenuSection() {
  const [selectedId, setSelectedId] = useState(classic.id)
  const selected = products.find((product) => product.id === selectedId)

  return (
    <section id="menu" className="menu-section" aria-labelledby="menu-heading">
      <div id="offer" className="offer-anchor"><OfferBanner /></div>
      <h2 id="menu-heading" className="menu-heading">MENU</h2>
      <ul className="menu-grid" aria-label="Menu products">
        {products.map((product) => (
          <li key={product.id}>
            <button
              className="menu-card"
              type="button"
              aria-pressed={selectedId === product.id}
              aria-controls="menu-product"
              onClick={() => setSelectedId(product.id)}
            >
              <img src={`${import.meta.env.BASE_URL}images/${product.image}`} alt="" loading="lazy" decoding="async" />
              <span className="menu-card-caption">
                <span className="menu-card-name">{product.menuName}</span>
                <span className="menu-card-price">{priceFormat.format(product.price)}</span>
              </span>
            </button>
          </li>
        ))}
      </ul>
      <ProductDetails product={selected} />
    </section>
  )
}
