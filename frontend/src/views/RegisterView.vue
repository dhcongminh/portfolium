<template>
  <div class="auth-wrap">
    <div class="card auth-card">
      <router-link to="/" class="logo" style="margin-bottom: 22px">
        <span class="logo-mark">P</span> Portfolium
      </router-link>
      <h1>Create your account</h1>
      <p class="muted" style="margin-bottom: 22px">Your professional portfolio is minutes away.</p>

      <div v-if="error" class="alert alert-error">{{ error }}</div>

      <form @submit.prevent="submit">
        <div class="field">
          <label>Full name</label>
          <input v-model="fullName" class="input" type="text" required placeholder="John Doe" />
        </div>
        <div class="field">
          <label>Email</label>
          <input v-model="email" class="input" type="email" required placeholder="you@example.com" />
        </div>
        <div class="field">
          <label>Password</label>
          <input v-model="password" class="input" type="password" required minlength="6" placeholder="At least 6 characters" />
        </div>
        <button class="btn btn-primary" style="width: 100%" :disabled="loading">
          <span v-if="loading" class="spinner"></span>
          <span v-else>Create account</span>
        </button>
      </form>

      <p class="muted" style="margin-top: 18px; text-align: center; font-size: 14px">
        Already have an account?
        <router-link to="/login" style="color: #cfc8ff; font-weight: 600">Sign in</router-link>
      </p>
    </div>
  </div>
</template>

<script>
import api, { apiError } from '../api'

export default {
  name: 'RegisterView',
  data() {
    return { fullName: '', email: '', password: '', error: '', loading: false }
  },
  methods: {
    async submit() {
      this.loading = true
      this.error = ''
      try {
        const { data } = await api.post('/auth/register', {
          email: this.email,
          password: this.password,
          full_name: this.fullName,
        })
        localStorage.setItem('token', data.access_token)
        this.$router.push('/dashboard')
      } catch (err) {
        this.error = apiError(err, 'Registration failed')
      } finally {
        this.loading = false
      }
    },
  },
}
</script>
