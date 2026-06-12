from pathlib import Path

files = {
    "src/App.jsx": """\
import Header from './components/Header/Header'
import Hero from './components/Hero/Hero'
import About from './components/About/About'
import Experience from './components/Experience/Experience'
import Contact from './components/Contact/Contact'
import Footer from './components/Footer/Footer'
import ParticlesBackground from './components/Particles/ParticlesBackground'
import './App.css'

export default function App() {
  return (
    <>
      <ParticlesBackground />
      <div className="page-wrapper">
        <Header />
        <main>
          <Hero />
          <About />
          <Experience />
          <Contact />
        </main>
        <Footer />
      </div>
    </>
  )
}
""",

    "src/components/Header/Header.jsx": """\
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
      className={styles.wrapper}
      initial={{ y: -80, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.6, ease: 'easeOut' }}
    >
      <nav className={[styles.nav, scrolled ? styles.scrolled : styles.transparent].join(' ')}>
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
""",

    "src/components/Hero/Hero.jsx": """\
import { motion } from 'framer-motion'
import styles from './Hero.module.css'

const fadeUp = {
  hidden: { opacity: 0, y: 30 },
  show: (delay = 0) => ({ opacity: 1, y: 0, transition: { duration: 0.7, delay, ease: 'easeOut' } }),
}

export default function Hero() {
  const scrollTo = (id) => document.querySelector(id)?.scrollIntoView({ behavior: 'smooth' })

  return (
    <section id="hero" className={styles.section}>
      <div className={styles['bg-image']} />
      <div className={styles['bg-gradient']} />
      <div className={styles.content}>
        <motion.div className={styles.badge} initial="hidden" animate="show" custom={0.1} variants={fadeUp}>
          <span className={styles['badge-dot']} />
          Médico &amp; Cirurgião-Dentista
        </motion.div>
        <motion.h1 className={styles.name} initial="hidden" animate="show" custom={0.25} variants={fadeUp}>
          Dr. Danyllo <em>Moraes</em> de Lima
        </motion.h1>
        <motion.p className={styles.subtitle} initial="hidden" animate="show" custom={0.4} variants={fadeUp}>
          Clínico Geral • Emergencista • Saúde Pública
        </motion.p>
        <motion.span className={styles['crm-tag']} initial="hidden" animate="show" custom={0.5} variants={fadeUp}>
          CRM 8216-TO • Colmeia &amp; Palmas, Tocantins
        </motion.span>
        <motion.div className={styles.actions} initial="hidden" animate="show" custom={0.6} variants={fadeUp}>
          <button className={styles['btn-primary']} onClick={() => scrollTo('#contact')}>Entrar em Contato</button>
          <button className={styles['btn-outline']} onClick={() => scrollTo('#about')}>Conhecer Trajetória</button>
        </motion.div>
      </div>
      <div className={styles['scroll-hint']}>
        <div className={styles['scroll-line']} />
        Scroll
      </div>
    </section>
  )
}
""",

    "src/components/About/About.jsx": """\
import { useRef } from 'react'
import { motion, useInView } from 'framer-motion'
import styles from './About.module.css'

const fadeUp = { hidden: { opacity: 0, y: 40 }, show: { opacity: 1, y: 0, transition: { duration: 0.7, ease: 'easeOut' } } }
const stagger = { show: { transition: { staggerChildren: 0.12 } } }
const STATS = [
  { number: '35', label: 'Anos de Idade' },
  { number: '2', label: 'Formações na Saúde' },
  { number: 'PUC', label: 'Medicina MG 2024' },
]

export default function About() {
  const ref = useRef(null)
  const inView = useInView(ref, { once: true, margin: '-80px' })

  return (
    <section id="about" className={styles.section} ref={ref}>
      <motion.div className={styles.container} initial="hidden" animate={inView ? 'show' : 'hidden'} variants={stagger}>
        <motion.div variants={fadeUp}>
          <span className={styles.tag}>Sobre o Médico</span>
          <h2 className={styles.heading}>
            Vocação para cuidar,<br /><strong>excelência</strong> em cada atendimento
          </h2>
          <p className={styles.text}>
            Médico Clínico Geral e Emergencista, formado pela Pontifícia Universidade Católica de
            Minas Gerais (PUC-MG, 2024). Com forte vocação para urgência, emergência, atenção
            básica e saúde pública, alia a experiência prévia como Cirurgião-Dentista, incluindo
            atuação em Saúde Indígena, a uma visão integral e humanizada do cuidado em saúde.
          </p>
          <motion.div className={styles.stats} variants={stagger}>
            {STATS.map((s) => (
              <motion.div key={s.number} className={styles['stat-card']} variants={fadeUp}>
                <div className={styles['stat-number']}>{s.number}</div>
                <div className={styles['stat-label']}>{s.label}</div>
              </motion.div>
            ))}
          </motion.div>
        </motion.div>
        <motion.div className={styles['image-side']} variants={fadeUp}>
          <div className={styles['image-wrapper']}>
            <div className={styles['image-placeholder']}>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.2">
                <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2" />
                <circle cx="12" cy="7" r="4" />
              </svg>
              <p>Espaço para inserir a foto depois...</p>
            </div>
          </div>
          <div className={styles['badge-floating']}>
            <strong>TO</strong>
            <span>Colmeia &amp; Palmas</span>
          </div>
        </motion.div>
      </motion.div>
    </section>
  )
}
""",

    "src/components/Experience/Experience.jsx": """\
import { useRef } from 'react'
import { motion, useInView } from 'framer-motion'
import styles from './Experience.module.css'

const stagger = { hidden: {}, show: { transition: { staggerChildren: 0.1 } } }
const fadeUp = { hidden: { opacity: 0, y: 30 }, show: { opacity: 1, y: 0, transition: { duration: 0.6, ease: 'easeOut' } } }

const IconHospital = () => (
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M3 21h18M3 10h18M3 7l9-4 9 4M4 10v11M20 10v11M8 21v-4a4 4 0 0 1 8 0v4" />
  </svg>
)
const IconStethoscope = () => (
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <circle cx="11" cy="4" r="2" />
    <path d="M13 6v6a2 2 0 0 0 2 2h1a3 3 0 0 1 0 6h-1a5 5 0 0 1-5-5V6" />
  </svg>
)
const IconLeaf = () => (
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10z" />
    <path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12" />
  </svg>
)
const IconTooth = () => (
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M12 2c-2.4 0-4 1.6-4 4 0 1.2.4 2.4 1 3.2L8 22h2l1-6h2l1 6h2l-1-12.8c.6-.8 1-2 1-3.2 0-2.4-1.6-4-4-4z" />
  </svg>
)

const EXPERIENCES = [
  {
    id: 'upa', featured: true, period: 'Recente',
    role: 'Médico Emergencista',
    org: 'UPA Sul Palmas • Hospital Luz • Prefeituras do Tocantins',
    description: 'Atuação em unidades de pronto-atendimento e hospitais de referência no Tocantins, com foco em urgência e emergência clínica, estabilização de pacientes críticos e protocolos avançados de atendimento.',
    skills: ['Urgência & Emergência', 'ACLS/BLS', 'Clínica Médica', 'Saúde Pública'],
    icon: <IconHospital />,
  },
  {
    id: 'clinica', period: 'Medicina',
    role: 'Clínico Geral',
    org: 'Atenção Básica • Tocantins',
    description: 'Atendimento à população em unidades de saúde da família, com enfoque em prevenção, diagnóstico e manejo de doenças crônicas e agudas.',
    skills: ['Atenção Básica', 'ESF', 'Medicina Preventiva'],
    icon: <IconStethoscope />,
  },
  {
    id: 'indigena', period: 'Odontologia',
    role: 'Saúde Indígena',
    org: 'SESAI • Tocantins',
    description: 'Cirurgião-Dentista em aldeias indígenas do Tocantins, atuando com respeito à diversidade cultural e cuidado odontológico integral a populações vulneráveis.',
    skills: ['Saúde Indígena', 'SESAI', 'Saúde Coletiva'],
    icon: <IconLeaf />,
  },
  {
    id: 'odonto', period: 'Odontologia',
    role: 'Cirurgião-Dentista',
    org: 'Clínica Particular • Tocantins',
    description: 'Experiência clínica em dentística, cirurgia oral menor, endodontia e periodontia, com atendimento humanizado e foco em qualidade de vida dos pacientes.',
    skills: ['Cirurgia Oral', 'Endodontia', 'Dentística', 'Periodontia'],
    icon: <IconTooth />,
  },
]

export default function Experience() {
  const ref = useRef(null)
  const inView = useInView(ref, { once: true, margin: '-80px' })

  return (
    <section id="experience" className={styles.section} ref={ref}>
      <div className={styles.container}>
        <motion.div className={styles.header} initial="hidden" animate={inView ? 'show' : 'hidden'} variants={fadeUp}>
          <span className={styles.tag}>Trajetória Profissional</span>
          <h2 className={styles.heading}>Experiência &amp; Formação</h2>
          <p className={styles.subheading}>Uma trajetória multidisciplinar que une medicina e odontologia ao serviço da saúde coletiva.</p>
        </motion.div>
        <motion.div className={styles.grid} initial="hidden" animate={inView ? 'show' : 'hidden'} variants={stagger}>
          {EXPERIENCES.map((exp) => (
            <motion.div key={exp.id} className={[styles.card, exp.featured ? styles.featured : ''].join(' ')} variants={fadeUp}>
              <div className={styles['card-top']}>
                <div className={styles['card-icon']}>{exp.icon}</div>
                <span className={styles.period}>{exp.period}</span>
              </div>
              <div className={styles.role}>{exp.role}</div>
              <div className={styles.org}>{exp.org}</div>
              <p className={styles.description}>{exp.description}</p>
              <div className={styles.skills}>{exp.skills.map((s) => <span key={s} className={styles['skill-tag']}>{s}</span>)}</div>
            </motion.div>
          ))}
        </motion.div>
      </div>
    </section>
  )
}
""",

    "src/components/Contact/Contact.jsx": """\
import { useRef } from 'react'
import { motion, useInView } from 'framer-motion'
import styles from './Contact.module.css'

const stagger = { hidden: {}, show: { transition: { staggerChildren: 0.12 } } }
const fadeUp = { hidden: { opacity: 0, y: 30 }, show: { opacity: 1, y: 0, transition: { duration: 0.65, ease: 'easeOut' } } }

const IconPhone = () => (
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.69 12a19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 3.6 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L7.91 9.91a16 16 0 0 0 6.16 6.16l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z" />
  </svg>
)
const IconMail = () => (
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <rect width="20" height="16" x="2" y="4" rx="2" />
    <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7" />
  </svg>
)
const IconPin = () => (
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z" />
    <circle cx="12" cy="10" r="3" />
  </svg>
)

const CONTACT_INFO = [
  { id: 'phone', label: 'Telefone / WhatsApp', value: '(63) 99987-0835', href: 'https://wa.me/5563999870835', icon: <IconPhone /> },
  { id: 'email', label: 'E-mail', value: 'dmldanyllo@gmail.com', href: 'mailto:dmldanyllo@gmail.com', icon: <IconMail /> },
  { id: 'location', label: 'Localização', value: 'Colmeia & Palmas — Tocantins, TO', href: null, icon: <IconPin /> },
]

export default function Contact() {
  const ref = useRef(null)
  const inView = useInView(ref, { once: true, margin: '-80px' })

  const handleSubmit = (e) => {
    e.preventDefault()
    const data = new FormData(e.target)
    const name = data.get('name')
    const msg = data.get('message')
    window.open(`https://wa.me/5563999870835?text=Olá, Dr. Danyllo! Me chamo ${name}. ${msg}`, '_blank')
  }

  return (
    <section id="contact" className={styles.section} ref={ref}>
      <motion.div className={styles.container} initial="hidden" animate={inView ? 'show' : 'hidden'} variants={stagger}>
        <motion.div className={styles.left} variants={fadeUp}>
          <span className={styles.tag}>Contato</span>
          <h2 className={styles.heading}>Vamos conversar sobre sua saúde</h2>
          <p className={styles.subtext}>Entre em contato pelo WhatsApp, e-mail ou pelo formulário para agendar sua consulta ou tirar dúvidas.</p>
          <div className={styles['info-list']}>
            {CONTACT_INFO.map((item) => (
              <div key={item.id} className={styles['info-item']}>
                <div className={styles['info-icon']}>{item.icon}</div>
                <div>
                  <div className={styles['info-label']}>{item.label}</div>
                  <div className={styles['info-value']}>
                    {item.href ? <a href={item.href} target="_blank" rel="noreferrer">{item.value}</a> : item.value}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </motion.div>
        <motion.div variants={fadeUp}>
          <div className={styles['form-card']}>
            <p className={styles['form-title']}>Enviar mensagem via WhatsApp</p>
            <form className={styles.form} onSubmit={handleSubmit}>
              <div className={styles['input-group']}>
                <div className={styles.field}><label>Nome</label><input name="name" type="text" placeholder="Seu nome" required /></div>
                <div className={styles.field}><label>Telefone</label><input name="phone" type="tel" placeholder="(00) 00000-0000" /></div>
              </div>
              <div className={styles.field}>
                <label>Assunto</label>
                <select name="subject">
                  <option value="">Selecione o assunto</option>
                  <option>Consulta Médica</option>
                  <option>Consulta Odontológica</option>
                  <option>Urgência</option>
                  <option>Outro</option>
                </select>
              </div>
              <div className={styles.field}><label>Mensagem</label><textarea name="message" rows={4} placeholder="Descreva sua necessidade..." required /></div>
              <button type="submit" className={styles['submit-btn']}>Enviar pelo WhatsApp</button>
            </form>
          </div>
        </motion.div>
      </motion.div>
    </section>
  )
}
""",

    "src/components/Footer/Footer.jsx": """\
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
""",

    "src/components/Particles/ParticlesBackground.jsx": """\
import { useCallback } from 'react'
import Particles from '@tsparticles/react'
import { loadSlim } from '@tsparticles/slim'

const OPTIONS = {
  background: { color: { value: 'transparent' } },
  fpsLimit: 40,
  particles: {
    number: { value: 38, density: { enable: true, area: 900 } },
    color: { value: ['#4a7c59', '#6fcf97', '#a8d5b5'] },
    opacity: { value: { min: 0.05, max: 0.18 }, animation: { enable: true, speed: 0.4, sync: false } },
    size: { value: { min: 1, max: 3 } },
    move: { enable: true, speed: 0.35, direction: 'none', random: true, straight: false, outModes: { default: 'out' } },
    links: { enable: true, distance: 160, color: '#4a7c59', opacity: 0.07, width: 1 },
  },
  interactivity: { events: { onHover: { enable: false }, onClick: { enable: false } } },
  detectRetina: true,
}

export default function ParticlesBackground() {
  const init = useCallback(async (engine) => { await loadSlim(engine) }, [])
  return (
    <Particles
      id="tsparticles"
      init={init}
      options={OPTIONS}
      style={{ position: 'fixed', inset: 0, zIndex: 0, pointerEvents: 'none' }}
    />
  )
}
""",
}

base = Path(__file__).parent

for rel_path, content in files.items():
    target = base / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    print(f"wrote {target}")

print("done.")
