<template>
  <div class="page product-detail">
    <nav class="detail-header">
      <van-nav-bar
        title="商品详情"
        left-text="返回"
        left-arrow
        @click-left="goBack"
      />
    </nav>

    <div v-if="product" class="detail-content">
      <div class="product-images">
        <van-swipe :autoplay="3000" indicator-color="rgba(255,255,255,0.5)" indicator-active-color="#e50914">
          <van-swipe-item v-for="i in 4" :key="i">
            <img :src="getImageUrl(product.image)" :alt="product.title" />
          </van-swipe-item>
        </van-swipe>
      </div>

      <div class="product-info">
        <div class="price-section">
          <div class="current-price">¥{{ product.price }}</div>
          <div v-if="product.originalPrice" class="original-price">¥{{ product.originalPrice }}</div>
          <div v-if="product.originalPrice" class="discount-tag">限时优惠</div>
        </div>
        <h1 class="product-title">{{ product.title }}</h1>
        <p class="product-subtitle">{{ product.subtitle }}</p>
        <div class="product-tags">
          <span v-for="tag in product.tags" :key="tag" class="tag">{{ tag }}</span>
        </div>
        <div class="product-meta">
          <span>月销 {{ formatSales(product.sales) }}</span>
          <span>好评率 {{ product.rating }}分</span>
          <span>库存 {{ product.stock }}件</span>
        </div>
      </div>

      <div class="product-options">
        <div class="option-item">
          <span class="option-label">颜色</span>
          <div class="option-values">
            <span
              v-for="color in product.colors"
              :key="color"
              :class="['option-value', { active: selectedColor === color }]"
              @click="selectedColor = color"
            >{{ color }}</span>
          </div>
        </div>
        <div class="option-item">
          <span class="option-label">数量</span>
          <van-stepper v-model="quantity" :min="1" :max="product.stock" />
        </div>
      </div>

      <div class="product-description">
        <div class="section-title">商品描述</div>
        <p>{{ product.description }}</p>
      </div>

      <div class="product-specs">
        <div class="section-title">规格参数</div>
        <div class="specs-table">
          <div v-for="spec in product.specs" :key="spec.label" class="spec-row">
            <span class="spec-label">{{ spec.label }}</span>
            <span class="spec-value">{{ spec.value }}</span>
          </div>
        </div>
      </div>

      <div class="product-service">
        <div class="section-title">服务保障</div>
        <div class="service-list">
          <div class="service-item">
            <van-icon name="shield" size="20" color="#e50914" />
            <span>正品保障</span>
          </div>
          <div class="service-item">
            <van-icon name="clock" size="20" color="#e50914" />
            <span>7天无理由退换</span>
          </div>
          <div class="service-item">
            <van-icon name="truck" size="20" color="#e50914" />
            <span>顺丰包邮</span>
          </div>
          <div class="service-item">
            <van-icon name="gift" size="20" color="#e50914" />
            <span>官方保修</span>
          </div>
        </div>
      </div>
    </div>

    <div v-else class="empty-state">
      <van-icon name="search" size="48" color="#ccc" />
      <p>商品不存在</p>
      <van-button type="primary" @click="goBack">返回首页</van-button>
    </div>

    <div class="bottom-bar">
      <div class="bar-left">
        <div class="bar-item" @click="$router.push('/profile')">
          <van-icon name="user-o" size="24" />
          <span>客服</span>
        </div>
        <div class="bar-item" @click="toggleFavorite">
          <van-icon :name="isFavorited ? 'star' : 'star-o'" size="24" :color="isFavorited ? '#e50914' : ''" />
          <span>收藏</span>
        </div>
        <div class="bar-item" @click="$router.push('/cart')">
          <van-icon name="shopping-cart-o" size="24" />
          <span>购物车</span>
          <van-badge v-if="store.cartTotal.count > 0" :content="store.cartTotal.count" />
        </div>
      </div>
      <div class="bar-right">
        <van-button type="warning" @click="addCart">加入购物车</van-button>
        <van-button type="primary" @click="buyNow">立即购买</van-button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { showToast } from 'vant';
import { getProductById } from '../api/products';
import { getImageUrl } from '../api/request';
import { useUserStore } from '../stores/userStore';

const route = useRoute();
const router = useRouter();
const store = useUserStore();
const product = ref<any>(null);
const selectedColor = ref('');
const quantity = ref(1);
const isFavorited = ref(false);

