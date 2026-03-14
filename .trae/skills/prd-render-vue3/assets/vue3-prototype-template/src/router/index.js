import { createRouter, createWebHashHistory } from "vue-router";
import OverviewPage from "../pages/OverviewPage.vue";

const routes = [
  {
    path: "/",
    name: "overview",
    component: OverviewPage,
    meta: {
      title: "概览"
    }
  }
];

const router = createRouter({
  history: createWebHashHistory(),
  routes
});

router.afterEach((to) => {
  if (to.meta?.title) {
    document.title = to.meta.title;
  }
});

export default router;
