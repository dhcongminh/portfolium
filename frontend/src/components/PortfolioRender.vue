<template>
  <div class="pf" :class="`theme-${theme}`">
    <!-- Hero -->
    <header class="pf-hero">
      <div class="pf-wrap">
        <div class="pf-avatar">{{ initials }}</div>
        <h1>{{ d.hero.name || 'Your Name' }}</h1>
        <p class="pf-headline">{{ d.hero.headline }}</p>
        <p v-if="d.hero.tagline" class="pf-tagline">{{ d.hero.tagline }}</p>
        <p v-if="d.hero.location" class="pf-loc">📍 {{ d.hero.location }}</p>
        <div class="pf-socials">
          <a v-if="d.socials.github" :href="d.socials.github" target="_blank" rel="noopener">GitHub</a>
          <a v-if="d.socials.linkedin" :href="d.socials.linkedin" target="_blank" rel="noopener">LinkedIn</a>
          <a v-if="d.socials.website" :href="d.socials.website" target="_blank" rel="noopener">Website</a>
          <a v-if="d.socials.email" :href="`mailto:${d.socials.email}`">Email</a>
        </div>
      </div>
    </header>

    <main class="pf-wrap">
      <template v-for="section in sections" :key="section">
        <!-- About -->
        <section v-if="section === 'about' && d.about" class="pf-section">
          <h2>About</h2>
          <p class="pf-about">{{ d.about }}</p>
        </section>

        <!-- Skills -->
        <section v-else-if="section === 'skills' && d.skills.length" class="pf-section">
          <h2>Skills</h2>
          <div class="pf-skills">
            <span v-for="skill in d.skills" :key="skill" class="pf-skill">{{ skill }}</span>
          </div>
        </section>

        <!-- Experience -->
        <section v-else-if="section === 'experience' && d.experience.length" class="pf-section">
          <h2>Experience</h2>
          <div class="pf-timeline">
            <div v-for="(job, i) in d.experience" :key="i" class="pf-titem">
              <div class="pf-tdot"></div>
              <div class="pf-tcontent">
                <div class="pf-trow">
                  <h3>{{ job.role || job.company }}</h3>
                  <span class="pf-dates">{{ job.start }}<template v-if="job.end"> — {{ job.end }}</template></span>
                </div>
                <p v-if="job.role && job.company" class="pf-org">{{ job.company }}</p>
                <p v-if="job.description" class="pf-desc">{{ job.description }}</p>
              </div>
            </div>
          </div>
        </section>

        <!-- Projects -->
        <section v-else-if="section === 'projects' && d.projects.length" class="pf-section">
          <h2>Projects</h2>
          <div class="pf-projects">
            <div v-for="(proj, i) in d.projects" :key="i" class="pf-proj">
              <h3>
                <a v-if="proj.url" :href="proj.url" target="_blank" rel="noopener">{{ proj.name }} ↗</a>
                <template v-else>{{ proj.name }}</template>
              </h3>
              <p class="pf-desc">{{ proj.description }}</p>
              <div v-if="proj.tech && proj.tech.length" class="pf-skills">
                <span v-for="t in proj.tech" :key="t" class="pf-skill pf-skill-sm">{{ t }}</span>
              </div>
            </div>
          </div>
        </section>

        <!-- Education -->
        <section v-else-if="section === 'education' && d.education.length" class="pf-section">
          <h2>Education</h2>
          <div class="pf-timeline">
            <div v-for="(edu, i) in d.education" :key="i" class="pf-titem">
              <div class="pf-tdot"></div>
              <div class="pf-tcontent">
                <div class="pf-trow">
                  <h3>{{ edu.school }}</h3>
                  <span class="pf-dates">{{ edu.start }}<template v-if="edu.end"> — {{ edu.end }}</template></span>
                </div>
                <p v-if="edu.degree" class="pf-org">{{ edu.degree }}</p>
                <p v-if="edu.description" class="pf-desc">{{ edu.description }}</p>
              </div>
            </div>
          </div>
        </section>

        <!-- Contact -->
        <section v-else-if="section === 'contact' && d.contact_enabled && slug" class="pf-section">
          <h2>Get in touch</h2>
          <form class="pf-contact" @submit.prevent="sendMessage">
            <div v-if="contactStatus" class="pf-contact-note" :class="{ err: contactError }">{{ contactStatus }}</div>
            <div class="pf-crow">
              <input v-model="contact.sender_name" required placeholder="Your name" />
              <input v-model="contact.sender_email" required type="email" placeholder="Your email" />
            </div>
            <input v-model="contact.website" class="pf-hp" tabindex="-1" autocomplete="off" placeholder="Website" />
            <textarea v-model="contact.message" required rows="4" placeholder="Your message…"></textarea>
            <button type="submit" :disabled="sending">{{ sending ? 'Sending…' : 'Send message' }}</button>
          </form>
        </section>
      </template>
    </main>

    <footer class="pf-footer">
      <p>Made with <a href="/" target="_blank">Portfolium</a></p>
    </footer>
  </div>
