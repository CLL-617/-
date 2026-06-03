export function calcBMI(weight, height) {
  if (!weight || !height) return 0
  const h = height / 100
  return +(weight / (h * h)).toFixed(1)
}

export function calcBMR(weight, height, age, gender = 1) {
  if (gender === 1) {
    return Math.round(88.362 + 13.397 * weight + 4.799 * height - 5.677 * age)
  }
  return Math.round(447.593 + 9.247 * weight + 3.098 * height - 4.330 * age)
}

export function calcTargetCalories(bmr, activityLevel = 1.4) {
  return Math.round(bmr * activityLevel - 500)
}

export function calcProgress(current, target) {
  if (!target) return 0
  return Math.min(Math.round((current / target) * 100), 100)
}

export function calcNutritionPercent(current, target) {
  if (!target) return 0
  return Math.min(Math.round((current / target) * 100), 100)
}
