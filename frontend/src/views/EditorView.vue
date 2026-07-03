<template>
  <div>
    <AppNav />
    <div v-if="loading" style="text-align: center; padding: 80px"><span class="spinner"></span></div>

    <div v-else class="editor-grid">
      <!-- ===== Left: editing pane ===== -->
      <div class="editor-pane">
        <div class="ed-toolbar">
          <router-link class="btn btn-ghost btn-sm" to="/dashboard">← Back</router-link>
          <div style="flex: 1"></div>
          <span v-if="saveState" class="muted" style="font-size: 13px">{{ saveState }}</span>
          <button class="btn btn-primary btn-sm" :disabled="saving" @click="save">Save</button>
        </div>

        <div v-if="error" class="alert alert-error">{{ error }}</div>
        <div v-if="notice" class="alert alert-success">{{ notice }}</div>

        <!-- Publish bar -->
        <div class="card section-card publish-bar">
          <div>
            <b>{{ p.is_published ? 'Published' : 'Draft' }}</b>
            <div class="muted" style="font-size: 13px">
              <a v-if="p.is_published" :href="`/u/${p.slug}`" target="_blank" style="color: #8de3f2">
                {{ host }}/u/{{ p.slug }} ↗
              </a>
              <template v-else>Publish to get your public URL</template>
            </div>
          </div>
          <button class="btn btn-sm" :class="p.is_published ? 'btn-ghost' : 'btn-primary'" @click="togglePublish">
            {{ p.is_published ? 'Unpublish' : 'Publish' }}
          </button>
        </div>

        <!-- Tabs -->
        <div class="tabs">
          <button v-for="t in ['content', 'analytics', 'messages']" :key="t"
                  class="tab" :class="{ active: tab === t }" @click="switchTab(t)">
            {{ { content: 'Content', analytics: 'Analytics', messages: 'Messages' }[t] }}
          </button>
        </div>

        <!-- ===== Content tab ===== -->
        <template v-if="tab === 'content'">
          <!-- AI import -->
          <div class="card section-card ai-import">
            <h3>🤖 AI Import from CV</h3>
            <p class="muted" style="font-size: 13.5px">
              Upload a PDF or DOCX résumé — AI fills in your portfolio automatically.
            </p>
            <input ref="cvInput" type="file" accept=".pdf,.docx" style="display: none" @change="importCv" />
            <button class="btn btn-primary btn-sm" :disabled="importing" @click="$refs.cvInput.click()">
              <span v-if="importing" class="spinner"></span>
              <span v-else>Upload CV</span>
            </button>
          </div>

          <!-- Settings -->
          <div class="card section-card">
            <h3>Settings</h3>
            <div class="row">
              <div class="field">
                <label>Title</label>
                <input v-model="p.title" class="input" />
              </div>
              <div class="field">
                <label>URL slug</label>
                <input v-model="p.slug" class="input" />
              </div>
            </div>
            <div class="field">
              <label>Theme</label>
              <div class="theme-picker">
                <button v-for="t in themes" :key="t.id" class="theme-opt"
                        :class="{ active: p.theme === t.id }" @click="p.theme = t.id">
                  <span class="theme-dot" :style="{ background: t.swatch }"></span>{{ t.label }}
                </button>
              </div>
            </div>
          </div>

          <!-- Hero -->
          <div class="card section-card">
            <h3>Hero</h3>
            <div class="row">
              <div class="field"><label>Name</label><input v-model="d.hero.name" class="input" /></div>
              <div class="field"><label>Headline</label><input v-model="d.hero.headline" class="input" placeholder="Fullstack Developer" /></div>
            </div>
            <div class="field"><label>Tagline</label><input v-model="d.hero.tagline" class="input" placeholder="I build delightful web products." /></div>
            <div class="field"><label>Location</label><input v-model="d.hero.location" class="input" placeholder="Ho Chi Minh City, VN" /></div>
          </div>

          <!-- About -->
          <div class="card section-card">
            <h3>
              About
              <button class="btn btn-ghost btn-sm" :disabled="generatingBio" @click="generateBio">
                <span v-if="generatingBio" class="spinner"></span>
                <span v-else>✨ AI write</span>
              </button>
            </h3>
            <div class="field" style="margin-top: 10px">
              <textarea v-model="d.about" class="input" rows="5" placeholder="A short professional summary…"></textarea>
            </div>
          </div>

          <!-- Skills -->
          <div class="card section-card">
            <h3>Skills</h3>
            <div style="margin: 10px 0 12px">
              <span v-for="(s, i) in d.skills" :key="i" class="chip">
                {{ s }} <button @click="d.skills.splice(i, 1)">✕</button>
              </span>
            </div>
            <div class="row">
              <input v-model="newSkill" class="input" placeholder="Add a skill and press Enter" @keydown.enter.prevent="addSkill" />
              <button class="btn btn-ghost btn-sm" style="flex: 0" @click="addSkill">Add</button>
            </div>
          </div>

          <!-- Experience -->
          <div class="card section-card">
            <h3>Experience</h3>
            <div v-for="(job, i) in d.experience" :key="i" class="item-box">
              <div class="row">
                <div class="field"><label>Role</label><input v-model="job.role" class="input" /></div>
                <div class="field"><label>Company</label><input v-model="job.company" class="input" /></div>
              </div>
              <div class="row">
                <div class="field"><label>Start</label><input v-model="job.start" class="input" placeholder="2022" /></div>
                <div class="field"><label>End</label><input v-model="job.end" class="input" placeholder="Present" /></div>
              </div>
              <div class="field"><label>Description</label><textarea v-model="job.description" class="input" rows="3"></textarea></div>
              <button class="btn btn-danger btn-sm" @click="d.experience.splice(i, 1)">Remove</button>
            </div>
            <button class="btn btn-ghost btn-sm" @click="d.experience.push({ company: '', role: '', start: '', end: '', description: '' })">+ Add experience</button>
          </div>

          <!-- Projects -->
          <div class="card section-card">
            <h3>Projects</h3>
            <div v-for="(proj, i) in d.projects" :key="i" class="item-box">
              <div class="row">
                <div class="field"><label>Name</label><input v-model="proj.name" class="input" /></div>
                <div class="field"><label>URL</label><input v-model="proj.url" class="input" placeholder="https://…" /></div>
              </div>
              <div class="field"><label>Description</label><textarea v-model="proj.description" class="input" rows="2"></textarea></div>
              <div class="field">
                <label>Tech (comma separated)</label>
                <input :value="(proj.tech || []).join(', ')" class="input" placeholder="Vue, FastAPI, Docker"
                       @change="proj.tech = $event.target.value.split(',').map((x) => x.trim()).filter(Boolean)" />
              </div>
              <button class="btn btn-danger btn-sm" @click="d.projects.splice(i, 1)">Remove</button>
            </div>
            <button class="btn btn-ghost btn-sm" @click="d.projects.push({ name: '', description: '', url: '', tech: [] })">+ Add project</button>
          </div>

          <!-- Education -->
          <div class="card section-card">
            <h3>Education</h3>
            <div v-for="(edu, i) in d.education" :key="i" class="item-box">
              <div class="row">
                <div class="field"><label>School</label><input v-model="edu.school" class="input" /></div>
                <div class="field"><label>Degree</label><input v-model="edu.degree" class="input" /></div>
              </div>
              <div class="row">
                <div class="field"><label>Start</label><input v-model="edu.start" class="input" /></div>
                <div class="field"><label>End</label><input v-model="edu.end" class="input" /></div>
              </div>
              <button class="btn btn-danger btn-sm" @click="d.education.splice(i, 1)">Remove</button>
            </div>
            <button class="btn btn-ghost btn-sm" @click="d.education.push({ school: '', degree: '', start: '', end: '', description: '' })">+ Add education</button>
          </div>

          <!-- Socials -->
          <div class="card section-card">
            <h3>Links &amp; contact</h3>
            <div class="row">
              <div class="field"><label>GitHub</label><input v-model="d.socials.github" class="input" placeholder="https://github.com/…" /></div>
              <div class="field"><label>LinkedIn</label><input v-model="d.socials.linkedin" class="input" placeholder="https://linkedin.com/in/…" /></div>
            </div>
            <div class="row">
              <div class="field"><label>Website</label><input v-model="d.socials.website" class="input" /></div>
              <div class="field"><label>Public email</label><input v-model="d.socials.email" class="input" /></div>
            </div>
            <label style="display: flex; align-items: center; gap: 8px; font-size: 14px; cursor: pointer">
              <input v-model="d.contact_enabled" type="checkbox" /> Enable contact form on my portfolio
            </label>
          </div>

          <!-- Section order -->
          <div class="card section-card">
            <h3>Section order</h3>
            <div v-for="(s, i) in p.section_order" :key="s" class="order-row">
              <span style="text-transform: capitalize">{{ s }}</span>
              <span>
                <button class="btn btn-ghost btn-sm" :disabled="i === 0" @click="move(i, -1)">↑</button>
                <button class="btn btn-ghost btn-sm" :disabled="i === p.section_order.length - 1" @click="move(i, 1)">↓</button>
              </span>
            </div>
          </div>
        </template>

        <!-- ===== Analytics tab ===== -->
        <template v-else-if="tab === 'analytics'">
          <div v-if="!analytics" style="text-align: center; padding: 40px"><span class="spinner"></span></div>
          <template v-else>
            <div class="card section-card" style="display: flex; gap: 40px">
              <div>
                <div class="muted" style="font-size: 13px">Total views</div>
                <div style="font-size: 34px; font-weight: 800; font-family: var(--font-display)">{{ analytics.total_views }}</div>
              </div>
              <div>
                <div class="muted" style="font-size: 13px">Last 30 days</div>
                <div style="font-size: 34px; font-weight: 800; font-family: var(--font-display)">{{ views30 }}</div>
              </div>
            </div>
            <div class="card section-card">
              <h3>Views per day (30d)</h3>
              <div class="bars">
                <div v-for="dpt in analytics.views_by_day" :key="dpt.day" class="bar-wrap" :title="`${dpt.day}: ${dpt.count}`">
                  <div class="bar" :style="{ height: barHeight(dpt.count) }"></div>
                </div>
                <p v-if="!analytics.views_by_day.length" class="muted" style="font-size: 14px">No visits yet — share your portfolio URL!</p>
              </div>
            </div>
            <div class="card section-card">
              <h3>Top referrers</h3>
              <table v-if="analytics.top_referrers.length" class="ref-table">
                <tr v-for="r in analytics.top_referrers" :key="r.referrer">
                  <td style="word-break: break-all">{{ r.referrer }}</td>
                  <td style="text-align: right; font-weight: 700">{{ r.count }}</td>
                </tr>
              </table>
              <p v-else class="muted" style="font-size: 14px">No referrer data yet.</p>
            </div>
          </template>
        </template>

        <!-- ===== Messages tab ===== -->
        <template v-else>
          <div v-if="messages === null" style="text-align: center; padding: 40px"><span class="spinner"></span></div>
          <template v-else>
            <div v-if="!messages.length" class="card section-card" style="text-align: center">
              <p class="muted" style="margin: 0">No messages yet. When visitors use your contact form, messages appear here.</p>
            </div>
            <div v-for="m in messages" :key="m.id" class="card section-card">
              <div style="display: flex; justify-content: space-between; gap: 10px; flex-wrap: wrap">
                <b>{{ m.sender_name }}</b>
                <span class="muted" style="font-size: 13px">{{ new Date(m.created_at).toLocaleString() }}</span>
              </div>
              <a :href="`mailto:${m.sender_email}`" class="muted" style="font-size: 13.5px">{{ m.sender_email }}</a>
              <p style="margin: 10px 0 0; white-space: pre-line">{{ m.message }}</p>
            </div>
          </template>
        </template>
      </div>

      <!-- ===== Right: live preview ===== -->
      <div class="preview-pane">
        <PortfolioRender :data="d" :theme="p.theme" :section-order="p.section_order" />
      </div>
    </div>
  </div>
