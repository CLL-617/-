<template>
    <div class="layout">
        <Navbar />
        <main class="main-content">
            <router-view />
        </main>
    </div>
</template>

<script setup>
import Navbar from './Navbar.vue'
</script>

<style scoped>
.layout {
    min-height: 100vh;
    display: flex;
    flex-direction: column;
}

.main-content {
    flex: 1;
    padding: 104px 40px 40px;
    max-width: 1600px;
    margin: 0 auto;
    width: 100%;
}
</style>
