import { defineStore } from 'pinia'
import { saveWorkoutLog } from '@/api/workout'
import { getToday } from '@/utils/date'

export const useWorkoutStore = defineStore('workout', {
  state: () => ({
    plan: null,
    exerciseIndex: 0,
    currentSet: 1,
    phase: 'work', // 'work' | 'rest' | 'done'
    secondsLeft: 0,
    paused: false,
    startTime: null,
    timer: null
  }),
  getters: {
    currentExercise(state) {
      if (!state.plan) return null
      return state.plan.exercises[state.exerciseIndex] || null
    },
    totalExercises(state) {
      return state.plan?.exercises?.length || 0
    },
    totalSets(state) {
      return this.currentExercise?.sets || 0
    },
    isLastSet(state) {
      return state.currentSet >= this.totalSets
    },
    isLastExercise(state) {
      return state.exerciseIndex >= state.plan?.exercises?.length - 1
    },
    isDone(state) {
      return state.phase === 'done'
    },
    progress(state) {
      if (!state.plan) return 0
      const total = state.plan.exercises.reduce((s, e) => s + e.sets, 0)
      let done = 0
      for (let i = 0; i < state.exerciseIndex; i++) {
        done += state.plan.exercises[i].sets
      }
      done += state.currentSet - 1
      if (state.phase === 'rest') done += 1
      return Math.round((done / total) * 100)
    }
  },
  actions: {
    startWorkout(plan) {
      this.plan = plan
      this.exerciseIndex = 0
      this.currentSet = 1
      this.phase = 'work'
      this.secondsLeft = plan.exercises[0].reps
      this.paused = false
      this.startTime = Date.now()
      this.startTimer()
    },
    startTimer() {
      this.clearTimer()
      this.timer = setInterval(() => {
        if (this.paused) return
        if (this.secondsLeft > 0) {
          this.secondsLeft--
        } else {
          this.onTimerEnd()
        }
      }, 1000)
    },
    clearTimer() {
      if (this.timer) {
        clearInterval(this.timer)
        this.timer = null
      }
    },
    onTimerEnd() {
      if (this.phase === 'work') {
        // Work phase done, start rest
        this.phase = 'rest'
        this.secondsLeft = this.currentExercise.restSeconds
      } else if (this.phase === 'rest') {
        // Rest done, move to next set or exercise
        this.advanceSet()
      }
    },
    advanceSet() {
      if (this.currentSet < this.totalSets) {
        // More sets in current exercise
        this.currentSet++
        this.phase = 'work'
        this.secondsLeft = this.currentExercise.reps
      } else if (!this.isLastExercise) {
        // Move to next exercise
        this.exerciseIndex++
        this.currentSet = 1
        this.phase = 'work'
        this.secondsLeft = this.currentExercise.reps
      } else {
        // Workout complete
        this.finish()
      }
    },
    doneSet() {
      // User manually marks current set as done
      this.clearTimer()
      this.advanceSet()
      if (this.phase !== 'done') {
        this.startTimer()
      }
    },
    pause() {
      this.paused = true
    },
    resume() {
      this.paused = false
    },
    skipExercise() {
      if (this.isLastExercise) {
        this.finish()
      } else {
        this.exerciseIndex++
        this.currentSet = 1
        this.phase = 'work'
        this.secondsLeft = this.currentExercise.reps
        this.startTimer()
      }
    },
    finish() {
      this.clearTimer()
      this.phase = 'done'
      this.saveLog()
    },
    async saveLog() {
      if (!this.plan || !this.startTime) return
      const duration = Math.round((Date.now() - this.startTime) / 1000 / 60)
      const exercises = (this.plan.exercises || []).map(ex => ({
        name: ex.name,
        sets: ex.sets,
        reps: ex.reps
      }))
      try {
        await saveWorkoutLog({
          planId: this.plan._id,
          planName: this.plan.name,
          duration,
          exerciseCount: this.plan.exercises?.length || 0,
          exercises,
          date: getToday()
        })
      } catch (e) {
        console.error('保存训练记录失败:', e)
      }
    },
    cleanup() {
      this.clearTimer()
      this.plan = null
      this.exerciseIndex = 0
      this.currentSet = 1
      this.phase = 'work'
      this.secondsLeft = 0
      this.paused = false
      this.startTime = null
    }
  }
})
