<template>
  <div class="auth-wrap">
    <div class="card auth-card">
      <router-link to="/" class="logo" style="margin-bottom: 22px">
        <span class="logo-mark">P</span> Portfolium
      </router-link>
      <h1>Welcome back</h1>
      <p class="muted" style="margin-bottom: 22px">Sign in to manage your portfolios.</p>

      <div v-if="error" class="alert alert-error">{{ error }}</div>

      <form @submit.prevent="submit">
        <div class="field">
          <label>Email</label>
          <input v-model="email" class="input" type="email" required placeholder="you@example.com" />
        </div>
        <div class="field">
          <label>Password</label>
          <input v-model="password" class="input" type="password" required placeholder="••••••••" />
        </div>
        <button class="btn btn-primary" style="width: 100%" :disabled="loading">
          <span v-if="loading" class="spinner"></span>
          <span v-else>Sign in</span>
        </button>
      </form>

      <p class="muted" style="margin-top: 18px; text-align: center; font-size: 14px">
        No account yet?
        <router-link to="/register" style="color: #cfc8ff; font-weight: 600">Create one free</router-link>
      </p>
    </div>
  </div>
</template>

<script>
import api, { apiError } from '../api'

export default {
  name: 'LoginView',
  data() {
    return { email: '', password: '', error: '', loading: false }
  },
  methods: {
    async submit() {
      this.loading = true
      this.error = ''
      try {
        const { data } = await api.post('/auth/login', { email: this.email, password: this.password })
        localStorage.setItem('token', data.access_token)
        this.$router.push(this.$route.query.next || '/dashboard')
      } catch (err) {
        this.error = apiError(err, 'Sign in failed')
      } finally {
        this.loading = false
      }
    },
  },
}
</script>
