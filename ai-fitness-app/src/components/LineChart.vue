<template>
  <view class="chart-wrap">
    <canvas canvas-id="lineChart" id="lineChart" class="chart-canvas" :style="{ width: canvasWidth + 'px', height: canvasHeight + 'px' }"></canvas>
  </view>
</template>

<script setup>
import { onMounted, watch, getCurrentInstance } from 'vue'

const props = defineProps({
  data: { type: Array, default: () => [] },
  unit: { type: String, default: '' },
  height: { type: Number, default: 200 }
})

const canvasWidth = 320
const canvasHeight = props.height

function drawChart() {
  if (!props.data || props.data.length < 2) return

  const ctx = wx.createCanvasContext('lineChart', getCurrentInstance())
  const padding = { top: 20, right: 20, bottom: 40, left: 40 }
  const chartW = canvasWidth - padding.left - padding.right
  const chartH = canvasHeight - padding.top - padding.bottom

  const values = props.data.map(d => d.value)
  const minVal = Math.min(...values) - 1
  const maxVal = Math.max(...values) + 1
  const range = maxVal - minVal || 1

  // Grid lines
  const gridCount = 4
  ctx.setStrokeStyle('rgba(255, 255, 255, 0.06)')
  ctx.setLineWidth(0.5)
  for (let i = 0; i <= gridCount; i++) {
    const y = padding.top + (chartH / gridCount) * i
    ctx.beginPath()
    ctx.moveTo(padding.left, y)
    ctx.lineTo(canvasWidth - padding.right, y)
    ctx.stroke()

    // Y labels
    const val = maxVal - (range / gridCount) * i
    ctx.setFillStyle('rgba(255, 255, 255, 0.3)')
    ctx.setFontSize(10)
    ctx.setTextAlign('right')
    ctx.fillText(val.toFixed(1), padding.left - 6, y + 4)
  }

  // Calculate points
  const points = props.data.map((d, i) => ({
    x: padding.left + (i / (props.data.length - 1)) * chartW,
    y: padding.top + ((maxVal - d.value) / range) * chartH,
    label: d.label,
    value: d.value
  }))

  // Gradient fill under line
  const gradient = ctx.createLinearGradient(0, padding.top, 0, canvasHeight - padding.bottom)
  gradient.addColorStop(0, 'rgba(255, 255, 255, 0.15)')
  gradient.addColorStop(1, 'rgba(255, 255, 255, 0)')
  ctx.beginPath()
  ctx.moveTo(points[0].x, canvasHeight - padding.bottom)
  points.forEach(p => ctx.lineTo(p.x, p.y))
  ctx.lineTo(points[points.length - 1].x, canvasHeight - padding.bottom)
  ctx.closePath()
  ctx.setFillStyle(gradient)
  ctx.fill()

  // Line
  ctx.beginPath()
  ctx.setStrokeStyle('rgba(255, 255, 255, 0.8)')
  ctx.setLineWidth(2)
  ctx.setLineJoin('round')
  points.forEach((p, i) => {
    if (i === 0) ctx.moveTo(p.x, p.y)
    else ctx.lineTo(p.x, p.y)
  })
  ctx.stroke()

  // Data points
  points.forEach(p => {
    ctx.beginPath()
    ctx.arc(p.x, p.y, 3, 0, 2 * Math.PI)
    ctx.setFillStyle('#FFFFFF')
    ctx.fill()
    ctx.beginPath()
    ctx.arc(p.x, p.y, 5, 0, 2 * Math.PI)
    ctx.setFillStyle('rgba(255, 255, 255, 0.2)')
    ctx.fill()
  })

  // X labels (show every Nth)
  const step = Math.max(1, Math.floor(props.data.length / 6))
  ctx.setFillStyle('rgba(255, 255, 255, 0.3)')
  ctx.setFontSize(9)
  ctx.setTextAlign('center')
  points.forEach((p, i) => {
    if (i % step === 0 || i === points.length - 1) {
      const label = p.label.length > 5 ? p.label.slice(5) : p.label
      ctx.fillText(label, p.x, canvasHeight - padding.bottom + 20)
    }
  })

  ctx.draw()
}

onMounted(() => {
  setTimeout(drawChart, 150)
})

watch(() => props.data, () => {
  setTimeout(drawChart, 50)
}, { deep: true })
</script>

<style lang="scss" scoped>
.chart-wrap {
  width: 100%;
  display: flex;
  justify-content: center;
}
.chart-canvas {
  width: 320px;
}
</style>
