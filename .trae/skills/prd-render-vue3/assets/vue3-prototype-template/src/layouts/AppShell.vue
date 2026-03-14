<template>
  <div class="shell">
    <aside class="shell__sidebar">
      <div class="shell__masthead" aria-hidden="true">
        <div class="shell__brand-mark"></div>
      </div>

      <nav class="shell__nav">
        <RouterLink
          v-for="item in navigationItems"
          :key="item.key"
          :to="item.to"
          class="shell__link"
          active-class="shell__link--active"
        >
          {{ item.label }}
        </RouterLink>
      </nav>
    </aside>

    <div class="shell__main">
      <main class="shell__content">
        <slot />
      </main>
    </div>
  </div>
</template>

<script setup>
import { RouterLink } from "vue-router";
import { navigationItems } from "../mock/navigation";
</script>

<style scoped>
.shell {
  display: grid;
  grid-template-columns: 240px minmax(0, 1fr);
  min-height: 100vh;
}

.shell__sidebar {
  display: flex;
  flex-direction: column;
  gap: var(--space-6);
  padding: var(--space-6);
  background: var(--color-menu-bg);
  color: #fff;
}

.shell__masthead {
  display: flex;
  align-items: center;
  min-height: 52px;
}

.shell__brand-mark {
  width: 40px;
  height: 40px;
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.18);
  background:
    linear-gradient(135deg, rgba(255, 203, 51, 0.28), rgba(255, 203, 51, 0.06)),
    rgba(255, 255, 255, 0.04);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.12);
}

.shell__nav {
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
}

.shell__link {
  padding: 10px 12px;
  border-radius: var(--radius-md);
  color: rgba(255, 255, 255, 0.8);
  transition: background-color var(--duration-fast), color var(--duration-fast);
}

.shell__link:hover,
.shell__link--active {
  background: rgba(255, 203, 51, 0.12);
  color: var(--color-menu-text);
}

.shell__main {
  min-width: 0;
}

.shell__content {
  padding: var(--space-6);
}

@media (max-width: 960px) {
  .shell {
    grid-template-columns: 1fr;
  }

  .shell__sidebar {
    gap: var(--space-3);
  }

  .shell__nav {
    flex-direction: row;
    flex-wrap: wrap;
  }
}
</style>
