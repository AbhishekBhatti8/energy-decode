import './App.css'

const expertise = [
  { number: '01', title: 'Tarot Reading', text: 'Thoughtful card readings to explore the questions, patterns and possibilities shaping your path.' },
  { number: '02', title: 'Pendulum Dowsing', text: 'A focused intuitive practice designed to support reflection, clarity and personal insight.' },
  { number: '03', title: 'Energy Healing', text: 'Chakra-focused practices that encourage balance, awareness and a sense of inner alignment.' },
  { number: '04', title: 'Vastu Consultation', text: 'Explore how the layout and energy of your spaces can better support everyday living.' },
  { number: '05', title: 'Numerology', text: 'Discover the symbolic patterns within numbers, names and dates through numerology.' },
]

const areas = ['Love & relationships', 'Career & purpose', 'Money & abundance', 'Personal growth', 'Life transitions', 'Inner clarity']

function ArrowUpRight() {
  return <span aria-hidden="true" className="arrow-up-right">↗</span>
}

function App() {
  return (
    <div className="site-shell">
      <header className="site-header">
        <a className="wordmark" href="#home" aria-label="Energyy Decode home">
          <span className="wordmark-mark">E</span>
          <span>energyy<span className="wordmark-light">decode</span></span>
        </a>
        <nav className="desktop-nav" aria-label="Main navigation">
          <a href="#expertise">Expertise</a>
          <a href="#about">About</a>
          <a href="#approach">My approach</a>
          <a href="#insights">Insights</a>
        </nav>
        <a className="header-cta" href="#contact">Let's connect <ArrowUpRight /></a>
      </header>

      <main>
        <section className="hero-section" id="home">
          <div className="hero-copy">
            <div className="eyebrow"><span className="eyebrow-dot" /> A space for clarity & connection</div>
            <h1>Find your <span className="serif-accent">way</span><br />to what matters.</h1>
            <p className="hero-description">A thoughtful approach to tarot, energy and spiritual guidance — helping you pause, reflect and see your next steps with greater clarity.</p>
            <div className="hero-actions">
              <a className="button button-dark" href="#contact">Explore a reading <ArrowUpRight /></a>
              <a className="text-link" href="#about">Get to know me <span>↓</span></a>
            </div>
            <div className="hero-note"><span className="note-line" /> Intuitive guidance. A grounded perspective.</div>
          </div>
          <div className="hero-art" aria-label="Original abstract illustration inspired by tarot symbolism" role="img">
            <div className="art-glow" />
            <div className="art-orbit orbit-one" />
            <div className="art-orbit orbit-two" />
            <div className="tarot-card card-back"><span className="card-corner">✳</span><span className="card-back-symbol">✧</span><span className="card-label">THE JOURNEY</span></div>
            <div className="tarot-card card-front"><span className="card-number">XVII</span><div className="sun-symbol"><span /><i /><b /></div><div className="card-landscape"><span className="hill hill-a" /><span className="hill hill-b" /><span className="water-line" /></div><span className="card-front-label">THE STAR</span></div>
            <div className="art-caption"><span className="caption-star">✳</span><span>Make space for<br />a new perspective.</span></div>
          </div>
          <div className="hero-bottom"><span>01 / A LITTLE MORE CLARITY</span><span>SCROLL TO EXPLORE ↓</span></div>
        </section>

        <section className="intro-strip">
          <p>Ancient wisdom, considered for <em>modern life.</em></p>
          <span>ENERGY · INTUITION · PERSPECTIVE</span>
        </section>

        <section className="expertise-section section-wrap" id="expertise">
          <div className="section-heading">
            <div><span className="section-kicker">WHAT I DO</span><h2>Guidance for the<br /><em>whole picture.</em></h2></div>
            <p>Every question is personal. The practices I work with offer different ways to explore what is happening beneath the surface.</p>
          </div>
          <div className="expertise-grid">
            {expertise.map((item) => (
              <article className="expertise-card" key={item.number}>
                <span className="card-number-small">{item.number}</span>
                <div className="expertise-icon" aria-hidden="true">{['✧', '◉', '⌁', '⌂', '∞'][Number(item.number) - 1]}</div>
                <h3>{item.title}</h3>
                <p>{item.text}</p>
                <a href="#contact" aria-label={`Ask about ${item.title}`}><ArrowUpRight /></a>
              </article>
            ))}
          </div>
        </section>

        <section className="about-section" id="about">
          <div className="about-visual">
            <div className="about-image-frame">
              <div className="portrait-placeholder"><span className="portrait-sun">✳</span><span className="portrait-script">A moment<br />to reconnect.</span><span className="portrait-caption">ENERGYY DECODE · EST. WITH INTENTION</span></div>
            </div>
            <span className="about-side-note">A PERSONAL, HUMAN APPROACH</span>
          </div>
          <div className="about-copy">
            <span className="section-kicker">A LITTLE ABOUT ME</span>
            <h2>Meet <em>Tarot Abhishek.</em></h2>
            <p className="about-lead">Your guide to tarot, energy and spiritual guidance.</p>
            <p>I'm Abhishek, a tarot reader and spiritual consultant drawn to the ways ancient practices can offer a fresh perspective on modern life.</p>
            <p>Through tarot, numerology, Vastu and energy-focused practices, I aim to create a thoughtful space for reflection — one where you can explore your questions without fear or judgement.</p>
            <a className="text-link dark-link" href="#contact">A little more about my approach <ArrowUpRight /></a>
          </div>
        </section>

        <section className="areas-section section-wrap" id="approach">
          <div className="areas-heading"><span className="section-kicker">QUESTIONS THAT MATTER</span><h2>Where would you<br /><em>like more clarity?</em></h2><p>Bring the question that is on your mind. We can begin there.</p></div>
          <div className="areas-list">{areas.map((area, index) => <div className="area-row" key={area}><span>0{index + 1}</span><strong>{area}</strong><ArrowUpRight /></div>)}</div>
        </section>

        <section className="quote-section">
          <span className="quote-mark">“</span>
          <blockquote>Clarity doesn't always arrive as an answer. Sometimes, it begins with asking a better question.</blockquote>
          <span className="quote-credit">A THOUGHT AT ENERGYY DECODE</span>
        </section>

        <section className="insights-section section-wrap" id="insights">
          <div className="insights-heading"><div><span className="section-kicker">THE JOURNAL</span><h2>Ideas to sit <em>with.</em></h2></div><p>Notes and perspectives on tarot, numbers, energy and creating a little more room for reflection.</p></div>
          <div className="journal-placeholder"><span className="journal-symbol">✧</span><div><strong>Thoughtful reads are on their way.</strong><p>A growing collection of insights, practices and perspectives.</p></div><span className="journal-count">COMING SOON</span></div>
        </section>

        <section className="contact-section" id="contact">
          <span className="section-kicker">BEGIN WITH A CONVERSATION</span>
          <h2>Curiosity is a<br /><em>beautiful place to start.</em></h2>
          <p>When you're ready, let's make space for the questions that matter to you.</p>
          <a className="button button-light" href="https://wa.me/" target="_blank" rel="noreferrer">Connect with Abhishek <ArrowUpRight /></a>
          <span className="contact-footnote">PERSONAL GUIDANCE · THOUGHTFUL CONVERSATIONS</span>
        </section>
      </main>

      <footer className="site-footer">
        <a className="wordmark footer-wordmark" href="#home"><span className="wordmark-mark">E</span><span>energyy<span className="wordmark-light">decode</span></span></a>
        <span className="footer-note">A little more clarity. A little more connection.</span>
        <div className="footer-links"><a href="#expertise">Expertise</a><a href="#about">About</a><a href="#contact">Contact</a></div>
        <span className="copyright">© {new Date().getFullYear()} Energyy Decode</span>
      </footer>
    </div>
  )
}

export default App
