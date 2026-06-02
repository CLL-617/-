import { createRouter, createWebHistory } from 'vue-router'

const routes = [
    {
        path: '/login',
        name: 'Login',
        component: () => import('../views/Login.vue')
    },
    {
        path: '/register',
        name: 'Register',
        component: () => import('../views/Register.vue')
    },
    {
        path: '/',
        component: () => import('../components/Layout.vue'),
        children: [
            { path: '', name: 'Home', component: () => import('../views/Home.vue') },
            { path: 'record', name: 'Record', component: () => import('../views/Record.vue') },
            { path: 'record/create', name: 'RecordCreate', component: () => import('../views/RecordCreate.vue') },
            { path: 'photo', name: 'Photo', component: () => import('../views/Photo.vue') },
            { path: 'reminder', name: 'Reminder', component: () => import('../views/Reminder.vue') },
            { path: 'expense', name: 'Expense', component: () => import('../views/Expense.vue') },
            { path: 'checkin', name: 'Checkin', component: () => import('../views/Checkin.vue') },
            { path: 'profile', name: 'Profile', component: () => import('../views/Profile.vue') }
        ]
    }
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

router.beforeEach((to, from, next) => {
    const token = localStorage.getItem('token')
    if (to.path !== '/login' && to.path !== '/register' && !token) {
        next('/login')
    } else {
        next()
    }
})

export default router
