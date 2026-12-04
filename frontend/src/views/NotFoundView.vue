<template>
  <section class="tf-card p-5 text-center mx-auto my-4" style="max-width: 540px">
    <div class="display-4 fw-bold text-primary mb-2">404</div>
    <h1 class="h4 fw-semibold mb-2">Page Not Found</h1>
    <p class="text-muted mb-4">
      The page you are looking for does not exist or may have been moved.
    </p>
    <div class="d-flex justify-content-center gap-2">
      <RouterLink to="/" class="btn btn-primary">Go to Dashboard</RouterLink>
      <RouterLink to="/tasks" class="btn btn-outline-secondary">Browse Tasks</RouterLink>
    </div>
  </section>
</template>