</template>

<script>
import api from '../api'

const EMPTY = {
  hero: { name: '', headline: '', tagline: '', location: '' },
  about: '',
  skills: [],
  experience: [],
  education: [],
  projects: [],
  socials: { github: '', linkedin: '', website: '', email: '', phone: '' },
  contact_enabled: true,
}

export default {
  name: 'PortfolioRender',
  props: {
    data: { type: Object, required: true },
    theme: { type: String, default: 'modern' },
    sectionOrder: { type: Array, default: () => [] },
    slug: { type: String, default: '' },
  },
  data() {
    return {
      contact: { sender_name: '', sender_email: '', message: '', website: '' },
      sending: false,
      contactStatus: '',
      contactError: false,
    }
  },
  computed: {
    d() {
      return {
        ...EMPTY,
        ...this.data,
        hero: { ...EMPTY.hero, ...(this.data.hero || {}) },
        socials: { ...EMPTY.socials, ...(this.data.socials || {}) },
      }
    },
    sections() {
      const order = this.sectionOrder && this.sectionOrder.length
        ? this.sectionOrder
        : ['about', 'skills', 'experience', 'projects', 'education', 'contact']
      return order
    },
    initials() {
      const name = (this.d.hero.name || 'P').trim()
      return name
        .split(/\s+/)
        .map((w) => w[0])
        .slice(0, 2)
        .join('')
        .toUpperCase()
    },
  },
  methods: {
    async sendMessage() {
      this.sending = true
      this.contactStatus = ''
      this.contactError = false
      try {
        await api.post(`/public/${this.slug}/contact`, this.contact)
        this.contactStatus = '✓ Message sent — thank you!'
        this.contact = { sender_name: '', sender_email: '', message: '', website: '' }
      } catch (err) {
        this.contactError = true
        this.contactStatus = 'Could not send your message. Please try again.'
      } finally {
        this.sending = false
      }
    },
  },
}
</script>

<style scoped>
/* ---------- Shared structure ---------- */
.pf { min-height: 100%; font-family: 'Inter', system-ui, sans-serif; }
.pf-wrap { max-width: 760px; margin: 0 auto; padding: 0 24px; }
.pf-hero { padding: 72px 0 48px; text-align: center; }
.pf-avatar {
  width: 88px; height: 88px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  font-size: 30px; font-weight: 800; margin: 0 auto 20px;
}
.pf-hero h1 { font-size: clamp(30px, 5vw, 42px); margin: 0 0 8px; letter-spacing: -0.02em; }
.pf-headline { font-size: 19px; font-weight: 600; margin: 0 0 10px; }
.pf-tagline { max-width: 540px; margin: 0 auto 10px; }
.pf-loc { font-size: 14px; margin: 0 0 18px; }
.pf-socials { display: flex; justify-content: center; gap: 12px; flex-wrap: wrap; }
.pf-socials a {
  padding: 7px 18px; border-radius: 999px; font-size: 14px; font-weight: 600;
  text-decoration: none; transition: all 0.15s ease;
}
.pf-section { padding: 34px 0; }
.pf-section h2 { font-size: 22px; margin: 0 0 20px; letter-spacing: -0.01em; }
.pf-about { font-size: 16.5px; line-height: 1.75; white-space: pre-line; }
.pf-skills { display: flex; flex-wrap: wrap; gap: 9px; }
.pf-skill { padding: 6px 16px; border-radius: 999px; font-size: 13.5px; font-weight: 600; }
.pf-skill-sm { padding: 3px 11px; font-size: 12px; }

