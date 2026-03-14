<template>
  <button class="button" :class="`button--${variant}`" :disabled="disabled">
    <slot />
  </button>
</template>

<script setup>
defineProps({
  disabled: {
    type: Boolean,
    default: false
  },
  variant: {
    type: String,
    default: "primary"
  }
});
</script>

<style scoped>
.button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 96px;
  height: 36px;
  padding: 0 14px;
  border: 1px solid transparent;
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: transform var(--duration-fast), background-color var(--duration-fast), border-color var(--duration-fast);
}

.button:hover:not(:disabled) {
  transform: translateY(-1px);
}

.button:disabled {
  cursor: not-allowed;
  opacity: 0.55;
}

.button--primary {
  background: var(--color-primary);
  color: var(--color-primary-foreground);
}

.button--secondary {
  background: var(--color-secondary);
  border-color: var(--color-border);
  color: var(--color-secondary-foreground);
}

.button--ghost {
  background: transparent;
  border-color: var(--color-border);
  color: var(--color-secondary-foreground);
}

.button--danger {
  background: var(--color-destructive);
  color: #fff;
}
</style>
