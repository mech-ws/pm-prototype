<template>
  <div class="state-panel" :class="`state-panel--${tone}`">
    <strong class="state-panel__title">{{ title }}</strong>
    <p class="state-panel__description">{{ description }}</p>
  </div>
</template>

<script setup>
defineProps({
  description: {
    type: String,
    required: true
  },
  title: {
    type: String,
    required: true
  },
  tone: {
    type: String,
    default: "info"
  }
});
</script>

<style scoped>
.state-panel {
  padding: 14px 16px;
  border-radius: var(--radius-md);
  border: 1px solid var(--color-border);
  background: var(--color-muted);
}

.state-panel--warning {
  background: rgba(250, 173, 20, 0.12);
  border-color: rgba(250, 173, 20, 0.35);
}

.state-panel--danger {
  background: rgba(245, 108, 108, 0.1);
  border-color: rgba(245, 108, 108, 0.3);
}

.state-panel__title {
  display: block;
}

.state-panel__description {
  margin: 6px 0 0;
  color: var(--color-muted-foreground);
}
</style>
