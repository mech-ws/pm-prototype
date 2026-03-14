<template>
  <div class="table">
    <div class="table__row table__row--header">
      <div v-for="column in columns" :key="column.key" class="table__cell">
        {{ column.label }}
      </div>
    </div>
    <div v-for="(row, rowIndex) in rows" :key="rowIndex" class="table__row">
      <div v-for="column in columns" :key="column.key" class="table__cell">
        {{ row[column.key] }}
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  columns: {
    type: Array,
    required: true
  },
  rows: {
    type: Array,
    required: true
  }
});
</script>

<style scoped>
.table {
  overflow: hidden;
  border: 1px solid var(--color-table-border);
  border-radius: var(--radius-md);
}

.table__row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
  background: var(--color-table-row, #fff);
}

.table__row + .table__row {
  border-top: 1px solid var(--color-table-border);
}

.table__row--header {
  background: var(--color-table-header);
  font-weight: 600;
}

.table__cell {
  padding: 12px;
  color: var(--color-table-text, var(--color-foreground));
}
</style>
