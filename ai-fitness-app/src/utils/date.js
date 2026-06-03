export function formatDate(date = new Date(), fmt = 'YYYY-MM-DD') {
  const y = date.getFullYear()
  const m = String(date.getMonth() + 1).padStart(2, '0')
  const d = String(date.getDate()).padStart(2, '0')
  return fmt.replace('YYYY', y).replace('MM', m).replace('DD', d)
}

export function getToday() {
  return formatDate(new Date())
}

export function getWeekday(dateStr) {
  const days = ['日', '一', '二', '三', '四', '五', '六']
  return '周' + days[new Date(dateStr).getDay()]
}

export function getMonthDays(year, month) {
  return new Date(year, month, 0).getDate()
}

export function getGreeting() {
  const h = new Date().getHours()
  if (h < 6) return '夜深了'
  if (h < 12) return '早上好'
  if (h < 14) return '中午好'
  if (h < 18) return '下午好'
  return '晚上好'
}