</template>

<script>
import api, { apiError } from '../api'
import AppNav from '../components/AppNav.vue'
import PortfolioRender from '../components/PortfolioRender.vue'

export default {
  name: 'EditorView',
  components: { AppNav, PortfolioRender },
  data() {
    return {
      p: null,
      loading: true,
      saving: false,
      importing: false,
      generatingBio: false,
      error: '',
      notice: '',
      saveState: '',
      newSkill: '',
      tab: 'content',
      analytics: null,
      messages: null,
      themes: [
        { id: 'modern', label: 'Modern', swatch: 'linear-gradient(135deg,#6d5cff,#22d3ee)' },
        { id: 'minimal', label: 'Minimal', swatch: '#ffffff' },
        { id: 'dark', label: 'Dark', swatch: '#0c0f17' },
      ],
    }
  },
  computed: {
    d() {
      return this.p.data
    },
    host() {
      return location.host
    },
    views30() {
      return (this.analytics?.views_by_day || []).reduce((sum, x) => sum + x.count, 0)
    },
  },
  async created() {
    try {
      const { data } = await api.get(`/portfolios/${this.$route.params.id}`)
      this.normalize(data)
      this.p = data
    } catch (err) {
      this.error = apiError(err, 'Could not load portfolio')
    } finally {
      this.loading = false
    }
  },
  methods: {
    normalize(p) {
      const d = p.data || {}
      d.hero = { name: '', headline: '', tagline: '', location: '', ...(d.hero || {}) }
      d.socials = { github: '', linkedin: '', website: '', email: '', phone: '', ...(d.socials || {}) }
      d.about = d.about || ''
      d.skills = d.skills || []
      d.experience = d.experience || []
      d.education = d.education || []
      d.projects = d.projects || []
      if (d.contact_enabled === undefined) d.contact_enabled = true
      p.data = d
      if (!p.section_order || !p.section_order.length) {
        p.section_order = ['about', 'skills', 'experience', 'projects', 'education', 'contact']
      }
    },
    flash(msg, isError = false) {
      if (isError) { this.error = msg; this.notice = '' } else { this.notice = msg; this.error = '' }
      setTimeout(() => { this.error = ''; this.notice = '' }, 4000)
    },
    async save(silent = false) {
      this.saving = true
      try {
        const { data } = await api.patch(`/portfolios/${this.p.id}`, {
          title: this.p.title,
          slug: this.p.slug,
          theme: this.p.theme,
          data: this.p.data,
          section_order: this.p.section_order,
        })
        this.normalize(data)
        this.p = data
        this.saveState = 'Saved ✓'
        setTimeout(() => (this.saveState = ''), 2500)
        if (!silent) this.flash('Portfolio saved')
      } catch (err) {
        this.flash(apiError(err, 'Save failed'), true)
      } finally {
        this.saving = false
      }
    },
    async togglePublish() {
      try {
        const { data } = await api.patch(`/portfolios/${this.p.id}`, {
          is_published: !this.p.is_published,
        })
        this.p.is_published = data.is_published
        this.flash(data.is_published ? 'Your portfolio is live! 🎉' : 'Portfolio unpublished')
      } catch (err) {
        this.flash(apiError(err, 'Could not update'), true)
      }
    },
    addSkill() {
      const s = this.newSkill.trim()
      if (s && !this.d.skills.includes(s)) this.d.skills.push(s)
      this.newSkill = ''
    },
    move(i, delta) {
      const order = this.p.section_order
      const [item] = order.splice(i, 1)
      order.splice(i + delta, 0, item)
    },
    async importCv(event) {
      const file = event.target.files[0]
      if (!file) return
      this.importing = true
      try {
        const form = new FormData()
        form.append('file', file)
        const { data } = await api.post(`/portfolios/${this.p.id}/import-cv`, form)
        this.normalize(data)
        this.p = data
        this.flash('CV imported — review the sections below ✨')
      } catch (err) {
        this.flash(apiError(err, 'CV import failed'), true)
      } finally {
        this.importing = false
        event.target.value = ''
      }
    },
    async generateBio() {
      this.generatingBio = true
      try {
        await this.save(true)
        const { data } = await api.post(`/portfolios/${this.p.id}/generate-bio`)
        this.d.about = data.bio
        this.flash('Bio generated — feel free to tweak it')
      } catch (err) {
        this.flash(apiError(err, 'AI bio generation is unavailable'), true)
      } finally {
        this.generatingBio = false
      }
    },
    async switchTab(t) {
      this.tab = t
      if (t === 'analytics') {
        this.analytics = null
        try {
          const { data } = await api.get(`/portfolios/${this.p.id}/analytics`)
          this.analytics = data
        } catch (err) {
          this.flash(apiError(err, 'Could not load analytics'), true)
        }
      } else if (t === 'messages') {
        this.messages = null
        try {
          const { data } = await api.get(`/portfolios/${this.p.id}/messages`)
          this.messages = data
        } catch (err) {
          this.flash(apiError(err, 'Could not load messages'), true)
        }
      }
    },
    barHeight(count) {
      const max = Math.max(...this.analytics.views_by_day.map((x) => x.count), 1)
      return `${Math.max(8, (count / max) * 100)}%`
    },
  },
}
</script>

