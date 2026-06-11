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
