<template>
  <header class="nav">
    <div class="container nav-inner">
      <router-link to="/" class="logo">
        <span class="logo-mark">P</span>
        <span>Portfolium</span>
      </router-link>
      <nav class="nav-links">
        <template v-if="loggedIn">
          <router-link class="btn btn-ghost btn-sm" to="/dashboard">Dashboard</router-link>
          <button class="btn btn-ghost btn-sm" @click="logout">Sign out</button>
        </template>
        <template v-else>
          <router-link class="btn btn-ghost btn-sm" to="/login">Sign in</router-link>
          <router-link class="btn btn-primary btn-sm" to="/register">Get started free</router-link>
        </template>
      </nav>
    </div>
  </header>
</template>

<script>
export default {
  name: 'AppNav',
  computed: {
    loggedIn() {
      return Boolean(localStorage.getItem('token'))
    },
  },
  methods: {
    logout() {
      localStorage.removeItem('token')
      this.$router.push('/')
    },
  },
}
</script>
