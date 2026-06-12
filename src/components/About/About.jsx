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
