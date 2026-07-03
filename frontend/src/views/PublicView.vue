<template>
  <div style="min-height: 100vh">
    <div v-if="loading" class="center"><span class="spinner"></span></div>
    <div v-else-if="notFound" class="center nf">
      <h1 style="font-size: 60px; margin: 0">404</h1>
      <p class="muted">This portfolio doesn't exist or isn't published yet.</p>
      <router-link class="btn btn-primary" to="/">Create yours with Portfolium</router-link>
    </div>
    <PortfolioRender
      v-else
      :data="portfolio.data"
      :theme="portfolio.theme"
      :section-order="portfolio.section_order"
      :slug="portfolio.slug"
    />
  </div>
</template>

<script>
import api from '../api'
import PortfolioRender from '../components/PortfolioRender.vue'

export default {
  name: 'PublicView',
  components: { PortfolioRender },
  data() {
    return { portfolio: null, loading: true, notFound: false }
  },
  async created() {
    try {
      const { data } = await api.get(`/public/${this.$route.params.slug}`)
      this.portfolio = data
      const name = data.data?.hero?.name
      document.title = name ? `${name} — Portfolio` : data.title
      const desc = document.querySelector('meta[name="description"]')
      if (desc && data.data?.about) desc.setAttribute('content', data.data.about.slice(0, 160))
    } catch (err) {
      this.notFound = true
    } finally {
      this.loading = false
    }
  },
}
</script>

<style scoped>
.center {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 12px;
}
.nf { text-align: center; padding: 24px; }
</style>
