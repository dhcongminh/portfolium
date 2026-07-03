<template>
  <div>
    <AppNav />
    <div class="container" style="padding: 40px 24px 80px">
      <div class="dash-head">
        <div>
          <h1 style="font-size: 28px">My portfolios</h1>
          <p class="muted" style="margin: 0">Create, edit and share your professional portfolios.</p>
        </div>
        <button class="btn btn-primary" @click="creating = true">+ New portfolio</button>
      </div>

      <div v-if="error" class="alert alert-error">{{ error }}</div>

      <!-- Create dialog -->
      <div v-if="creating" class="card" style="margin-bottom: 24px; max-width: 560px">
        <h3 style="font-size: 16px">New portfolio</h3>
        <div class="row">
          <div class="field">
            <label>Title</label>
            <input v-model="newTitle" class="input" placeholder="My Portfolio" />
          </div>
          <div class="field">
            <label>URL slug</label>
            <input v-model="newSlug" class="input" placeholder="john-doe" @input="newSlug = slugify(newSlug)" />
          </div>
        </div>
        <p class="muted" style="font-size: 13px">Your public URL: <b>portfolium.io.vn/u/{{ newSlug || 'your-slug' }}</b></p>
        <div style="display: flex; gap: 10px">
          <button class="btn btn-primary btn-sm" :disabled="!newSlug || busy" @click="create">Create</button>
          <button class="btn btn-ghost btn-sm" @click="creating = false">Cancel</button>
        </div>
      </div>

      <div v-if="loading" style="text-align: center; padding: 60px"><span class="spinner"></span></div>

      <!-- Empty state -->
      <div v-else-if="!portfolios.length && !creating" class="card empty">
        <div style="font-size: 40px">🗂️</div>
        <h3>No portfolios yet</h3>
        <p class="muted">Create your first portfolio and let AI fill it from your CV.</p>
        <button class="btn btn-primary" @click="creating = true">Create my first portfolio</button>
      </div>

      <!-- List -->
      <div class="pf-grid">
        <div v-for="p in portfolios" :key="p.id" class="card pf-card">
          <div class="pf-top">
            <h3 style="font-size: 17px; margin: 0">{{ p.title }}</h3>
            <span class="badge" :class="p.is_published ? 'badge-live' : 'badge-draft'">
              {{ p.is_published ? 'Live' : 'Draft' }}
            </span>
          </div>
          <p class="muted" style="font-size: 13.5px; margin: 6px 0 16px">
            /u/{{ p.slug }} · theme: {{ p.theme }}
          </p>
          <div class="pf-actions">
            <router-link class="btn btn-primary btn-sm" :to="`/editor/${p.id}`">Edit</router-link>
            <a v-if="p.is_published" class="btn btn-ghost btn-sm" :href="`/u/${p.slug}`" target="_blank">View</a>
            <button class="btn btn-danger btn-sm" @click="remove(p)">Delete</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import api, { apiError } from '../api'
import AppNav from '../components/AppNav.vue'

export default {
  name: 'DashboardView',
  components: { AppNav },
  data() {
    return {
      portfolios: [],
      loading: true,
      creating: false,
      newTitle: 'My Portfolio',
      newSlug: '',
      busy: false,
      error: '',
    }
  },
  async created() {
    await this.load()
  },
  methods: {
    slugify(value) {
      return value
        .toLowerCase()
        .normalize('NFD')
        .replace(/[̀-ͯ]/g, '')
        .replace(/đ/g, 'd')
        .replace(/[^a-z0-9-]/g, '-')
        .replace(/-+/g, '-')
        .slice(0, 60)
    },
    async load() {
      this.loading = true
      try {
        const { data } = await api.get('/portfolios')
        this.portfolios = data
      } catch (err) {
        this.error = apiError(err, 'Could not load portfolios')
      } finally {
        this.loading = false
      }
    },
    async create() {
      this.busy = true
      this.error = ''
      try {
        const { data } = await api.post('/portfolios', {
          title: this.newTitle || 'My Portfolio',
          slug: this.newSlug.replace(/^-+|-+$/g, ''),
        })
        this.$router.push(`/editor/${data.id}`)
      } catch (err) {
        this.error = apiError(err, 'Could not create portfolio')
      } finally {
        this.busy = false
      }
    },
    async remove(p) {
      if (!confirm(`Delete "${p.title}"? This cannot be undone.`)) return
      try {
        await api.delete(`/portfolios/${p.id}`)
        this.portfolios = this.portfolios.filter((x) => x.id !== p.id)
      } catch (err) {
        this.error = apiError(err, 'Could not delete portfolio')
      }
    },
  },
}
</script>

<style scoped>
.dash-head { display: flex; align-items: center; justify-content: space-between; gap: 16px; margin-bottom: 28px; flex-wrap: wrap; }
.pf-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 18px; }
.pf-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.pf-actions { display: flex; gap: 8px; flex-wrap: wrap; }
.empty { text-align: center; padding: 60px 24px; }
.empty h3 { margin: 12px 0 6px; }
.empty .btn { margin-top: 10px; }
</style>
