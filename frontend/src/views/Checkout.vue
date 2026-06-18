<template>
  <div class="page checkout">
    <van-nav-bar title="确认订单" left-text="返回" left-arrow @click-left="$router.back()" />

    <div class="checkout-content">
      <div class="address-section" @click="$router.push('/address')">
        <div class="address-icon">
          <van-icon name="location-o" size="28" color="#e50914" />
        </div>
        <div class="address-info" v-if="currentAddress">
          <div class="address-user">
            <span class="user-name">{{ currentAddress.name }}</span>
            <span class="user-phone">{{ currentAddress.phone }}</span>
          </div>
          <div class="address-detail">{{ currentAddress.province }}{{ currentAddress.city }}{{ currentAddress.district }}{{ currentAddress.detail }}</div>
        </div>
        <div class="address-info" v-else>
          <div class="no-address">请添加收货地址</div>
        </div>
        <van-icon name="arrow" size="16" color="#999" />
      </div>

      <div class="product-section">
        <div class="section-header">
          <span>商品清单</span>
          <span>共{{ selectedItems.length }}件</span>
        </div>
        <div class="product-list">
          <div v-for="item in selectedItems" :key="item.id" class="product-item">
            <img :src="getImageUrl(item.image)" :alt="item.title" />
            <div class="product-info">
              <h4>{{ item.title }}</h4>
              <p>{{ item.color }}</p>
              <div class="product-meta">
                <span class="product-price">¥{{ item.price }}</span>
                <span class="product-quantity">x{{ item.quantity }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="coupon-section" @click="$router.push('/coupons')">
        <span class="coupon-label">优惠券</span>
        <div class="coupon-value">
          <span v-if="selectedCoupon">-¥{{ selectedCoupon.discount }}</span>
          <span v-else>暂无可用优惠券</span>
          <van-icon name="arrow" size="16" color="#999" />
        </div>
      </div>

      <div class="remark-section">
        <span class="remark-label">订单备注</span>
        <input type="text" v-model="remark" placeholder="选填，可告诉商家您的特殊需求" />
      </div>

      <div class="price-section">
        <div class="price-row">
          <span>商品总价</span>
          <span>¥{{ totalPrice }}</span>
        </div>
        <div class="price-row">
          <span>运费</span>
          <span>¥0</span>
        </div>
        <div class="price-row" v-if="selectedCoupon">
          <span>优惠券</span>
          <span class="discount">-¥{{ selectedCoupon.discount }}</span>
        </div>
        <div class="price-row total">
          <span>实付金额</span>
          <span>¥{{ finalPrice }}</span>
        </div>
      </div>
    </div>

    <div class="footer-bar">
      <div class="footer-left">
        <span class="total-label">合计：</span>
        <span class="total-price">¥{{ finalPrice }}</span>
      </div>
      <van-button type="primary" size="large" :disabled="!currentAddress || selectedItems.length === 0" @click="submitOrder">提交订单</van-button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { showToast } from 'vant';
import { useUserStore } from '../stores/userStore';
import { getImageUrl } from '../api/request';
import type { OrderItem, Coupon } from '../data/orders';

const router = useRouter();
const store = useUserStore();
const remark = ref('');
const selectedCoupon = ref<any | null>(null);

onMounted(async () => {
  await store.fetchAddresses();
  await store.fetchCart();
});

const selectedItems = computed(() => {
  return store.cartList.filter(item => item.selected);
});

const currentAddress = computed(() => {
  return store.addressList.find(a => a.is_default) || store.addressList[0];
});

const totalPrice = computed(() => {
  return selectedItems.value.reduce((sum, item) => sum + item.price * item.quantity, 0);
});

const finalPrice = computed(() => {
  let price = totalPrice.value;
  if (selectedCoupon.value) {
    price -= selectedCoupon.value.discount;
  }
  return Math.max(0, price);
});

const submitOrder = async () => {
  if (!currentAddress.value) {
    showToast('请先添加收货地址');
    return;
  }
  if (selectedItems.value.length === 0) {
    showToast('请选择商品');
    return;
  }

  const items = selectedItems.value.map(item => ({
    product_id: item.product_id,
    quantity: item.quantity
  }));

  const orderId = await store.submitOrder(currentAddress.value.id, items);
  
  if (orderId) {
    showToast('下单成功');
    router.push(`/order/${orderId}`);
  } else {
    showToast('下单失败');
  }
};
</script>

<style scoped>
.checkout {
  min-height: 100vh;
  background: #f5f6f7;
  padding-bottom: 80px;
}

.checkout-content {
  padding: 12px;
}

.address-section {
  display: flex;
  align-items: center;
  background: #fff;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;
}

.address-icon {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  background: #fef2f2;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 12px;
}

.address-info {
  flex: 1;
}

.address-user {
  display: flex;
  gap: 16px;
  margin-bottom: 6px;
}

.user-name {
  font-size: 16px;
  font-weight: 600;
}

.user-phone {
  font-size: 14px;
  color: #6b7280;
}

.address-detail {
  font-size: 14px;
  color: #374151;
  line-height: 1.5;
}

.no-address {
  font-size: 14px;
  color: #9ca3af;
}

.product-section {
  background: #fff;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 12px;
  font-size: 15px;
  font-weight: 600;
}

.section-header span:last-child {
  font-weight: normal;
  color: #6b7280;
}

.product-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.product-item {
  display: flex;
  gap: 12px;
}

.product-item img {
  width: 80px;
  height: 80px;
  object-fit: cover;
  border-radius: 8px;
}

.product-info {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.product-info h4 {
  font-size: 14px;
  font-weight: 600;
  margin: 0 0 4px;
  color: #111;
}

.product-info p {
  font-size: 12px;
  color: #9ca3af;
  margin: 0 0 8px;
}

.product-meta {
  display: flex;
  justify-content: space-between;
  margin-top: auto;
}

.product-price {
  font-size: 15px;
  font-weight: 700;
  color: #e50914;
}

.product-quantity {
  font-size: 12px;
  color: #9ca3af;
}

.coupon-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #fff;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;
}

.coupon-label {
  font-size: 15px;
  color: #374151;
}

.coupon-value {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  color: #e50914;
}

.remark-section {
  display: flex;
  align-items: center;
  background: #fff;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;
}

.remark-label {
  font-size: 15px;
  color: #374151;
  margin-right: 12px;
}

.remark-section input {
  flex: 1;
  border: none;
  outline: none;
  font-size: 14px;
  color: #374151;
}

.price-section {
  background: #fff;
  border-radius: 12px;
  padding: 16px;
}

.price-row {
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  font-size: 14px;
}

.price-row.total {
  font-size: 16px;
  font-weight: 700;
  padding-top: 12px;
  margin-top: 8px;
  border-top: 1px dashed #f3f4f6;
}

.price-row.total span:last-child {
  color: #e50914;
}

.discount {
  color: #e50914;
}

.footer-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 16px;
  background: #fff;
  box-shadow: 0 -2px 10px rgba(0, 0, 0, 0.05);
  padding-bottom: calc(12px + constant(safe-area-inset-bottom));
  padding-bottom: calc(12px + env(safe-area-inset-bottom));
}

.footer-left {
  display: flex;
  align-items: baseline;
}

.footer-left .total-label {
  font-size: 14px;
  color: #374151;
}

.footer-left .total-price {
  font-size: 22px;
  font-weight: 700;
  color: #e50914;
}

.footer-bar .van-button {
  width: 160px;
}
</style>
