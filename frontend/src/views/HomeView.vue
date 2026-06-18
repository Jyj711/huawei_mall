<template>
  <div class="home-page">
    <h2>分类列表</h2>
    <div v-if="loading">加载中...</div>
    <div v-if="error" class="error">{{ error }}</div>
    <ul v-if="categories.length">
      <li v-for="category in categories" :key="category.id">
        <router-link :to="`/category/${category.id}`">{{ category.name }}</router-link>
      </li>
    </ul>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue';
import { useCategoryStore } from '../stores/category';

const categoryStore = useCategoryStore();
const { categories, loading, error } = categoryStore;

onMounted(() => {
  if (!categoryStore.categories.length) {
    categoryStore.fetchCategories();
  }
});
</script>

<style scoped>
.home-page {
  background: #fff;
  padding: 16px;
  border-radius: 12px;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.06);
}

ul {
  list-style: none;
  padding: 0;
}

li {
  margin: 12px 0;
}

.error {
  color: #d93025;
}
</style>
