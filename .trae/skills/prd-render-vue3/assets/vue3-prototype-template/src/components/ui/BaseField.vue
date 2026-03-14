<template>
  <label class="field">
    <span class="field__label-row">
      <span class="field__label">{{ label }}</span>
      <span v-if="help" class="field__help" :aria-label="help" tabindex="0">i</span>
    </span>
    <textarea v-if="type === 'textarea'" class="field__control field__control--textarea" :placeholder="placeholder" />
    <select v-else-if="type === 'select'" v-model="selectedValue" class="field__control">
      <option v-for="option in normalizedOptions" :key="option.value" :value="option.value">
        {{ option.label }}
      </option>
    </select>
    <input v-else class="field__control" :type="type" :placeholder="placeholder" />
    <span v-if="hint" class="field__hint">{{ hint }}</span>
  </label>
</template>

<script setup>
import { computed, ref, watch } from "vue";

const props = defineProps({
  help: {
    type: String,
    default: ""
  },
  hint: {
    type: String,
    default: ""
  },
  label: {
    type: String,
    required: true
  },
  options: {
    type: Array,
    default: () => []
  },
  placeholder: {
    type: String,
    default: ""
  },
  type: {
    type: String,
    default: "text"
  }
});

const normalizedOptions = computed(() => {
  if (props.options.length > 0) {
    return props.options.map((option) =>
      typeof option === "string" ? { label: option, value: option } : option
    );
  }

  const inlineOptions = props.placeholder
    .split("/")
    .map((item) => item.trim())
    .filter(Boolean);

  if (inlineOptions.length > 0) {
    return inlineOptions.map((option) => ({ label: option, value: option }));
  }

  return [{ label: props.placeholder || "请选择", value: props.placeholder || "" }];
});

const selectedValue = ref(normalizedOptions.value[0]?.value ?? "");

watch(
  normalizedOptions,
  (value) => {
    selectedValue.value = value[0]?.value ?? "";
  },
  { immediate: true }
);
</script>

<style scoped>
.field {
  display: grid;
  gap: var(--space-2);
}

.field__label-row {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.field__label {
  font-size: var(--font-size-sm);
  font-weight: 600;
}

.field__help {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 16px;
  height: 16px;
  border-radius: 999px;
  background: rgba(18, 29, 41, 0.08);
  color: var(--color-muted-foreground);
  cursor: help;
  font-size: 11px;
  font-weight: 700;
}

.field__help:hover::after,
.field__help:focus-visible::after {
  content: attr(aria-label);
  position: absolute;
  max-width: 280px;
  margin-top: 72px;
  padding: 8px 10px;
  border-radius: var(--radius-sm);
  background: #121d29;
  color: #fff;
  font-size: var(--font-size-sm);
  line-height: 1.5;
  box-shadow: var(--shadow-md);
  z-index: 10;
}

.field__control {
  width: 100%;
  min-height: 40px;
  padding: 0 12px;
  border: 1px solid var(--color-input);
  border-radius: var(--radius-sm);
  background: #fff;
}

.field__control:focus {
  border-color: var(--color-primary);
  outline: 2px solid rgba(255, 203, 51, 0.25);
}

.field__control--textarea {
  min-height: 96px;
  padding: 12px;
  resize: vertical;
}

.field__hint {
  color: var(--color-muted-foreground);
  font-size: var(--font-size-sm);
}
</style>
