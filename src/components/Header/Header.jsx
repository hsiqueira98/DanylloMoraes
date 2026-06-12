import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import styles from './Header.module.css'

const NAV_LINKS = [
  { label: 'Início', href: '#hero' },
  { label: 'Sobre', href: '#about' },
  { label: 'Experiência', href: '#experience' },
  { label: 'Contato', href: '#contact' },
]

export default function Header() {
  const [scrolled, setScrolled] = useState(false)
  const [menuOpen, setMenuOpen] = useState(false)

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 40)
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => window.removeEventListener('scroll', onScroll)
  }, [])

  const handleNav = (href) => {
    setMenuOpen(false)
    document.querySelector(href)?.scrollIntoView({ behavior: 'smooth' })
  }

  return (
    <motion.div
      className={[styles.wrapper, scrolled ? styles.docked : ''].join(' ')}
      initial={{ y: -80, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.6, ease: 'easeOut' }}
    >
      <nav style={{ position: 'relative' }} className={[styles.nav, scrolled ? styles.scrolled : styles.transparent].join(' ')}>
        <div className={styles.logo}>
          <span className={styles['logo-name']}>Dr. Danyllo Moraes</span>
          <span className={styles['logo-title']}>Médico • Cirurgião-Dentista</span>
        </div>
        <ul className={[styles.links, menuOpen ? styles.open : ''].join(' ')}>
          {NAV_LINKS.map((item) => (
            <li key={item.href}>
              <span className={styles.link} onClick={() => handleNav(item.href)}>{item.label}</span>
            </li>
          ))}
          <li>
            <button className={styles['cta-btn']} onClick={() => handleNav('#contact')}>
              Agendar Consulta
            </button>
          </li>
        </ul>
        <button className={styles.hamburger} onClick={() => setMenuOpen((v) => !v)} aria-label="Menu">
          <span /><span /><span />
        </button>
      </nav>
    </motion.div>
  )
}
