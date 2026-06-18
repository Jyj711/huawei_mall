<script setup lang="ts">
import { RouterView, useRouter } from 'vue-router';
import { ref, watch, onMounted } from 'vue';
import { useUserStore } from './stores/userStore';

const router = useRouter();
const store = useUserStore();
const tabs = ['/', '/category', '/find', '/cart', '/profile'];
const active = ref(0);

onMounted(() => {
  store.initUser();
});

watch(
  () => router.currentRoute.value.path,
  (path) => {
    const index = tabs.indexOf(path);
    active.value = index >= 0 ? index : active.value;
  },
  { immediate: true }
);

const isDetailPage = ref(false);

watch(
  () => router.currentRoute.value.path,
  (path) => {
    isDetailPage.value = path.startsWith('/product/') || path.startsWith('/login') || path.startsWith('/register') || path.startsWith('/checkout') || path.startsWith('/order/');
  },
  { immediate: true }
);
</script>

<template>
  <div id="app">
    <RouterView v-slot="{ Component }">
      <transition name="page" mode="out-in">
        <component :is="Component" />
      </transition>
    </RouterView>
    <van-tabbar route fixed v-if="!isDetailPage" active-color="#e50914" inactive-color="#374151">
      <van-tabbar-item to="/" icon="home-o">首页</van-tabbar-item>
      <van-tabbar-item to="/category" icon="apps-o">分类</van-tabbar-item>
      <van-tabbar-item to="/find" icon="search">发现</van-tabbar-item>
      <van-tabbar-item to="/cart" icon="shopping-cart-o">购物车</van-tabbar-item>
      <van-tabbar-item to="/profile" icon="user-o">我的</van-tabbar-item>
    </van-tabbar>
  </div>
</template>

<style scoped>
#app {
  min-height: 100vh;
  padding-bottom: 58px;
}

.page-enter-active,
.page-leave-active {
  transition: all 0.3s ease;
}

.page-enter-from {
  opacity: 0;
  transform: translateX(20px);
}

.page-leave-to {
  opacity: 0;
  transform: translateX(-20px);
}
</style>
