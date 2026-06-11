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
