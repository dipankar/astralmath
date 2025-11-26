<template>
  <div class="h-screen bg-gradient-to-br from-primary-50 to-secondary-50 dark:from-surface-900 dark:to-surface-800">
    <!-- App Shell -->
    <div class="flex flex-col h-full">
      <!-- App Bar -->
      <header class="bg-surface-100-800-token border-b border-surface-300-600-token px-6 py-4">
        <div class="flex items-center justify-between">
          <!-- Logo and Title -->
          <div class="flex items-center space-x-4">
            <button
              @click="toggleSidebar"
              class="btn btn-sm variant-ghost-surface lg:hidden"
            >
              <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M3 5a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zM3 10a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zM3 15a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1z" clip-rule="evenodd" />
              </svg>
            </button>

            <div class="flex items-center space-x-3">
              <div class="w-8 h-8 bg-gradient-to-br from-primary-500 to-secondary-500 rounded-full flex items-center justify-center">
                <span class="text-white font-bold text-sm">⭐</span>
              </div>
              <h1 class="text-xl font-bold bg-gradient-to-r from-primary-600 to-secondary-600 bg-clip-text text-transparent">
                AstroGuide
              </h1>
            </div>
          </div>

          <!-- Header Actions -->
          <div class="flex items-center space-x-4">
            <!-- Theme Toggle -->
            <button
              @click="toggleTheme"
              class="btn btn-sm variant-ghost-surface"
              title="Toggle Theme"
            >
              <span v-if="isDark">☀️</span>
              <span v-else>🌙</span>
            </button>

            <!-- GitHub Link -->
            <a
              href="https://github.com/yourusername/astroguide"
              target="_blank"
              class="btn btn-sm variant-ghost-surface"
              title="View on GitHub"
            >
              <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M10 0C4.477 0 0 4.484 0 10.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.531 1.032 1.531 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0110 4.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.203 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.942.359.31.678.921.678 1.856 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0020 10.017C20 4.484 15.522 0 10 0z" clip-rule="evenodd" />
              </svg>
            </a>
          </div>
        </div>
      </header>

      <!-- Main Content Area -->
      <div class="flex flex-1 overflow-hidden">
        <!-- Sidebar Navigation -->
        <aside
          v-show="sidebarOpen"
          class="w-64 bg-surface-100-800-token border-r border-surface-300-600-token transform transition-transform duration-300 ease-in-out lg:translate-x-0"
          :class="{ '-translate-x-full': !sidebarOpen }"
        >
          <nav class="p-4 space-y-2">
            <router-link
              v-for="item in navigationItems"
              :key="item.path"
              :to="item.path"
              class="flex items-center space-x-3 px-4 py-3 rounded-lg transition-colors hover:bg-surface-200-700-token"
              :class="{ 'bg-primary-500 text-white': $route.path === item.path }"
              @click="closeSidebarOnMobile"
            >
              <span class="text-xl">{{ item.icon }}</span>
              <span class="font-medium">{{ item.name }}</span>
            </router-link>
          </nav>
        </aside>

        <!-- Mobile Sidebar Overlay -->
        <div
          v-if="sidebarOpen"
          class="fixed inset-0 bg-black bg-opacity-50 z-40 lg:hidden"
          @click="closeSidebar"
        ></div>

        <!-- Main Content -->
        <main class="flex-1 overflow-auto">
          <div class="container mx-auto p-6 max-w-7xl">
            <router-view class="fade-in" />
          </div>
        </main>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()

// Reactive state
const isDark = ref(true)
const sidebarOpen = ref(true)

// Navigation items
const navigationItems = [
  { path: '/', name: 'Home', icon: '🏠' },
  { path: '/chart', name: 'Birth Chart', icon: '⭐' },
  { path: '/compatibility', name: 'Compatibility', icon: '💕' },
  { path: '/agent', name: 'Astrologers', icon: '🔮' },
  { path: '/about', name: 'About', icon: 'ℹ️' }
]

// Sidebar management
const toggleSidebar = () => {
  sidebarOpen.value = !sidebarOpen.value
}

const closeSidebar = () => {
  sidebarOpen.value = false
}

const closeSidebarOnMobile = () => {
  if (window.innerWidth < 1024) {
    sidebarOpen.value = false
  }
}

// Theme management
const toggleTheme = () => {
  isDark.value = !isDark.value
  const html = document.documentElement
  if (isDark.value) {
    html.classList.add('dark')
    localStorage.setItem('theme', 'dark')
  } else {
    html.classList.remove('dark')
    localStorage.setItem('theme', 'light')
  }
}

// Initialize theme and responsive sidebar
onMounted(() => {
  // Initialize theme from localStorage
  const savedTheme = localStorage.getItem('theme')
  if (savedTheme) {
    isDark.value = savedTheme === 'dark'
    const html = document.documentElement
    if (isDark.value) {
      html.classList.add('dark')
    } else {
      html.classList.remove('dark')
    }
  }

  // Handle responsive sidebar
  const handleResize = () => {
    if (window.innerWidth < 1024) {
      sidebarOpen.value = false
    } else {
      sidebarOpen.value = true
    }
  }

  handleResize()
  window.addEventListener('resize', handleResize)

  return () => {
    window.removeEventListener('resize', handleResize)
  }
})
</script>

<style scoped>
.router-link-active {
  @apply bg-primary-500 text-white;
}
</style>