.pf-timeline { position: relative; padding-left: 26px; }
.pf-timeline::before { content: ''; position: absolute; left: 6px; top: 6px; bottom: 6px; width: 2px; }
.pf-titem { position: relative; margin-bottom: 26px; }
.pf-tdot { position: absolute; left: -26px; top: 6px; width: 14px; height: 14px; border-radius: 50%; }
.pf-trow { display: flex; align-items: baseline; justify-content: space-between; gap: 14px; flex-wrap: wrap; }
.pf-trow h3 { font-size: 17px; margin: 0; }
.pf-dates { font-size: 13px; white-space: nowrap; }
.pf-org { font-weight: 600; font-size: 14.5px; margin: 3px 0; }
.pf-desc { font-size: 14.5px; line-height: 1.65; margin: 6px 0 0; white-space: pre-line; }

.pf-projects { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 16px; }
.pf-proj { border-radius: 14px; padding: 20px; }
.pf-proj h3 { font-size: 16px; margin: 0 0 8px; }
.pf-proj a { text-decoration: none; }
.pf-proj .pf-skills { margin-top: 12px; }

.pf-contact { display: flex; flex-direction: column; gap: 12px; max-width: 560px; }
.pf-crow { display: flex; gap: 12px; }
.pf-crow input { flex: 1; }
.pf-contact input, .pf-contact textarea {
  padding: 11px 14px; border-radius: 10px; font-family: inherit; font-size: 14.5px;
  border: 1px solid; outline: none; width: 100%;
}
.pf-contact button {
  align-self: flex-start; padding: 11px 26px; border-radius: 10px; border: none;
  font-weight: 700; font-size: 14.5px; cursor: pointer;
}
.pf-hp { position: absolute; left: -9999px; opacity: 0; height: 0; padding: 0 !important; border: none !important; }
.pf-contact-note { font-size: 14px; font-weight: 600; }
.pf-footer { text-align: center; padding: 40px 0 30px; font-size: 13px; }
.pf-footer a { font-weight: 700; }

