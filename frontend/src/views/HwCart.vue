<template>
  <div class="page hw-cart">
    <header class="cart-header">
      <van-nav-bar title="购物车" left-text="返回" left-arrow @click-left="$router.back()" />
    </header>

    <div v-if="store.cartList.length === 0" class="empty-cart">
      <div class="empty-icon">
        <van-icon name="shopping-cart-o" size="80" color="#ccc" />
      </div>
      <p class="empty-text">购物车是空的</p>
      <van-button type="primary" round size="large" @click="$router.push('/')">去逛逛</van-button>
    </div>

    <div v-else class="cart-content">
      <div class="cart-list">
        <div v-for="item in store.cartList" :key="item.id" class="cart-item">
          <van-checkbox v-model="item.selected" shape="square" @change="store.selectCartItem(item.id)" />
          <div class="item-image" @click="$router.push(`/product/${item.product_id}`)">
            <img :src="getImageUrl(item.image)" :alt="item.title" />
          </div>
          <div class="item-info">
            <h3 @click="$router.push(`/product/${item.product_id}`)">{{ item.title }}</h3>
            <div class="item-color">颜色：{{ item.color || '-' }}</div>
            <div class="item-meta">
              <span class="price">¥{{ item.price }}</span>
              <div class="quantity-control">
                <van-stepper v-model="item.quantity" :min="1" @change="(val) => store.changeCartQuantity(item.id, val)" />
              </div>
            </div>
          </div>
          <van-icon name="delete-o" size="20" color="#999" class="delete-btn" @click="handleRemove(item.id)" />
        </div>
      </div>

      <div class="cart-toolbar">
        <van-checkbox v-model="isAllSelected" shape="square" @change="store.selectAllCartItems(isAllSelected)" />
        <span class="select-text">全选</span>
        <div class="toolbar-right">
          <div class="total-section">
            <span class="total-label">合计：</span>
            <span class="total-price">¥{{ store.cartTotal.price }}</span>
          </div>
          <van-button type="primary" round size="large" :disabled="store.cartTotal.count === 0" @click="handleCheckout">
            结算({{ store.cartTotal.count }})
          </van-button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { showDialog, showToast } from 'vant';
import { useUserStore } from '../stores/userStore';
import { getImageUrl } from '../api/request';

const router = useRouter();
const store = useUserStore();

onMounted(async () => {
  await store.fetchCart();
});

const isAllSelected = computed({
  get: () => store.cartList.length > 0 && store.cartList.every(item => item.selected),
  set: (val) => store.selectAllCartItems(val),
});

const handleRemove = (id: number) => {
  showDialog({
    title: '删除商品',
    message: '确定要删除该商品吗？',
  }).then(() => {
    store.removeCartItem(id);
    showToast('已删除');
  });
};

const handleCheckout = () => {
  if (store.cartTotal.count === 0) return;
  router.push('/checkout');
};
</script>

<style scoped>
.hw-cart {
  min-height: 100vh;
  background: #f5f6f7;
}

.cart-header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 100;
}

.empty-cart {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding-top: 120px;
  gap: 16px;
}

.empty-icon {
  margin-bottom: 16px;
}

.empty-text {
  font-size: 16px;
  color: #9ca3af;
}

.cart-content {
  padding-top: 46px;
}

.cart-list {
  padding: 12px;
}

.cart-item {
  display: flex;
  align-items: center;
  gap: 12px;
  background: #fff;
  border-radius: 12px;
  padding: 14px;
  margin-bottom: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
}

.item-image {
  width: 100px;
  height: 100px;
  flex-shrink: 0;
}

.item-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 8px;
}

.item-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.item-info h3 {
  font-size: 15px;
  font-weight: 600;
  margin: 0;
  color: #111;
}

.item-color {
  font-size: 12px;
  color: #6b7280;
}

.item-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: auto;
}

.price {
  font-size: 18px;
  font-weight: 700;
  color: #e50914;
}

.delete-btn {
  padding: 10px;
}

.cart-toolbar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  display: flex;
  align-items: center;
  padding: 12px 16px;
  background: #fff;
  box-shadow: 0 -2px 10px rgba(0, 0, 0, 0.05);
  padding-bottom: calc(12px + constant(safe-area-inset-bottom));
  padding-bottom: calc(12px + env(safe-area-inset-bottom));
}

.select-text {
  font-size: 14px;
  color: #374151;
  margin-left: 8px;
}

.toolbar-right {
  flex: 1;
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 16px;
}

.total-section {
  display: flex;
  align-items: baseline;
}

.total-label {
  font-size: 14px;
  color: #374151;
}

.total-price {
  font-size: 20px;
  font-weight: 700;
  color: #e50914;
}
</style>
