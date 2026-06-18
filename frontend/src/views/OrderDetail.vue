<template>
  <div class="page order-detail">
    <van-nav-bar title="订单详情" left-arrow @click="$router.back()" />
    
    <div v-if="loading" class="loading-state">
      <van-loading size="24" vertical>加载中...</van-loading>
    </div>
    
    <div v-else-if="!order" class="empty-state">
      <van-icon name="warning-o" size="48" color="#999" />
      <p>订单不存在或已删除</p>
      <van-button type="primary" round @click="$router.push('/profile')">返回我的页面</van-button>
    </div>
    
    <template v-else>
      <div class="order-status-card" :class="order.status">
        <van-icon :name="statusIcon" size="48" />
        <div class="status-text">{{ statusText }}</div>
        <div class="status-desc">{{ statusDesc }}</div>
      </div>

      <div class="order-info">
        <div class="info-row">
          <span class="info-label">订单编号</span>
          <span class="info-value">{{ order.id }}</span>
        </div>
        <div class="info-row">
          <span class="info-label">下单时间</span>
          <span class="info-value">{{ formatTime(order.created_at) }}</span>
        </div>
        <div class="info-row">
          <span class="info-label">订单状态</span>
          <span class="info-value status-badge" :class="order.status">{{ statusText }}</span>
        </div>
      </div>

      <div class="product-section">
        <div class="section-header">
          <h3>商品信息</h3>
        </div>
        <div class="product-list">
          <div v-for="item in order.items" :key="item.id" class="product-item" @click="$router.push('/product/' + item.product_id)">
            <img :src="getImageUrl(item.image)" :alt="item.title" />
            <div class="product-info">
              <h4>{{ item.title }}</h4>
              <p>{{ item.color || '' }}</p>
              <div class="product-meta">
                <span class="product-price">¥{{ item.price }}</span>
                <span class="product-quantity">x{{ item.quantity }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="address-section" v-if="address">
        <div class="section-header">
          <h3>收货地址</h3>
        </div>
        <div class="address-card">
          <div class="address-icon">
            <van-icon name="location-o" size="24" color="#e50914" />
          </div>
          <div class="address-info">
            <div class="address-user">
              <span>{{ address.name }}</span>
              <span>{{ address.phone }}</span>
            </div>
            <div class="address-detail">{{ address.province }}{{ address.city }}{{ address.district }}{{ address.detail }}</div>
          </div>
        </div>
      </div>

      <div class="price-section">
        <div class="price-row">
          <span>商品总价</span>
          <span>¥{{ order.total_amount }}</span>
        </div>
        <div class="price-row">
          <span>运费</span>
          <span>¥0</span>
        </div>
        <div class="price-row total">
          <span>实付金额</span>
          <span>¥{{ order.total_amount }}</span>
        </div>
      </div>

      <div class="footer-actions" v-if="order.status === 'pending' || order.status === 'paid'">
        <van-button v-if="order.status === 'pending'" type="primary" block @click="handlePay">去支付</van-button>
        <van-button v-else-if="order.status === 'paid'" type="warning" block @click="handleConfirm">确认收货</van-button>
      </div>
      
      <div class="footer-actions" v-if="order.status === 'received'">
        <van-button v-if="!allReviewed" type="primary" block @click="openReview(order.items[0])">去评价</van-button>
        <van-button v-else type="default" block plain>已全部评价</van-button>
      </div>
    </template>
    
    <van-popup v-model:show="showReview" position="bottom" :style="{ height: '70%' }">
      <div class="review-header">
        <h3>评价商品</h3>
        <van-icon name="cross" size="24" @click="showReview = false" />
      </div>
      <div class="review-content" v-if="currentProduct">
        <div class="review-product">
          <img :src="getImageUrl(currentProduct.image)" :alt="currentProduct.title" />
          <div class="review-product-info">
            <h4>{{ currentProduct.title }}</h4>
            <p>{{ currentProduct.color || '' }}</p>
          </div>
        </div>
        <div class="review-rating">
          <h4>评分</h4>
          <van-rate v-model="reviewRating" allow-half />
        </div>
        <div class="review-text">
          <h4>评价内容</h4>
          <van-field v-model="reviewContent" type="textarea" placeholder="请输入评价内容" :rows="4" />
        </div>
      </div>
      <div class="review-footer">
        <van-button type="primary" block @click="submitReview">提交评价</van-button>
      </div>
    </van-popup>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { showToast, showDialog } from 'vant';
import { useUserStore } from '../stores/userStore';
import { createReview } from '../api/reviews';
import { getImageUrl } from '../api/request';

const route = useRoute();
const router = useRouter();
const store = useUserStore();
const orderId = route.params.id as string;

const order = ref<any>(null);
const address = ref<any>(null);
const loading = ref(true);
const showReview = ref(false);
const currentProduct = ref<any>(null);
const reviewRating = ref(5);
const reviewContent = ref('');

const statusText = computed(() => {
  if (!order.value) return '';
  switch (order.value.status) {
    case 'pending': return '待支付';
    case 'paid': return '待收货';
    case 'received': return '已完成';
    default: return '未知状态';
  }
});

const allReviewed = computed(() => {
  if (!order.value || !order.value.items) return false;
  return order.value.items.length > 0 && order.value.items.every((it: any) => it.reviewed);
});

const statusIcon = computed(() => {
  if (!order.value) return 'store-o';
  switch (order.value.status) {
    case 'pending': return 'pay-circle-o';
    case 'paid': return 'truck-o';
    case 'received': return 'check-circle-o';
    default: return 'store-o';
  }
});

const statusDesc = computed(() => {
  if (!order.value) return '';
  switch (order.value.status) {
    case 'pending': return '请在24小时内完成支付';
    case 'paid': return '商家已发货，请等待收货';
    case 'received': return '感谢您的购买';
    default: return '';
  }
});

const formatTime = (time: string) => {
  if (!time) return '';
  const date = new Date(time);
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')} ${String(date.getHours()).padStart(2, '0')}:${String(date.getMinutes()).padStart(2, '0')}`;
};

const handlePay = async () => {
  try {
    const result = await store.payForOrder(Number(orderId));
    if (result) {
      showToast('支付成功');
      await loadOrder();
    } else {
      showToast('支付失败');
    }
  } catch (error) {
    showToast('支付失败');
  }
};

const handleConfirm = async () => {
  try {
    const result = await showDialog({
      title: '确认收货',
      message: '确认已收到商品？',
      showCancelButton: true,
    });
    if (result === 'confirm') {
      const success = await store.confirmOrder(Number(orderId));
      if (success) {
        showToast('已确认收货');
        await loadOrder();
      } else {
        showToast('操作失败');
      }
    }
  } catch (error) {
    // 用户取消
  }
};

const loadOrder = async () => {
  loading.value = true;
  try {
    await store.fetchOrders();
    await store.fetchAddresses();
    const foundOrder = store.orderList.find(o => o.id === Number(orderId));
    if (foundOrder) {
      order.value = foundOrder;
      address.value = store.addressList.find((a: any) => a.id === foundOrder.address_id) || store.addressList[0];
    } else {
      order.value = null;
    }
  } catch (error) {
    console.error('加载订单失败:', error);
    order.value = null;
  } finally {
    loading.value = false;
  }
};

const openReview = (product: any) => {
  currentProduct.value = product;
  reviewRating.value = 5;
  reviewContent.value = '';
  showReview.value = true;
};

const submitReview = async () => {
  if (!reviewContent.value.trim()) {
    showToast('请输入评价内容');
    return;
  }
  try {
    await createReview({
      order_id: Number(orderId),
      product_id: currentProduct.value.product_id,
      rating: reviewRating.value,
      content: reviewContent.value
    });
    showToast('评价成功');
    showReview.value = false;
    await loadOrder();
    if (window.history.length > 1) {
      window.dispatchEvent(new Event('orderReviewed'));
    }
  } catch (error) {
    showToast('评价失败');
  }
};

onMounted(async () => {
  await loadOrder();
});
</script>

<style scoped>
.order-detail {
  min-height: 100vh;
  background: #f5f6f7;
  padding-bottom: 120px;
}

.loading-state, .empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding-top: 120px;
  gap: 16px;
}

