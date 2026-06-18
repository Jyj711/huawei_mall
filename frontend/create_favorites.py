﻿﻿﻿﻿﻿with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\views\Favorites.vue", "w", encoding="utf-8") as f:
    content = """<template>
  <div class="page favorites">
    <van-nav-bar title="Favorites" left-arrow @click="$router.back()" />
    <div v-if="store.favoriteList.length === 0" class="empty-state">
      <van-icon name="star-o" size="80" color="#ccc" />
      <p>No favorites</p>
      <van-button type="primary" round size="large" @click="goHome">Go</van-button>
    </div>
    <div v-else class="favorite-list">
      <div v-for="item in store.favoriteList" :key="item.id" class="favorite-item" @click="goProduct(item.productId)">
        <img :src="item.image" :alt="item.title" />
        <div class="item-info">
          <h3>{{ item.title }}</h3>
          <div class="item-price">{{ item.price }}</div>
        </div>
        <van-icon name="delete-o" size="20" color="#999" class="delete-btn" @click.stop="handleRemove(item.productId)" />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from "vue-router";
import { showDialog, showToast } from "vant";
import { useUserStore } from "../stores/userStore";

const router = useRouter();
const store = useUserStore();

const goHome = () => { router.push("/"); };
const goProduct = (id: number) => { router.push("/product/" + id); };

const handleRemove = (productId: number) => {
  showDialog({ title: "Remove", message: "Confirm?" }).then(() => {
    store.removeFavoriteItem(productId);
    showToast("Removed");
  });
};
</script>

<style scoped>
.favorites { min-height: 100vh; background: #f5f6f7; }
.empty-state { display: flex; flex-direction: column; align-items: center; padding-top: 120px; }
.favorite-list { padding: 12px; }
.favorite-item { display: flex; align-items: center; gap: 12px; background: #fff; border-radius: 12px; padding: 14px; margin-bottom: 12px; }
.favorite-item img { width: 100px; height: 100px; object-fit: cover; border-radius: 8px; }
.item-info { flex: 1; display: flex; flex-direction: column; gap: 8px; }
.item-info h3 { font-size: 15px; font-weight: 600; margin: 0; }
.item-price { font-size: 18px; font-weight: 700; color: #e50914; }
.delete-btn { padding: 10px; }
</style>"""
    f.write(content)
print("Done")
