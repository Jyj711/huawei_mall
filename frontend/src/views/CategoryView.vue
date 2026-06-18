<template>
  <div class="category-page">
    <button @click="goBack">返回</button>
    <div v-if="loading">加载中...</div>
    <div v-if="error" class="error">{{ error }}</div>
    <div v-if="category">
      <h2>{{ category.name }}</h2>
      <p>{{ category.description }}</p>
      <h3>商品</h3>
      <ul>
        <li v-for="item in category.items" :key="item.id">
          <strong>{{ item.name }}</strong> - ¥{{ item.price }}
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup lang="ts">
import { watchEffect } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { useCategoryStore } from '../stores/category';

const route = useRoute();
const router = useRouter();
const categoryStore = useCategoryStore();

const categoryId = Number(route.params.id || 0);

watchEffect(() => {
  if (categoryId) {
    categoryStore.fetchCategory(categoryId);
  }
});

function goBack() {
  router.push('/');
}

const { activeCategory: category, loading, error } = categoryStore;
</script>

<style scoped>
.category-page {
  background: #fff;
  padding: 16px;
  border-radius: 12px;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.06);
}

button {
  margin-bottom: 16px;
  padding: 8px 16px;
  border: none;
  border-radius: 6px;
  background: #007ac0;
  color: #fff;
  cursor: pointer;
}

.error {
  color: #d93025;
}
</style>
