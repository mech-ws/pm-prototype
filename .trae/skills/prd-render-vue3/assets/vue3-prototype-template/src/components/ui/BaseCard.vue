<template>
  <section class="card">
    <header v-if="title || $slots.header" class="card__header">
      <slot name="header">
        <div>
          <h2 class="card__title">{{ title }}</h2>
          <p v-if="description" class="card__description">{{ description }}</p>
        </div>
      </slot>
    </header>
    <div class="card__body">
      <slot />
    </div>
  </section>
</template>

<script setup>
defineProps({
  description: {
    type: String,
    default: ""
  },
  title: {
    type: String,
    default: ""
  }
});
</script>

<style scoped>
.card {
  background: var(--color-card);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
}

.card__header {
  padding: var(--space-4) var(--space-4) 0;
}

.card__title {
  margin: 0;
  font-size: var(--font-size-lg);
}

.card__description {
  margin: 6px 0 0;
  color: var(--color-muted-foreground);
  font-size: var(--font-size-sm);
}

.card__body {
  padding: var(--space-4);
}
</style>
