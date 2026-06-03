---
name: frontend-design
description: |
  Frontend UI/UX design and implementation skill.
  Creates modern, clean, and user-friendly interfaces.
  Supports Vue.js, React, and vanilla HTML/CSS.
  Use when: "design UI", "improve interface", "create component", "make it look better",
  "add styling", "fix layout", "create page design".
---

# Frontend Design Skill

## Overview

This skill helps design and implement modern, clean, and user-friendly frontend interfaces. It follows best practices for UI/UX design and creates production-ready components.

## Design Principles

### 1. Visual Hierarchy
- Use size, color, and spacing to guide user attention
- Important elements should be more prominent
- Group related items together

### 2. Consistency
- Use consistent spacing (8px grid system)
- Maintain consistent color palette
- Use consistent border radius and shadows

### 3. Readability
- Ensure sufficient contrast (WCAG AA minimum)
- Use appropriate font sizes (16px minimum for body)
- Maintain proper line height (1.5-1.6)

### 4. Responsiveness
- Design mobile-first
- Use flexible layouts (CSS Grid, Flexbox)
- Test on multiple screen sizes

## Color System

### Recommended Palettes

**清新自然 (Fresh Nature)**
```css
--primary: #10B981      /* 绿色 */
--primary-light: #D1FAE5
--primary-dark: #059669
--secondary: #6366F1    /* 紫色 */
--accent: #F59E0B       /* 橙色 */
--bg: #F8FAFC           /* 浅灰白 */
--surface: #FFFFFF      /* 白色 */
--text-primary: #1E293B
--text-secondary: #64748B
```

**温暖治愈 (Warm Healing)**
```css
--primary: #F97316      /* 橙色 */
--primary-light: #FFEDD5
--primary-dark: #EA580C
--secondary: #8B5CF6    /* 紫色 */
--accent: #EC4899       /* 粉色 */
--bg: #FFF7ED           /* 暖白 */
--surface: #FFFFFF
--text-primary: #1C1917
--text-secondary: #78716C
```

**深邃优雅 (Deep Elegant)**
```css
--primary: #3B82F6      /* 蓝色 */
--primary-light: #DBEAFE
--primary-dark: #2563EB
--secondary: #10B981    /* 绿色 */
--accent: #8B5CF6       /* 紫色 */
--bg: #0F172A           /* 深蓝 */
--surface: #1E293B
--text-primary: #F1F5F9
--text-secondary: #94A3B8
```

## Typography

### Font Stack
```css
font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
```

### Size Scale
```css
--text-xs: 12px;
--text-sm: 14px;
--text-base: 16px;
--text-lg: 18px;
--text-xl: 20px;
--text-2xl: 24px;
--text-3xl: 30px;
--text-4xl: 36px;
```

## Spacing System

### 8px Grid
```css
--space-1: 4px;
--space-2: 8px;
--space-3: 12px;
--space-4: 16px;
--space-5: 20px;
--space-6: 24px;
--space-8: 32px;
--space-10: 40px;
--space-12: 48px;
```

## Component Patterns

### Card Component
```css
.card {
    background: var(--surface);
    border-radius: 16px;
    border: 1px solid var(--border-color);
    padding: 24px;
    transition: all 0.2s ease;
}

.card:hover {
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    transform: translateY(-2px);
}
```

### Button Component
```css
.btn-primary {
    background: var(--primary);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 24px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s ease;
}

.btn-primary:hover {
    background: var(--primary-dark);
}
```

### Input Component
```css
.input {
    background: var(--surface);
    border: 1.5px solid var(--border-color);
    border-radius: 10px;
    padding: 12px 16px;
    font-size: 16px;
    transition: all 0.2s ease;
}

.input:focus {
    border-color: var(--primary);
    outline: none;
}
```

## Layout Patterns

### Navigation Bar
```css
.navbar {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    height: 72px;
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--border-color);
    z-index: 1000;
}
```

### Page Container
```css
.page-container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 24px;
    padding-top: 96px; /* navbar height + padding */
}
```

### Grid Layout
```css
.grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 24px;
}
```

## Animation Guidelines

### Transitions
- Use 0.2s for micro-interactions
- Use 0.3s for page transitions
- Use ease or ease-out timing

### Hover Effects
- Subtle translateY (-1px to -2px)
- Shadow enhancement
- Color darkening

### Loading States
- Use skeleton screens
- Spinner for short waits
- Progress bar for long operations

## Accessibility

### Color Contrast
- Text on background: minimum 4.5:1
- Large text: minimum 3:1
- Interactive elements: minimum 3:1

### Focus States
```css
:focus-visible {
    outline: 2px solid var(--primary);
    outline-offset: 2px;
}
```

### Touch Targets
- Minimum size: 44px x 44px
- Adequate spacing between targets

## Vue.js Component Template

```vue
<template>
    <div class="component-name">
        <!-- Content here -->
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

// Props
const props = defineProps({
    // Define props here
})

// Emits
const emit = defineEmits(['update'])

// State
const data = ref(null)

// Methods
const handleClick = () => {
    emit('update', data.value)
}

// Lifecycle
onMounted(() => {
    // Initialize component
})
</script>

<style scoped>
.component-name {
    /* Component styles */
}
</style>
```

## Common Issues & Solutions

### Issue: Text not visible on colored background
**Solution**: Ensure sufficient contrast ratio (4.5:1 minimum)

### Issue: Layout breaking on mobile
**Solution**: Use responsive units (%, vw, vh) and media queries

### Issue: Inconsistent spacing
**Solution**: Use CSS custom properties for spacing values

### Issue: Slow animations
**Solution**: Use transform and opacity for GPU acceleration

## Quick Reference

### When to use this skill:
- Creating new UI components
- Improving existing interface design
- Fixing layout issues
- Adding responsive design
- Implementing design systems
- Creating color themes
- Designing forms and inputs
- Building navigation systems

### Output format:
- Vue.js components (.vue files)
- CSS custom properties
- Responsive layouts
- Accessible markup
