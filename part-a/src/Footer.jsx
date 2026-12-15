import { Apple, Play } from 'lucide-react'
import './Footer.css'

const socials = [
  { name: 'Facebook', path: 'M14.2 21v-8.2H17l.4-3.2h-3.2V7.5c0-.9.3-1.6 1.6-1.6h1.7V3.1c-.3 0-1.3-.1-2.5-.1-2.5 0-4.3 1.5-4.3 4.4v2.2H8v3.2h2.7V21z' },
  { name: 'Instagram', path: 'M8 3h8a5 5 0 0 1 5 5v8a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5V8a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v8a3 3 0 0 0 3 3h8a3 3 0 0 0 3-3V8a3 3 0 0 0-3-3H8zm4 3a4 4 0 1 1 0 8 4 4 0 0 1 0-8zm0 2a2 2 0 1 0 0 4 2 2 0 0 0 0-4zm4.6-3.5a1 1 0 1 1 0 2 1 1 0 0 1 0-2z' },
  { name: 'Twitter', path: 'M21.5 6.4a7.9 7.9 0 0 1-2.2.6 3.8 3.8 0 0 0 1.7-2.1 7.6 7.6 0 0 1-2.4.9 3.8 3.8 0 0 0-6.5 3.5A10.8 10.8 0 0 1 4.3 5.4a3.8 3.8 0 0 0 1.2 5.1 3.8 3.8 0 0 1-1.7-.5 3.8 3.8 0 0 0 3 3.8 3.8 3.8 0 0 1-1.7.1 3.8 3.8 0 0 0 3.5 2.6A7.6 7.6 0 0 1 3 18.1a10.8 10.8 0 0 0 16.6-9.2v-.5a7.7 7.7 0 0 0 1.9-2z' },
  { name: 'LinkedIn', path: 'M5.4 3.5a1.8 1.8 0 1 1 0 3.6 1.8 1.8 0 0 1 0-3.6zM3.8 8.5H7v11.7H3.8zm5.3 0h3.1v1.6a3.5 3.5 0 0 1 3.2-1.9c3.4 0 4 2.2 4 5v7h-3.2V14c0-1.5 0-3.1-1.9-3.1s-2 1.5-2 3v6.3H9.1z' },
]

const quickLinks = [
  { label: 'Home', href: '#home' },
  { label: 'Offer', href: '#offer' },
  { label: 'Menu', href: '#menu' },
]

export default function Footer() {
  return (
    <footer id="about-us" className="site-footer" aria-labelledby="about-us-heading">
      <div className="site-width">
        <div className="footer-grid">
          <div>
            <h2 id="about-us-heading">About Us</h2>
            <p>Experience the best coffee, snacks, and customer service at our cozy cafeteria.</p>
          </div>

          <nav aria-labelledby="footer-links-heading">
            <h2 id="footer-links-heading">Quick Links</h2>
            <ul className="footer-list">
              {quickLinks.map(({ label, href }) => <li key={href}><a href={href}>{label}</a></li>)}
            </ul>
          </nav>

          <div>
            <h2>Contact</h2>
            <address className="footer-list">
              <p>Email: <a href="mailto:brewbuddy@gmail.com">brewbuddy@gmail.com</a></p>
              <p>Phone: <a href="tel:9876543210">9876543210</a></p>
              <p>Location: Gulbai Tekra, EllisBridge, Ahmedabad</p>
            </address>
          </div>

          <div>
            <h2>Opening Hours</h2>
            <ul className="footer-list">
              <li>Monday - Friday: <span className="whitespace-nowrap">8 AM - 10 PM</span></li>
              <li>Saturday - Sunday: <span className="whitespace-nowrap">9 AM - 11 PM</span></li>
            </ul>
          </div>

          <div>
            <h2>Follow Us</h2>
            <ul className="footer-socials flex flex-wrap gap-2">
              {socials.map(({ name, path }) => (
                <li key={name}>
                  <a href="#home" aria-label={name}>
                    <svg viewBox="0 0 24 24" fill="currentColor" fillRule="evenodd" aria-hidden="true">
                      <path d={path} />
                    </svg>
                  </a>
                </li>
              ))}
            </ul>
            <div className="footer-badges flex flex-wrap gap-2">
              <a href="#home" className="footer-badge">
                <Play size={16} aria-hidden="true" /><span>Google Play</span>
              </a>
              <a href="#home" className="footer-badge">
                <Apple size={17} aria-hidden="true" /><span>App Store</span>
              </a>
            </div>
          </div>
        </div>

        <p className="footer-copyright">Daily Brew © 2026. All Rights Reserved.</p>
      </div>
    </footer>
  )
}
