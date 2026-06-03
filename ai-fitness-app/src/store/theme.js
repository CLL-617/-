import { defineStore } from 'pinia'

const THEME_KEY = 'fitness_theme'
const CUSTOM_BG_KEY = 'fitness_custom_bg'

const presets = {
  'dark-white': {
    name: '透明白',
    bg: '#0A0C14',
    bgCard: 'rgba(255,255,255,0.06)',
    accent: '#FFFFFF',
    accentRgb: '255,255,255',
    textPrimary: '#FFFFFF',
    textSecondary: 'rgba(255,255,255,0.6)',
    textMuted: 'rgba(255,255,255,0.3)',
    danger: '#FF7043',
    gradientAccent: 'linear-gradient(135deg, rgba(255,255,255,0.95), rgba(255,255,255,0.7))'
  },
  'dark-gold': {
    name: '暗金',
    bg: '#0D0B08',
    bgCard: 'rgba(212,168,83,0.08)',
    accent: '#D4A853',
    accentRgb: '212,168,83',
    textPrimary: '#F5E6C8',
    textSecondary: 'rgba(245,230,200,0.6)',
    textMuted: 'rgba(245,230,200,0.3)',
    danger: '#E57373',
    gradientAccent: 'linear-gradient(135deg, #D4A853, #B8860B)'
  },
  'dark-green': {
    name: '暗绿',
    bg: '#071A0E',
    bgCard: 'rgba(76,175,80,0.08)',
    accent: '#4CAF50',
    accentRgb: '76,175,80',
    textPrimary: '#E8F5E9',
    textSecondary: 'rgba(232,245,233,0.6)',
    textMuted: 'rgba(232,245,233,0.3)',
    danger: '#FF7043',
    gradientAccent: 'linear-gradient(135deg, #66BB6A, #388E3C)'
  },
  'dark-purple': {
    name: '暗紫',
    bg: '#0E0A1A',
    bgCard: 'rgba(171,71,188,0.08)',
    accent: '#AB47BC',
    accentRgb: '171,71,188',
    textPrimary: '#F3E5F5',
    textSecondary: 'rgba(243,229,245,0.6)',
    textMuted: 'rgba(243,229,245,0.3)',
    danger: '#FF7043',
    gradientAccent: 'linear-gradient(135deg, #BA68C8, #8E24AA)'
  },
  'dark-red': {
    name: '暗红',
    bg: '#1A0A0A',
    bgCard: 'rgba(239,83,80,0.08)',
    accent: '#EF5350',
    accentRgb: '239,83,80',
    textPrimary: '#FFEBEE',
    textSecondary: 'rgba(255,235,238,0.6)',
    textMuted: 'rgba(255,235,238,0.3)',
    danger: '#FF7043',
    gradientAccent: 'linear-gradient(135deg, #EF5350, #C62828)'
  },
  'dark-blue': {
    name: '暗蓝',
    bg: '#0A0E1A',
    bgCard: 'rgba(66,165,245,0.08)',
    accent: '#42A5F5',
    accentRgb: '66,165,245',
    textPrimary: '#E3F2FD',
    textSecondary: 'rgba(227,242,253,0.6)',
    textMuted: 'rgba(227,242,253,0.3)',
    danger: '#FF7043',
    gradientAccent: 'linear-gradient(135deg, #64B5F6, #1976D2)'
  },
  'light': {
    name: '浅色模式',
    bg: '#F5F5F5',
    bgCard: 'rgba(255,255,255,0.85)',
    accent: '#1A1A2E',
    accentRgb: '26,26,46',
    textPrimary: '#1A1A2E',
    textSecondary: 'rgba(26,26,46,0.6)',
    textMuted: 'rgba(26,26,46,0.35)',
    danger: '#E53935',
    gradientAccent: 'linear-gradient(135deg, #1A1A2E, #2D2D44)'
  }
}

function getSavedTheme() {
  return uni.getStorageSync(THEME_KEY) || 'dark-white'
}

function getSavedBg() {
  return uni.getStorageSync(CUSTOM_BG_KEY) || ''
}

export const useThemeStore = defineStore('theme', {
  state: () => ({
    currentId: getSavedTheme(),
    customBg: getSavedBg(),
    presets
  }),
  getters: {
    current(state) {
      return state.presets[state.currentId] || state.presets['dark-white']
    },
    // Returns inline style object for page root container
    pageStyle(state) {
      const t = this.current
      const isLight = t.bg === '#F5F5F5'
      const style = {
        backgroundColor: t.bg,
        '--bg': t.bg,
        '--accent': t.accent,
        '--accent-rgb': t.accentRgb,
        '--text-primary': t.textPrimary,
        '--text-secondary': t.textSecondary,
        '--text-muted': t.textMuted,
        '--danger': t.danger,
        '--gradient-accent': t.gradientAccent,
        '--accent-dim': isLight ? 'rgba(0,0,0,0.06)' : `rgba(${t.accentRgb},0.1)`,
        '--accent-glass': isLight ? 'rgba(0,0,0,0.04)' : `rgba(${t.accentRgb},0.06)`,
        '--card-border': isLight ? 'rgba(0,0,0,0.08)' : `rgba(${t.accentRgb},0.12)`,
        '--divider': isLight ? 'rgba(0,0,0,0.08)' : 'rgba(255,255,255,0.08)',
        '--card-bg': isLight ? 'rgba(255,255,255,0.85)' : `rgba(${t.accentRgb},0.06)`
      }
      if (state.customBg) {
        style.backgroundImage = `url(${state.customBg})`
        style.backgroundSize = 'cover'
        style.backgroundPosition = 'center'
      }
      return style
    },
    // Returns inline style for card elements
    cardStyle() {
      const t = this.current
      return {
        background: `linear-gradient(145deg, ${t.bgCard}, rgba(${t.accentRgb},0.03))`,
        border: `1rpx solid rgba(${t.accentRgb},0.12)`
      }
    },
    // Returns inline style for glow card elements
    glowStyle() {
      const t = this.current
      return {
        background: `linear-gradient(145deg, ${t.bgCard}, rgba(${t.accentRgb},0.03))`,
        border: `1rpx solid rgba(${t.accentRgb},0.15)`,
        boxShadow: `0 0 24rpx rgba(${t.accentRgb},0.04)`
      }
    }
  },
  actions: {
    setTheme(id) {
      this.currentId = id
      uni.setStorageSync(THEME_KEY, id)
      this._applySystemBar()
    },
    setCustomBg(bg) {
      this.customBg = bg
      uni.setStorageSync(CUSTOM_BG_KEY, bg)
    },
    _applySystemBar() {
      const t = this.current
      try {
        uni.setBackgroundColor({
          backgroundColor: t.bg,
          backgroundColorTop: t.bg,
          backgroundColorBottom: t.bg
        })
      } catch (e) {}
      try {
        const isLight = t.bg === '#F5F5F5'
        uni.setNavigationBarColor({
          frontColor: isLight ? '#000000' : '#ffffff',
          backgroundColor: t.bg,
          animation: { duration: 300, timingFunc: 'easeIn' }
        })
      } catch (e) {}
    },
    init() {
      this._applySystemBar()
    }
  }
})
