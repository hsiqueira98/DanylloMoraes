import pathlib

base = pathlib.Path(r"d:\sites\danyllo")

files = {
    "src/components/Header/Header.module.css": """\
.wrapper {
  position: fixed;
  top: 20px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 1000;
  width: calc(100% - 48px);
  max-width: var(--max-width);
  transition: all var(--transition-base);
}
.nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 14px 28px;
  border-radius: var(--radius-full);
  transition: all var(--transition-base);
}
.nav.transparent { background: transparent; border: 1px solid rgba(255,255,255,0.15); }
.nav.scrolled {
  background: rgba(255,255,255,0.75);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(45,90,61,0.15);
  box-shadow: var(--shadow-nav);
}
.logo { display: flex; flex-direction: column; line-height: 1.2; }
.logo-name { font-size: 1rem; font-weight: 700; color: var(--color-white); transition: color var(--transition-base); }
.nav.scrolled .logo-name { color: var(--color-green-dark); }
.logo-title { font-size: 0.7rem; font-weight: 400; color: rgba(255,255,255,0.75); letter-spacing: 0.04em; transition: color var(--transition-base); }
.nav.scrolled .logo-title { color: var(--color-text-secondary); }
.links { display: flex; align-items: center; gap: 8px; }
.link { font-size: 0.875rem; font-weight: 500; padding: 8px 16px; border-radius: var(--radius-full); color: rgba(255,255,255,0.85); transition: all var(--transition-base); cursor: pointer; }
.nav.scrolled .link { color: var(--color-text-secondary); }
.link:hover { background: rgba(255,255,255,0.15); color: var(--color-white); }
.nav.scrolled .link:hover { background: var(--color-green-light); color: var(--color-green-dark); }
.cta-btn { font-size: 0.875rem; font-weight: 600; padding: 9px 22px; border-radius: var(--radius-full); background: var(--color-white); color: var(--color-green-dark); border: none; cursor: pointer; transition: all var(--transition-base); white-space: nowrap; }
.nav.scrolled .cta-btn { background: var(--color-green-dark); color: var(--color-white); }
.cta-btn:hover { transform: translateY(-1px); box-shadow: 0 4px 14px rgba(0,0,0,0.2); }
.hamburger { display: none; flex-direction: column; gap: 5px; cursor: pointer; padding: 4px; background: none; border: none; }
.hamburger span { display: block; width: 22px; height: 2px; background: var(--color-white); border-radius: 2px; transition: all var(--transition-base); }
.nav.scrolled .hamburger span { background: var(--color-green-dark); }
@media (max-width: 768px) {
  .wrapper { width: calc(100% - 32px); top: 12px; }
  .links { display: none; position: absolute; top: calc(100% + 10px); left: 0; right: 0; flex-direction: column; background: rgba(255,255,255,0.95); backdrop-filter: blur(16px); border-radius: var(--radius-lg); padding: 16px; gap: 4px; box-shadow: var(--shadow-nav); border: 1px solid var(--color-border); }
  .links.open { display: flex; }
  .link { color: var(--color-text-secondary); width: 100%; text-align: center; }
  .link:hover { background: var(--color-green-light); color: var(--color-green-dark); }
  .cta-btn { width: 100%; background: var(--color-green-dark); color: var(--color-white); }
  .hamburger { display: flex; }
}
""",

    "src/components/Hero/Hero.module.css": """\
.section {
  position: relative;
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  background-color: var(--color-green-deep);
}
.bg-image {
  position: absolute;
  inset: 0;
  background-image: url('/hero-placeholder.jpg');
  background-size: cover;
  background-position: center top;
  opacity: 0.35;
  z-index: 0;
}
.bg-gradient {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(26,61,40,0.92) 0%, rgba(45,90,61,0.75) 50%, rgba(26,61,40,0.88) 100%);
  z-index: 1;
}
.content { position: relative; z-index: 2; text-align: center; max-width: 760px; padding: 0 24px; }
.badge { display: inline-flex; align-items: center; gap: 8px; background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.2); border-radius: var(--radius-full); padding: 6px 18px; font-size: 0.8rem; font-weight: 500; color: rgba(255,255,255,0.85); letter-spacing: 0.06em; text-transform: uppercase; margin-bottom: 28px; }
.badge-dot { width: 7px; height: 7px; background: #6fcf97; border-radius: 50%; flex-shrink: 0; box-shadow: 0 0 8px #6fcf97; }
.name { font-size: clamp(2.4rem, 6vw, 4rem); font-weight: 700; color: var(--color-white); line-height: 1.1; margin-bottom: 16px; letter-spacing: -0.02em; }
.name em { font-style: normal; color: #a8d5b5; }
.subtitle { font-size: clamp(1rem, 2.5vw, 1.25rem); font-weight: 400; color: rgba(255,255,255,0.75); margin-bottom: 12px; }
.crm-tag { display: inline-block; background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.15); border-radius: var(--radius-full); padding: 4px 14px; font-size: 0.78rem; color: rgba(255,255,255,0.6); letter-spacing: 0.04em; margin-bottom: 40px; }
.actions { display: flex; gap: 14px; justify-content: center; flex-wrap: wrap; }
.btn-primary { padding: 14px 32px; border-radius: var(--radius-full); background: var(--color-white); color: var(--color-green-dark); font-size: 0.9rem; font-weight: 600; border: none; cursor: pointer; transition: all var(--transition-base); }
.btn-primary:hover { background: #e8f0e9; transform: translateY(-2px); box-shadow: 0 8px 24px rgba(0,0,0,0.2); }
.btn-outline { padding: 14px 32px; border-radius: var(--radius-full); background: transparent; color: var(--color-white); font-size: 0.9rem; font-weight: 500; border: 1px solid rgba(255,255,255,0.4); cursor: pointer; transition: all var(--transition-base); }
.btn-outline:hover { background: rgba(255,255,255,0.1); border-color: rgba(255,255,255,0.7); transform: translateY(-2px); }
.scroll-hint { position: absolute; bottom: 36px; left: 50%; transform: translateX(-50%); z-index: 2; display: flex; flex-direction: column; align-items: center; gap: 6px; color: rgba(255,255,255,0.4); font-size: 0.72rem; letter-spacing: 0.08em; text-transform: uppercase; }
.scroll-line { width: 1px; height: 40px; background: linear-gradient(to bottom, rgba(255,255,255,0.4), transparent); animation: scrollPulse 2s ease-in-out infinite; }
@keyframes scrollPulse { 0%, 100% { opacity: 0.4; } 50% { opacity: 1; } }
@media (max-width: 600px) {
  .actions { flex-direction: column; align-items: center; }
  .btn-primary, .btn-outline { width: 100%; max-width: 280px; }
}
""",

    "src/components/About/About.module.css": """\
.section { padding: 100px 24px; background: var(--color-white); }
.container { max-width: var(--max-width); margin: 0 auto; display: grid; grid-template-columns: 1fr 1fr; gap: 72px; align-items: center; }
.tag { display: inline-block; font-size: 0.75rem; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: var(--color-green-mid); margin-bottom: 16px; }
.heading { font-size: clamp(1.8rem, 3.5vw, 2.6rem); font-weight: 700; color: var(--color-green-deep); line-height: 1.2; margin-bottom: 24px; letter-spacing: -0.02em; }
.heading strong { color: var(--color-accent-red); }
.text { font-size: 1rem; color: var(--color-text-secondary); line-height: 1.8; margin-bottom: 36px; }
.stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.stat-card { background: var(--color-off-white); border: 1px solid var(--color-border); border-radius: var(--radius-lg); padding: 20px 16px; text-align: center; transition: all var(--transition-base); }
.stat-card:hover { transform: translateY(-3px); box-shadow: var(--shadow-card); }
.stat-number { font-size: 1.6rem; font-weight: 700; color: var(--color-green-dark); line-height: 1; margin-bottom: 4px; }
.stat-label { font-size: 0.75rem; color: var(--color-text-light); line-height: 1.4; }
.image-side { position: relative; display: flex; justify-content: center; }
.image-wrapper { position: relative; width: 100%; max-width: 420px; border-radius: var(--radius-lg); overflow: hidden; box-shadow: 0 20px 60px rgba(26,61,40,0.18); }
.image-placeholder { width: 100%; aspect-ratio: 4/5; background: linear-gradient(135deg, var(--color-green-light), #c8e6c9); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px; color: var(--color-green-mid); }
.image-placeholder svg { width: 56px; height: 56px; opacity: 0.5; }
.image-placeholder p { font-size: 0.8rem; opacity: 0.6; text-align: center; padding: 0 16px; }
.badge-floating { position: absolute; bottom: -16px; right: -16px; background: var(--color-green-dark); color: var(--color-white); border-radius: var(--radius-lg); padding: 16px 20px; box-shadow: 0 8px 24px rgba(26,61,40,0.3); text-align: center; min-width: 110px; }
.badge-floating strong { display: block; font-size: 1.5rem; font-weight: 700; line-height: 1; }
.badge-floating span { font-size: 0.72rem; opacity: 0.8; line-height: 1.4; }
@media (max-width: 900px) {
  .container { grid-template-columns: 1fr; gap: 48px; }
  .image-side { order: -1; }
  .image-wrapper { max-width: 320px; }
}
@media (max-width: 500px) {
  .stats { grid-template-columns: 1fr 1fr; }
  .stats .stat-card:last-child { grid-column: span 2; }
}
""",

    "src/components/Experience/Experience.module.css": """\
.section { padding: 100px 24px; background: var(--color-off-white); }
.container { max-width: var(--max-width); margin: 0 auto; }
.header { text-align: center; margin-bottom: 64px; }
.tag { display: inline-block; font-size: 0.75rem; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: var(--color-green-mid); margin-bottom: 16px; }
.heading { font-size: clamp(1.8rem, 3.5vw, 2.6rem); font-weight: 700; color: var(--color-green-deep); letter-spacing: -0.02em; margin-bottom: 12px; }
.subheading { font-size: 1rem; color: var(--color-text-light); max-width: 520px; margin: 0 auto; }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; }
.card { background: var(--color-white); border: 1px solid var(--color-border); border-radius: var(--radius-lg); padding: 32px; transition: all var(--transition-base); position: relative; overflow: hidden; }
.card::before { content: ''; position: absolute; top: 0; left: 0; width: 4px; height: 100%; background: var(--color-green-mid); border-radius: 4px 0 0 4px; opacity: 0; transition: opacity var(--transition-base); }
.card:hover { transform: translateY(-4px); box-shadow: var(--shadow-card); border-color: rgba(74,124,89,0.3); }
.card:hover::before { opacity: 1; }
.card.featured { grid-column: span 2; background: linear-gradient(135deg, var(--color-green-deep) 0%, var(--color-green-dark) 100%); border-color: transparent; color: var(--color-white); }
.card.featured::before { display: none; }
.card-top { display: flex; align-items: flex-start; justify-content: space-between; gap: 16px; margin-bottom: 16px; }
.card-icon { width: 48px; height: 48px; border-radius: 12px; background: var(--color-green-light); display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.card.featured .card-icon { background: rgba(255,255,255,0.15); }
.card-icon svg { width: 24px; height: 24px; stroke: var(--color-green-dark); }
.card.featured .card-icon svg { stroke: var(--color-white); }
.period { font-size: 0.75rem; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; color: var(--color-green-mid); background: var(--color-green-light); padding: 4px 12px; border-radius: var(--radius-full); white-space: nowrap; }
.card.featured .period { background: rgba(255,255,255,0.15); color: rgba(255,255,255,0.85); }
.role { font-size: 1.1rem; font-weight: 700; color: var(--color-green-deep); margin-bottom: 4px; line-height: 1.3; }
.card.featured .role { color: var(--color-white); font-size: 1.2rem; }
.org { font-size: 0.85rem; font-weight: 500; color: var(--color-green-mid); margin-bottom: 14px; }
.card.featured .org { color: rgba(255,255,255,0.7); }
.description { font-size: 0.9rem; color: var(--color-text-secondary); line-height: 1.7; }
.card.featured .description { color: rgba(255,255,255,0.8); }
.skills { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 18px; }
.skill-tag { font-size: 0.72rem; font-weight: 500; padding: 4px 12px; border-radius: var(--radius-full); background: var(--color-off-white); color: var(--color-text-secondary); border: 1px solid var(--color-border); }
.card.featured .skill-tag { background: rgba(255,255,255,0.12); border-color: rgba(255,255,255,0.2); color: rgba(255,255,255,0.85); }
@media (max-width: 768px) {
  .grid { grid-template-columns: 1fr; }
  .card.featured { grid-column: span 1; }
}
""",

    "src/components/Contact/Contact.module.css": """\
.section { padding: 100px 24px; background: var(--color-white); }
.container { max-width: var(--max-width); margin: 0 auto; display: grid; grid-template-columns: 1fr 1fr; gap: 72px; align-items: start; }
.left .tag { display: inline-block; font-size: 0.75rem; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: var(--color-green-mid); margin-bottom: 16px; }
.heading { font-size: clamp(1.8rem, 3.5vw, 2.6rem); font-weight: 700; color: var(--color-green-deep); letter-spacing: -0.02em; line-height: 1.2; margin-bottom: 16px; }
.subtext { font-size: 1rem; color: var(--color-text-secondary); line-height: 1.7; margin-bottom: 40px; }
.info-list { display: flex; flex-direction: column; gap: 16px; }
.info-item { display: flex; align-items: center; gap: 16px; padding: 16px 20px; background: var(--color-off-white); border: 1px solid var(--color-border); border-radius: var(--radius-lg); transition: all var(--transition-base); }
.info-item:hover { border-color: rgba(74,124,89,0.35); box-shadow: var(--shadow-card); }
.info-icon { width: 40px; height: 40px; background: var(--color-green-light); border-radius: 10px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.info-icon svg { width: 20px; height: 20px; stroke: var(--color-green-dark); }
.info-label { font-size: 0.72rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em; color: var(--color-text-light); }
.info-value { font-size: 0.95rem; font-weight: 500; color: var(--color-text-primary); }
.info-value a { color: var(--color-green-dark); transition: color var(--transition-base); }
.info-value a:hover { color: var(--color-green-mid); }
.form-card { background: var(--color-off-white); border: 1px solid var(--color-border); border-radius: var(--radius-lg); padding: 36px; }
.form-title { font-size: 1.1rem; font-weight: 700; color: var(--color-green-deep); margin-bottom: 24px; }
.form { display: flex; flex-direction: column; gap: 14px; }
.input-group { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.field { display: flex; flex-direction: column; gap: 6px; }
.field label { font-size: 0.78rem; font-weight: 600; color: var(--color-text-secondary); letter-spacing: 0.03em; }
.field input, .field textarea, .field select { padding: 11px 14px; border: 1px solid var(--color-border); border-radius: 10px; background: var(--color-white); font-family: var(--font-base); font-size: 0.9rem; color: var(--color-text-primary); transition: border-color var(--transition-base), box-shadow var(--transition-base); outline: none; resize: none; }
.field input:focus, .field textarea:focus, .field select:focus { border-color: var(--color-green-mid); box-shadow: 0 0 0 3px rgba(74,124,89,0.1); }
.submit-btn { margin-top: 8px; padding: 14px; background: var(--color-green-dark); color: var(--color-white); border: none; border-radius: var(--radius-full); font-family: var(--font-base); font-size: 0.95rem; font-weight: 600; cursor: pointer; transition: all var(--transition-base); }
.submit-btn:hover { background: var(--color-green-deep); transform: translateY(-2px); box-shadow: 0 8px 20px rgba(26,61,40,0.25); }
@media (max-width: 900px) { .container { grid-template-columns: 1fr; gap: 48px; } }
@media (max-width: 500px) { .input-group { grid-template-columns: 1fr; } .form-card { padding: 24px; } }
""",

    "src/components/Footer/Footer.module.css": """\
.footer { background: var(--color-green-deep); padding: 48px 24px 32px; color: rgba(255,255,255,0.7); }
.container { max-width: var(--max-width); margin: 0 auto; }
.top { display: flex; align-items: flex-start; justify-content: space-between; gap: 32px; padding-bottom: 36px; border-bottom: 1px solid rgba(255,255,255,0.1); flex-wrap: wrap; }
.brand-name { font-size: 1.1rem; font-weight: 700; color: var(--color-white); margin-bottom: 4px; }
.brand-sub { font-size: 0.8rem; opacity: 0.6; }
.nav-links { display: flex; gap: 24px; flex-wrap: wrap; }
.nav-link { font-size: 0.875rem; font-weight: 500; color: rgba(255,255,255,0.65); cursor: pointer; transition: color var(--transition-base); }
.nav-link:hover { color: var(--color-white); }
.bottom { display: flex; align-items: center; justify-content: space-between; padding-top: 28px; flex-wrap: wrap; gap: 12px; }
.copy { font-size: 0.8rem; opacity: 0.5; }
.crm { font-size: 0.8rem; background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.12); border-radius: var(--radius-full); padding: 4px 14px; color: rgba(255,255,255,0.6); }
@media (max-width: 600px) { .top { flex-direction: column; gap: 24px; } .bottom { flex-direction: column; text-align: center; } }
""",
}

for path, content in files.items():
    (base / path).parent.mkdir(parents=True, exist_ok=True)
    (base / path).write_text(content, encoding="utf-8")

print("done")
