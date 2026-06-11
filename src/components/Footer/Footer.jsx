import styles from './Footer.module.css'

const NAV_LINKS = [
  { label: 'Início', href: '#hero' },
  { label: 'Sobre', href: '#about' },
  { label: 'Experiência', href: '#experience' },
  { label: 'Contato', href: '#contact' },
]

export default function Footer() {
  const scrollTo = (href) => document.querySelector(href)?.scrollIntoView({ behavior: 'smooth' })
  return (
    <footer className={styles.footer}>
      <div className={styles.container}>
        <div className={styles.top}>
          <div>
            <div className={styles['brand-name']}>Dr. Danyllo Moraes de Lima</div>
            <div className={styles['brand-sub']}>Médico Clínico Geral &amp; Cirurgião-Dentista</div>
          </div>
          <nav>
            <ul className={styles['nav-links']}>
              {NAV_LINKS.map((item) => (
                <li key={item.href}><span className={styles['nav-link']} onClick={() => scrollTo(item.href)}>{item.label}</span></li>
              ))}
            </ul>
          </nav>
        </div>
        <div className={styles.bottom}>
          <span className={styles.copy}>&copy; {new Date().getFullYear()} Dr. Danyllo Moraes de Lima. Todos os direitos reservados.</span>
          <span className={styles.crm}>CRM 8216-TO</span>
        </div>
      </div>
    </footer>
  )
}
