<template>
  <div class="page">
    <section>
      <h2 class="page-title">概览</h2>
    </section>

    <section class="page-grid">
      <BaseCard v-for="card in dashboardCards" :key="card.title" :title="card.title">
        <strong style="font-size: var(--font-size-3xl)">{{ card.value }}</strong>
      </BaseCard>
    </section>

    <section style="display: grid; gap: var(--space-4); margin-top: var(--space-6);">
      <BaseCard title="表单示例">
        <div style="display: grid; gap: var(--space-4); grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));">
          <BaseField label="标题" placeholder="页面标题" />
          <BaseField label="状态" type="select" :options="['草稿', '待发布', '已发布']" />
          <BaseField label="内容" type="textarea" placeholder="最终用户可见内容" />
        </div>
      </BaseCard>

      <BaseCard title="列表示例">
        <BaseTable :columns="columns" :rows="rows" />
      </BaseCard>
    </section>
  </div>
</template>

<script setup>
import BaseCard from "../components/ui/BaseCard.vue";
import BaseField from "../components/ui/BaseField.vue";
import BaseTable from "../components/ui/BaseTable.vue";
import { dashboardCards } from "../mock/navigation";

const columns = [
  { key: "page", label: "页面" },
  { key: "status", label: "状态" },
  { key: "owner", label: "来源" }
];

const rows = [
  { page: "概览", status: "可复用", owner: "模板骨架" },
  { page: "列表页", status: "待补充", owner: "PRD 页面定义" },
  { page: "详情页", status: "按需生成", owner: "渲染结果" }
];
</script>

<style scoped>
.page {
  display: grid;
  gap: var(--space-6);
}
</style>