<style scoped>
.ed-toolbar {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 18px;
}
.publish-bar { display: flex; align-items: center; justify-content: space-between; gap: 14px; }
.tabs { display: flex; gap: 6px; margin-bottom: 18px; border-bottom: 1px solid var(--border); }
.tab {
  background: none; border: none; color: var(--text-muted);
  font-family: var(--font-body); font-size: 14px; font-weight: 600;
  padding: 10px 16px; cursor: pointer; border-bottom: 2px solid transparent;
}
.tab.active { color: var(--text); border-bottom-color: var(--primary); }
.ai-import { border-color: rgba(109, 92, 255, 0.5); background: linear-gradient(160deg, rgba(109, 92, 255, 0.1), var(--bg-card)); }
.theme-picker { display: flex; gap: 10px; flex-wrap: wrap; }
.theme-opt {
  display: inline-flex; align-items: center; gap: 8px;
  background: var(--bg-soft); border: 1px solid var(--border); color: var(--text);
  border-radius: 10px; padding: 8px 14px; font-size: 13.5px; font-weight: 600; cursor: pointer;
}
.theme-opt.active { border-color: var(--primary); box-shadow: 0 0 0 1px var(--primary); }
.theme-dot { width: 16px; height: 16px; border-radius: 50%; border: 1px solid var(--border); display: inline-block; }
.order-row {
  display: flex; align-items: center; justify-content: space-between;
  padding: 8px 12px; border: 1px solid var(--border); border-radius: 10px; margin-bottom: 8px;
  background: var(--bg-soft); font-size: 14px; font-weight: 600;
}
.bars { display: flex; align-items: flex-end; gap: 3px; height: 120px; }
.bar-wrap { flex: 1; height: 100%; display: flex; align-items: flex-end; max-width: 26px; }
.bar { width: 100%; background: linear-gradient(180deg, #7c6bff, #5a45f5); border-radius: 4px 4px 0 0; min-height: 6px; }
.ref-table { width: 100%; border-collapse: collapse; font-size: 14px; }
.ref-table td { padding: 8px 4px; border-bottom: 1px solid var(--border); }
</style>
