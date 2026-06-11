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