/* ---------- Theme: modern ---------- */
.theme-modern { background: #fafaff; color: #1c1e2b; }
.theme-modern .pf-hero { background: linear-gradient(160deg, #f1efff 0%, #fafaff 70%); }
.theme-modern .pf-avatar { background: linear-gradient(135deg, #6d5cff, #22d3ee); color: #fff; }
.theme-modern .pf-headline { color: #6d5cff; }
.theme-modern .pf-tagline, .theme-modern .pf-loc, .theme-modern .pf-dates, .theme-modern .pf-footer { color: #6a6f85; }
.theme-modern .pf-socials a { background: #fff; color: #3c3f52; border: 1px solid #e4e4f2; }
.theme-modern .pf-socials a:hover { border-color: #6d5cff; color: #6d5cff; }
.theme-modern .pf-section h2 { color: #14152b; }
.theme-modern .pf-section + .pf-section { border-top: 1px solid #ececf6; }
.theme-modern .pf-skill { background: rgba(109, 92, 255, 0.1); color: #5646e5; }
.theme-modern .pf-timeline::before { background: #e4e2fb; }
.theme-modern .pf-tdot { background: #6d5cff; border: 3px solid #fafaff; }
.theme-modern .pf-org { color: #6d5cff; }
.theme-modern .pf-desc { color: #4c5065; }
.theme-modern .pf-proj { background: #fff; border: 1px solid #e9e9f4; box-shadow: 0 4px 18px rgba(30, 30, 80, 0.05); }
.theme-modern .pf-proj a { color: #5646e5; }
.theme-modern .pf-contact input, .theme-modern .pf-contact textarea { background: #fff; border-color: #e4e4f2; color: #1c1e2b; }
.theme-modern .pf-contact button { background: #6d5cff; color: #fff; }
.theme-modern .pf-contact-note { color: #14a06d; }
.theme-modern .pf-contact-note.err { color: #d94848; }
.theme-modern .pf-footer a { color: #6d5cff; }

/* ---------- Theme: minimal ---------- */
.theme-minimal { background: #ffffff; color: #191919; }
.theme-minimal .pf-hero { text-align: left; padding-top: 84px; }
.theme-minimal .pf-avatar { display: none; }
.theme-minimal .pf-hero h1 { font-family: Georgia, 'Times New Roman', serif; }
.theme-minimal .pf-headline { color: #191919; font-weight: 500; }
.theme-minimal .pf-tagline { margin-left: 0; }
.theme-minimal .pf-tagline, .theme-minimal .pf-loc, .theme-minimal .pf-dates, .theme-minimal .pf-footer { color: #767676; }
.theme-minimal .pf-socials { justify-content: flex-start; }
.theme-minimal .pf-socials a { background: none; color: #191919; border: none; padding: 4px 0; margin-right: 16px; text-decoration: underline; text-underline-offset: 4px; }
.theme-minimal .pf-section { border-top: 1px solid #eaeaea; }
.theme-minimal .pf-section h2 { font-family: Georgia, serif; font-weight: 600; }
.theme-minimal .pf-skill { background: #f4f4f4; color: #333; }
.theme-minimal .pf-timeline { padding-left: 0; }
.theme-minimal .pf-timeline::before, .theme-minimal .pf-tdot { display: none; }
.theme-minimal .pf-org { color: #191919; }
.theme-minimal .pf-desc { color: #555; }
.theme-minimal .pf-proj { border: 1px solid #eaeaea; }
.theme-minimal .pf-proj a { color: #191919; text-decoration: underline; text-underline-offset: 3px; }
.theme-minimal .pf-contact input, .theme-minimal .pf-contact textarea { background: #fff; border-color: #dcdcdc; color: #191919; }
.theme-minimal .pf-contact button { background: #191919; color: #fff; }
.theme-minimal .pf-contact-note { color: #14803d; }
.theme-minimal .pf-contact-note.err { color: #c33; }
.theme-minimal .pf-footer a { color: #191919; }

/* ---------- Theme: dark ---------- */
.theme-dark { background: #0c0f17; color: #e8ebf4; }
.theme-dark .pf-hero { background: radial-gradient(600px 300px at 50% -10%, rgba(34, 211, 238, 0.14), transparent 60%); }
.theme-dark .pf-avatar { background: linear-gradient(135deg, #22d3ee, #6d5cff); color: #05070c; }
.theme-dark .pf-headline { color: #22d3ee; }
.theme-dark .pf-tagline, .theme-dark .pf-loc, .theme-dark .pf-dates, .theme-dark .pf-footer { color: #8d95ab; }
.theme-dark .pf-socials a { background: #141927; color: #e8ebf4; border: 1px solid #232b3f; }
.theme-dark .pf-socials a:hover { border-color: #22d3ee; color: #22d3ee; }
.theme-dark .pf-section + .pf-section { border-top: 1px solid #1a2030; }
.theme-dark .pf-skill { background: rgba(34, 211, 238, 0.1); color: #67e3f4; }
.theme-dark .pf-timeline::before { background: #1e2637; }
.theme-dark .pf-tdot { background: #22d3ee; border: 3px solid #0c0f17; }
.theme-dark .pf-org { color: #22d3ee; }
.theme-dark .pf-desc { color: #aab2c8; }
.theme-dark .pf-proj { background: #121726; border: 1px solid #212940; }
.theme-dark .pf-proj a { color: #67e3f4; }
.theme-dark .pf-contact input, .theme-dark .pf-contact textarea { background: #121726; border-color: #232b3f; color: #e8ebf4; }
.theme-dark .pf-contact button { background: #22d3ee; color: #05070c; }
.theme-dark .pf-contact-note { color: #34d399; }
.theme-dark .pf-contact-note.err { color: #f87171; }
.theme-dark .pf-footer a { color: #22d3ee; }

@media (max-width: 600px) {
  .pf-crow { flex-direction: column; }
}
</style>
