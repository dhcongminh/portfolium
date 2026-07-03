<template>
  <div class="landing">
    <AppNav />

    <!-- Hero -->
    <section class="hero">
      <div class="container hero-inner">
        <div class="hero-copy">
          <div class="pill">✨ AI-powered portfolio builder</div>
          <h1>
            Create your professional portfolio
            <span class="grad">in minutes</span>.
          </h1>
          <p class="lede">
            Upload your CV and let AI write your content, design your site and get you
            online — SEO-ready, blazing fast, no code and no design skills needed.
          </p>
          <div class="hero-cta">
            <router-link class="btn btn-primary btn-lg" to="/register">Build my portfolio</router-link>
            <a class="btn btn-ghost btn-lg" href="#how">See how it works</a>
          </div>
          <div class="hero-meta">
            <span>⚡ Under 5 minutes</span>
            <span>🎨 6 themes</span>
            <span>🔍 SEO built-in</span>
          </div>
        </div>
        <div class="hero-visual" aria-hidden="true">
          <div class="mock">
            <div class="mock-bar"><i></i><i></i><i></i><em>portfolium.io.vn/u/john</em></div>
            <div class="mock-body">
              <div class="mock-avatar">JD</div>
              <div class="mock-name"></div>
              <div class="mock-sub"></div>
              <div class="mock-chips"><i></i><i></i><i></i><i></i></div>
              <div class="mock-lines"><i></i><i></i><i style="width: 60%"></i></div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- How it works -->
    <section id="how" class="section">
      <div class="container">
        <h2 class="section-title">From CV to website in 3 steps</h2>
        <div class="grid-3">
          <div class="card step">
            <div class="step-num">1</div>
            <h3>Upload your CV</h3>
            <p class="muted">Drop in a PDF or DOCX. Our AI extracts your experience, skills, education and projects automatically.</p>
          </div>
          <div class="card step">
            <div class="step-num">2</div>
            <h3>AI builds your site</h3>
            <p class="muted">Content is written for you — bio, career timeline, project highlights — then laid out in a beautiful theme.</p>
          </div>
          <div class="card step">
            <div class="step-num">3</div>
            <h3>Publish &amp; share</h3>
            <p class="muted">Get a public URL instantly, with SEO, analytics and a contact form. Share it anywhere.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Features -->
    <section class="section section-alt">
      <div class="container">
        <h2 class="section-title">Everything a great portfolio needs</h2>
        <div class="grid-3">
          <div class="card feat"><span class="feat-icon">🤖</span><h3>AI CV Import</h3><p class="muted">PDF and DOCX parsing that understands your career, not just your keywords.</p></div>
          <div class="card feat"><span class="feat-icon">✍️</span><h3>AI Bio Generator</h3><p class="muted">Professional, startup, creative or minimal — your story, written in your style.</p></div>
          <div class="card feat"><span class="feat-icon">🧱</span><h3>Section Builder</h3><p class="muted">Hero, about, skills, experience, projects, education, contact — reorder freely.</p></div>
          <div class="card feat"><span class="feat-icon">🎨</span><h3>Themes</h3><p class="muted">Modern, minimal and dark themes designed to make your work shine.</p></div>
          <div class="card feat"><span class="feat-icon">📈</span><h3>Analytics</h3><p class="muted">Visitors, referrers and trends — know who's looking at your portfolio.</p></div>
          <div class="card feat"><span class="feat-icon">✉️</span><h3>Contact Form</h3><p class="muted">Spam-protected messages from visitors, straight to your dashboard.</p></div>
        </div>
      </div>
    </section>

    <!-- Audience -->
    <section class="section">
      <div class="container">
        <h2 class="section-title">Built for people who build things</h2>
        <div class="aud-row">
          <span class="chip-lg">👩‍💻 Developers</span>
          <span class="chip-lg">🎨 Designers</span>
          <span class="chip-lg">📸 Freelancers</span>
          <span class="chip-lg">🎓 Students</span>
          <span class="chip-lg">🏢 Agencies</span>
        </div>
      </div>
    </section>

    <!-- Pricing -->
    <section class="section section-alt">
      <div class="container">
        <h2 class="section-title">Simple pricing</h2>
        <div class="grid-3 pricing">
          <div class="card price">
            <h3>Free</h3>
            <div class="price-num">$0</div>
            <ul>
              <li>1 portfolio</li>
              <li>Public URL</li>
              <li>Basic themes</li>
              <li>AI CV import</li>
            </ul>
            <router-link class="btn btn-ghost" to="/register">Start free</router-link>
          </div>
          <div class="card price price-hot">
            <div class="hot-badge">Most popular</div>
            <h3>Pro</h3>
            <div class="price-num">$5<span>/mo</span></div>
            <ul>
              <li>Unlimited portfolios</li>
              <li>Custom domain</li>
              <li>Unlimited AI</li>
              <li>Analytics &amp; advanced SEO</li>
            </ul>
            <router-link class="btn btn-primary" to="/register">Go Pro</router-link>
          </div>
          <div class="card price">
            <h3>Team</h3>
            <div class="price-num">$19<span>/mo</span></div>
            <ul>
              <li>Team workspace</li>
              <li>Shared editing</li>
              <li>Member management</li>
              <li>Priority support</li>
            </ul>
            <router-link class="btn btn-ghost" to="/register">Contact us</router-link>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA -->
    <section class="section cta">
      <div class="container" style="text-align: center">
        <h2>Your work deserves a great portfolio.</h2>
        <p class="lede" style="margin: 0 auto 28px; max-width: 520px">
          Join Portfolium and get your professional site online before your coffee gets cold.
        </p>
        <router-link class="btn btn-primary btn-lg" to="/register">Create my portfolio — free</router-link>
      </div>
    </section>

    <footer class="footer">
      <div class="container footer-inner">
        <div class="logo"><span class="logo-mark">P</span> Portfolium</div>
        <p class="muted">© {{ new Date().getFullYear() }} Portfolium. Create your professional portfolio in minutes.</p>
      </div>
    </footer>
  </div>
