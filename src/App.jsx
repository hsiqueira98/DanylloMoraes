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
      <a
        href="https://wa.me/5563999870835"
        target="_blank"
        rel="noreferrer"
        className="whatsapp-fab"
        aria-label="WhatsApp"
      >
        <svg viewBox="0 0 32 32" xmlns="http://www.w3.org/2000/svg">
          <path d="M16 0C7.163 0 0 7.163 0 16c0 2.82.736 5.463 2.027 7.754L0 32l8.489-2.004A15.93 15.93 0 0 0 16 32c8.837 0 16-7.163 16-16S24.837 0 16 0zm0 29.333a13.26 13.26 0 0 1-6.765-1.849l-.485-.288-5.039 1.189 1.212-4.904-.316-.503A13.24 13.24 0 0 1 2.667 16C2.667 8.637 8.637 2.667 16 2.667S29.333 8.637 29.333 16 23.363 29.333 16 29.333zm7.273-9.878c-.398-.199-2.356-1.163-2.72-1.295-.365-.133-.63-.199-.896.199-.265.398-1.029 1.295-1.261 1.561-.232.265-.465.298-.863.1-.398-.199-1.681-.619-3.202-1.977-1.183-1.056-1.982-2.36-2.214-2.758-.232-.398-.025-.613.174-.811.179-.178.398-.465.597-.698.199-.232.265-.398.398-.664.133-.265.066-.498-.033-.697-.1-.199-.896-2.16-1.228-2.957-.323-.775-.651-.67-.896-.682l-.764-.013c-.265 0-.697.1-1.062.498-.365.398-1.394 1.362-1.394 3.322s1.428 3.854 1.627 4.12c.199.265 2.811 4.292 6.812 6.02.952.411 1.695.657 2.274.841.955.304 1.825.261 2.513.158.767-.114 2.356-.963 2.688-1.894.332-.93.332-1.727.232-1.894-.099-.166-.364-.265-.763-.464z" />
        </svg>
      </a>
    </>
  )
}
