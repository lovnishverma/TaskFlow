<script setup>
import { onMounted, ref } from 'vue';
import AppNavbar from '@/components/layout/AppNavbar.vue';
import AppSidebar from '@/components/layout/AppSidebar.vue';
import ToastContainer from '@/components/layout/ToastContainer.vue';
import taskService from '@/services/taskService';

const mobileMenuOpen = ref(false);
const apiHealthy = ref(true);

async function verifyBackendConnection() {
  try {
    await taskService.checkHealth();
    apiHealthy.value = true;
  } catch {
    apiHealthy.value = false;
  }
}

onMounted(() => {
  verifyBackendConnection();
});
</script>

<template>
  <div class="tf-app-shell">
    <AppNavbar :api-healthy="apiHealthy" @toggle-mobile-menu="mobileMenuOpen = !mobileMenuOpen" />

    <div class="tf-body-wrapper">
      <AppSidebar :mobile-open="mobileMenuOpen" @close="mobileMenuOpen = false" />

      <main class="tf-main-content">
        <div class="container-fluid px-0" style="max-width: 1120px">
          <RouterView />
        </div>
      </main>
    </div>

    <ToastContainer />
  </div>
</template>