</template>

<script>
import AppNav from '../components/AppNav.vue'

export default {
  name: 'LandingView',
  components: { AppNav },
}
</script>

<style scoped>
.hero {
  padding: 90px 0 70px;
  background:
    radial-gradient(900px 500px at 15% -10%, rgba(109, 92, 255, 0.22), transparent 60%),
    radial-gradient(700px 500px at 95% 10%, rgba(34, 211, 238, 0.12), transparent 55%);
}
.hero-inner { display: grid; grid-template-columns: 1.15fr 1fr; gap: 56px; align-items: center; }
.pill {
  display: inline-block;
  padding: 6px 14px;
  border-radius: 999px;
  background: var(--primary-soft);
  border: 1px solid rgba(109, 92, 255, 0.35);
  color: #cfc8ff;
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 20px;
}
.hero h1 { font-size: clamp(34px, 4.6vw, 54px); letter-spacing: -0.03em; }
.grad {
  background: linear-gradient(90deg, #8b7bff, #22d3ee);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}
.lede { font-size: 17.5px; color: var(--text-muted); max-width: 520px; }
.hero-cta { display: flex; gap: 14px; margin: 28px 0 22px; flex-wrap: wrap; }
.hero-meta { display: flex; gap: 22px; color: var(--text-muted); font-size: 14px; flex-wrap: wrap; }

/* Browser mock */
.mock {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 16px;
  overflow: hidden;
  box-shadow: var(--shadow);
  transform: rotate(1.5deg);
}
.mock-bar { display: flex; align-items: center; gap: 6px; padding: 12px 14px; border-bottom: 1px solid var(--border); }
.mock-bar i { width: 10px; height: 10px; border-radius: 50%; background: #2e3448; }
.mock-bar em {
  font-style: normal;
  margin-left: 10px;
  font-size: 12px;
  color: var(--text-muted);
  background: var(--bg-soft);
  border-radius: 6px;
  padding: 3px 10px;
}
.mock-body { padding: 30px; }
.mock-avatar {
  width: 64px; height: 64px; border-radius: 50%;
  background: linear-gradient(135deg, #7c6bff, #22d3ee);
  display: flex; align-items: center; justify-content: center;
  font-weight: 800; font-size: 20px; margin-bottom: 18px;
}
.mock-name { height: 16px; width: 45%; border-radius: 6px; background: #2e3448; margin-bottom: 10px; }
.mock-sub { height: 11px; width: 65%; border-radius: 6px; background: #222738; margin-bottom: 20px; }
.mock-chips { display: flex; gap: 8px; margin-bottom: 22px; }
.mock-chips i { height: 22px; width: 64px; border-radius: 999px; background: var(--primary-soft); }
.mock-lines i { display: block; height: 10px; border-radius: 5px; background: #222738; margin-bottom: 9px; width: 100%; }

.section { padding: 80px 0; }
.section-alt { background: var(--bg-soft); }
.section-title { text-align: center; font-size: clamp(26px, 3vw, 34px); margin-bottom: 44px; letter-spacing: -0.02em; }
.grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }

.step { text-align: left; }
.step-num {
  width: 34px; height: 34px; border-radius: 10px;
  background: linear-gradient(135deg, #7c6bff, #5a45f5);
  display: flex; align-items: center; justify-content: center;
  font-weight: 800; margin-bottom: 14px;
}
.feat-icon { font-size: 26px; display: block; margin-bottom: 12px; }
.feat h3, .step h3 { font-size: 17px; }

.aud-row { display: flex; justify-content: center; gap: 14px; flex-wrap: wrap; }
.chip-lg {
  padding: 10px 22px;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: var(--bg-card);
  font-weight: 600;
  font-size: 15px;
}

.pricing .price { display: flex; flex-direction: column; }
.price h3 { font-size: 18px; }
.price-num { font-family: var(--font-display); font-size: 38px; font-weight: 800; margin-bottom: 14px; }
.price-num span { font-size: 15px; color: var(--text-muted); font-weight: 500; }
.price ul { list-style: none; padding: 0; margin: 0 0 22px; flex: 1; }
.price li { padding: 7px 0; color: var(--text-muted); border-bottom: 1px dashed var(--border); font-size: 14.5px; }
.price li::before { content: '✓  '; color: var(--success); }
.price-hot { border-color: var(--primary); position: relative; box-shadow: 0 0 0 1px var(--primary), 0 18px 50px rgba(109, 92, 255, 0.25); }
.hot-badge {
  position: absolute; top: -12px; left: 50%; transform: translateX(-50%);
  background: linear-gradient(135deg, #7c6bff, #5a45f5);
  font-size: 12px; font-weight: 700; padding: 4px 14px; border-radius: 999px;
}

.cta h2 { font-size: clamp(26px, 3vw, 36px); }
.footer { border-top: 1px solid var(--border); padding: 34px 0; }
.footer-inner { display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; }
.footer-inner p { margin: 0; font-size: 14px; }

@media (max-width: 900px) {
  .hero-inner { grid-template-columns: 1fr; }
  .hero-visual { display: none; }
  .grid-3 { grid-template-columns: 1fr; }
}
</style>
