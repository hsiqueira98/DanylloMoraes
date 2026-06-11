import { useCallback, useState, useEffect } from 'react'
import Particles from '@tsparticles/react'
import { loadSlim } from '@tsparticles/slim'

const OPTIONS = {
  background: { color: { value: 'transparent' } },
  fpsLimit: 30,
  particles: {
    number: { value: 55, density: { enable: true, area: 1200 } },
    color: { value: ['#8ab89a', '#a8cfb5', '#c8dece', '#6fa882'] },
    opacity: {
      value: { min: 0.03, max: 0.12 },
      animation: { enable: true, speed: 0.3, sync: false },
    },
    size: { value: { min: 0.6, max: 2.2 } },
    move: {
      enable: true,
      speed: 0.2,
      direction: 'none',
      random: true,
      straight: false,
      outModes: { default: 'out' },
    },
    links: {
      enable: true,
      distance: 180,
      color: '#8ab89a',
      opacity: 0.04,
      width: 0.8,
    },
    twinkle: {
      particles: { enable: true, frequency: 0.03, opacity: 0.15 },
    },
  },
  interactivity: {
    events: { onHover: { enable: false }, onClick: { enable: false } },
  },
  detectRetina: true,
}

export default function ParticlesBackground() {
  const [isMobile, setIsMobile] = useState(false)
  const init = useCallback(async (engine) => { await loadSlim(engine) }, [])

  useEffect(() => {
    const check = () => setIsMobile(window.innerWidth < 768)
    check()
    window.addEventListener('resize', check, { passive: true })
    return () => window.removeEventListener('resize', check)
  }, [])

  if (isMobile) return null

  return (
    <Particles
      id="tsparticles"
      init={init}
      options={OPTIONS}
      style={{ position: 'fixed', inset: 0, zIndex: 0, pointerEvents: 'none' }}
    />
  )
}