.empty-state p {
  font-size: 14px;
  color: #999;
}

.order-status-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 40px 20px;
  background: #fff;
  margin-bottom: 12px;
}

.order-status-card.pending {
  background: linear-gradient(135deg, #fff5f5 0%, #ffe4e6 100%);
}

.order-status-card.pending .status-text {
  color: #e50914;
}

.order-status-card.paid {
  background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
}

.order-status-card.paid .status-text {
  color: #f59e0b;
}

.order-status-card.received {
  background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
}

.order-status-card.received .status-text {
  color: #10b981;
}

.status-text {
  font-size: 20px;
  font-weight: 700;
  margin-top: 12px;
}

.status-desc {
  font-size: 14px;
  color: #6b7280;
  margin-top: 6px;
}

.order-info {
  background: #fff;
  padding: 16px;
  margin-bottom: 12px;
}

.info-row {
  display: flex;
  justify-content: space-between;
  padding: 10px 0;
  border-bottom: 1px solid #f3f4f6;
}

.info-row:last-child {
  border-bottom: none;
}

.info-label {
  font-size: 14px;
  color: #6b7280;
}

.info-value {
  font-size: 14px;
  color: #111;
}

.status-badge {
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 12px;
}

.status-badge.pending {
  color: #e50914;
  background: rgba(229, 9, 20, 0.08);
}

.status-badge.paid {
  color: #f59e0b;
  background: rgba(245, 158, 11, 0.08);
}

.status-badge.received {
  color: #10b981;
  background: rgba(16, 185, 129, 0.08);
}

.product-section, .address-section, .price-section {
  background: #fff;
  margin-bottom: 12px;
}

.section-header {
  padding: 16px;
  border-bottom: 1px solid #f3f4f6;
}

.section-header h3 {
  font-size: 16px;
  font-weight: 600;
  margin: 0;
}

.product-list {
  padding: 0 16px;
}

.product-item {
  display: flex;
  padding: 12px 0;
  border-bottom: 1px solid #f3f4f6;
}

.product-item:last-child {
  border-bottom: none;
}

.product-item img {
  width: 90px;
  height: 90px;
  object-fit: cover;
  border-radius: 8px;
}

.product-info {
  flex: 1;
  margin-left: 12px;
  display: flex;
  flex-direction: column;
}

.product-info h4 {
  font-size: 14px;
  font-weight: 600;
  margin: 0 0 6px;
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

.address-card {
  display: flex;
  padding: 16px;
}

.address-icon {
  width: 40px;
  height: 40px;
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

.address-user span:first-child {
  font-size: 16px;
  font-weight: 600;
}

.address-user span:last-child {
  font-size: 14px;
  color: #6b7280;
}

.address-detail {
  font-size: 14px;
  color: #374151;
  line-height: 1.5;
}

.price-section {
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

.footer-actions {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  display: flex;
  gap: 12px;
  padding: 12px 16px;
  background: #fff;
  box-shadow: 0 -2px 10px rgba(0, 0, 0, 0.05);
}

.footer-actions .van-button {
  flex: 1;
}

.review-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  border-bottom: 1px solid #f3f4f6;
}

.review-header h3 {
  font-size: 16px;
  font-weight: 600;
  margin: 0;
}

.review-content {
  padding: 16px;
}

.review-product {
  display: flex;
  margin-bottom: 20px;
}

.review-product img {
  width: 80px;
  height: 80px;
  object-fit: cover;
  border-radius: 8px;
}

.review-product-info {
  flex: 1;
  margin-left: 12px;
  display: flex;
  flex-direction: column;
}

.review-product-info h4 {
  font-size: 14px;
  font-weight: 600;
  margin: 0 0 8px;
}

.review-product-info p {
  font-size: 12px;
  color: #9ca3af;
  margin: 0;
}

.review-rating, .review-text {
  margin-bottom: 20px;
}

.review-rating h4, .review-text h4 {
  font-size: 14px;
  font-weight: 600;
  margin: 0 0 12px;
}

.review-footer {
  padding: 12px 16px;
  border-top: 1px solid #f3f4f6;
}
</style>