onMounted(async () => {
  const id = Number(route.params.id);
  const result = await getProductById(id);
  if (result.success) {
    product.value = result.data;
    if (product.value.colors && product.value.colors.length > 0) {
      selectedColor.value = product.value.colors[0];
    }
    if (product.value) {
      isFavorited.value = store.checkFavorite(product.value.id);
    }
  } else {
    showToast('商品不存在');
  }
});

const formatSales = (sales: number) => {
  if (sales >= 10000) {
    return (sales / 10000).toFixed(1) + '万';
  }
  return sales.toString();
};

const goBack = () => {
  router.back();
};

const addCart = () => {
  if (!product.value) return;
  store.addProductToCart(product.value.id, quantity.value);
  showToast('已加入购物车');
};

const buyNow = () => {
  addCart();
  router.push('/cart');
};

const toggleFavorite = () => {
  if (!product.value) return;
  if (isFavorited.value) {
    store.removeFavoriteItem(product.value.id);
    isFavorited.value = false;
    showToast('已取消收藏');
  } else {
    store.addFavoriteItem(product.value.id);
    isFavorited.value = true;
    showToast('已添加收藏');
  }
};
</script>

<style scoped>
.product-detail {
  min-height: 100vh;
  background: #f5f6f7;
}

.detail-header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 100;
}

.detail-content {
  padding-top: 46px;
}

.product-images {
  background: #fff;
}

.product-images img {
  width: 100%;
  height: 400px;
  object-fit: cover;
}

.product-info {
  background: #fff;
  padding: 16px;
  margin-bottom: 12px;
}

.price-section {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}

.current-price {
  font-size: 28px;
  font-weight: 700;
  color: #e50914;
}

.original-price {
  font-size: 14px;
  color: #999;
  text-decoration: line-through;
}

.discount-tag {
  font-size: 12px;
  color: #fff;
  background: #e50914;
  padding: 2px 8px;
  border-radius: 4px;
}

.product-title {
  font-size: 18px;
  font-weight: 600;
  margin: 0 0 8px;
  color: #111;
}

.product-subtitle {
  font-size: 14px;
  color: #6b7280;
  margin: 0 0 12px;
}

.product-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 12px;
}

.tag {
  font-size: 12px;
  color: #e50914;
  background: rgba(229, 9, 20, 0.08);
  padding: 4px 10px;
  border-radius: 4px;
}

.product-meta {
  display: flex;
  gap: 16px;
  font-size: 13px;
  color: #9ca3af;
}

.product-options {
  background: #fff;
  padding: 16px;
  margin-bottom: 12px;
}

.option-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid #f3f4f6;
}

.option-item:last-child {
  border-bottom: none;
}

.option-label {
  font-size: 14px;
  color: #111;
}

.option-values {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.option-value {
  font-size: 13px;
  color: #111;
  background: #f5f6f7;
  padding: 8px 14px;
  border-radius: 8px;
  border: 2px solid transparent;
  transition: all 0.2s;
}

.option-value.active {
  border-color: #e50914;
  color: #e50914;
  background: rgba(229, 9, 20, 0.05);
}

.product-description,
.product-specs,
.product-service {
  background: #fff;
  padding: 16px;
  margin-bottom: 12px;
}

.section-title {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 12px;
  color: #111;
}

.product-description p {
  font-size: 14px;
  color: #4b5563;
  line-height: 1.8;
  margin: 0;
}

.specs-table {
  display: flex;
  flex-direction: column;
}

.spec-row {
  display: flex;
  padding: 10px 0;
  border-bottom: 1px solid #f3f4f6;
}

.spec-row:last-child {
  border-bottom: none;
}

.spec-label {
  width: 100px;
  font-size: 14px;
  color: #9ca3af;
  flex-shrink: 0;
}

.spec-value {
  font-size: 14px;
  color: #111;
  flex: 1;
}

.service-list {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}

.service-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  color: #4b5563;
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding-top: 100px;
  gap: 16px;
}

.empty-state p {
  color: #9ca3af;
}

.bottom-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  display: flex;
  align-items: center;
  padding: 10px 16px;
  background: #fff;
  box-shadow: 0 -2px 10px rgba(0, 0, 0, 0.05);
  padding-bottom: calc(10px + constant(safe-area-inset-bottom));
  padding-bottom: calc(10px + env(safe-area-inset-bottom));
}

.bar-left {
  display: flex;
  gap: 24px;
}

.bar-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  font-size: 12px;
  color: #6b7280;
}

.bar-right {
  flex: 1;
  display: flex;
  gap: 10px;
  margin-left: 24px;
}

.bar-right button {
  flex: 1;
  height: 44px;
}
</style>
