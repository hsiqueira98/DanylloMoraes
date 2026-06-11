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
