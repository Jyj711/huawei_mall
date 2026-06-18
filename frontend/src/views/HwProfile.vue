<template>
  <div class="page hw-profile">
    <div class="profile-header">
      <div class="header-bg"></div>
      <div class="user-info" v-if="store.currentUser">
        <div class="avatar">
          <van-icon name="user" size="40" color="#fff" />
        </div>
        <div class="user-detail">
          <h2>{{ store.currentUser.username }}</h2>
          <p>欢迎回来，开启你的智能生活</p>
        </div>
        <van-icon name="settings-o" size="24" color="#fff" class="settings-icon" @click="$router.push('/settings')" />
      </div>
      <div class="user-info" v-else>
        <div class="avatar" @click="$router.push('/login')">
          <van-icon name="user" size="40" color="#fff" />
        </div>
        <div class="user-detail">
          <h2>登录/注册</h2>
          <p>登录后享受更多权益</p>
        </div>
        <van-button type="primary" size="small" round plain @click="$router.push('/login')">登录</van-button>
      </div>

      <div class="stats-row">
        <div class="stat-item" @click="$router.push('/coupons')">
          <span class="stat-value">{{ store.availableCoupons.length }}</span>
          <span class="stat-label">优惠券</span>
        </div>
        <div class="stat-divider"></div>
        <div class="stat-item" @click="scrollToOrders">
          <span class="stat-value">{{ store.pendingOrders.length }}</span>
          <span class="stat-label">待支付</span>
        </div>
        <div class="stat-divider"></div>
        <div class="stat-item" @click="scrollToOrders">
          <span class="stat-value">{{ store.shippedOrders.length }}</span>
          <span class="stat-label">待收货</span>
        </div>
        <div class="stat-divider"></div>
        <div class="stat-item" @click="scrollToOrders">
          <span class="stat-value">{{ store.receivedOrders.length }}</span>
          <span class="stat-label">待评价</span>
        </div>
      </div>
    </div>

    <div class="points-card">
      <div class="points-left">
        <div class="points-icon">
          <van-icon name="gold-coin-o" size="24" color="#ffd700" />
        </div>
        <div class="points-info">
          <div class="points-title">华为积分</div>
          <div class="points-value">{{ pointsValue }}</div>
        </div>
      </div>
      <van-button type="primary" size="small" round plain @click="showExchange = true">兑换好礼</van-button>
    </div>

    <div class="order-section" ref="orderSection">
      <div class="section-header">
        <h3>我的订单</h3>
        <span class="more-link" @click="scrollToOrders">全部订单</span>
      </div>
      <div class="order-tabs">
        <div v-for="tab in orderTabs" :key="tab.name" class="order-tab" @click="filterOrders(tab.status)">
          <van-icon :name="tab.icon" size="24" />
          <span>{{ tab.name }}</span>
          <van-badge v-if="tab.count > 0" :content="tab.count" class="tab-badge" />
        </div>
      </div>

      <div class="order-list">
        <div v-for="order in filteredOrders" :key="order.id" class="order-card" @click="$router.push('/order/' + order.id)">
          <div class="order-header">
            <span class="order-id">订单号：{{ order.id }}</span>
            <span :class="['order-status', order.status]">{{ getStatusText(order.status) }}</span>
          </div>
          <div class="order-items">
            <div v-for="item in order.items" :key="item.id" class="order-item" @click.stop="$router.push(`/product/${item.product_id}`)">
              <img :src="getImageUrl(item.image)" :alt="item.title" />
              <div class="order-item-info">
                <h4>{{ item.title }}</h4>
                <p>{{ item.color || '' }}</p>
                <div class="order-item-meta">
                  <span class="order-price">¥{{ item.price }}</span>
                  <span class="order-quantity">x{{ item.quantity }}</span>
                </div>
              </div>
            </div>
          </div>
          <div class="order-footer">
            <span class="order-total">共{{ order.items?.length || 0 }}件商品 合计：¥{{ order.total_amount }}</span>
            <van-button v-if="order.status === 'pending'" type="primary" size="small" round @click.stop="$router.push('/order/' + order.id)">去支付</van-button>
            <van-button v-else-if="order.status === 'paid'" type="warning" size="small" round @click.stop="$router.push('/order/' + order.id)">确认收货</van-button>
            <van-button v-else-if="order.status === 'received' && !order.allReviewed" type="default" size="small" round @click.stop="$router.push('/order/' + order.id)">去评价</van-button>
            <van-button v-else-if="order.status === 'received' && order.allReviewed" type="default" size="small" round plain @click.stop="$router.push('/order/' + order.id)">已评价</van-button>
          </div>
        </div>
      </div>
    </div>

    <div class="menu-section">
      <van-cell-group inset>
        <van-cell title="我的收藏" icon="star-o" :value="store.favoriteList.length + '件'" right-arrow @click="$router.push('/favorites')" />
        <van-cell title="我的优惠" icon="coupon-o" :value="store.availableCoupons.length + '张可用'" right-arrow @click="$router.push('/coupons')" />
        <van-cell title="收货地址" icon="location-o" :value="store.addressList.length + '个地址'" right-arrow @click="$router.push('/address')" />
        <van-cell title="会员中心" icon="diamond-o" value="普通会员" right-arrow @click="$router.push('/member')" />
        <van-cell title="帮助中心" icon="question-o" right-arrow @click="$router.push('/help')" />
        <van-cell title="设置中心" icon="setting-o" right-arrow @click="$router.push('/settings')" />
        <van-cell v-if="store.currentUser" title="退出登录" icon="log-out-o" text-color="#e50914" @click="handleLogout" />
      </van-cell-group>
    </div>

    <div class="service-section">
      <div class="service-title">服务保障</div>
      <div class="service-grid">
        <div class="service-item">
          <van-icon name="shield-o" size="24" color="#e50914" />
          <span>正品保障</span>
        </div>
        <div class="service-item">
          <van-icon name="clock-o" size="24" color="#e50914" />
          <span>7天无理由</span>
        </div>
        <div class="service-item">
          <van-icon name="logistics" size="24" color="#e50914" />
          <span>顺丰包邮</span>
        </div>
        <div class="service-item">
          <van-icon name="gift-o" size="24" color="#e50914" />
          <span>官方保修</span>
        </div>
      </div>
    </div>

    <van-popup v-model:show="showExchange" round position="bottom" :style="{ height: '70%' }">
      <div class="exchange-dialog">
        <div class="exchange-header">
          <span class="exchange-title">积分兑换好礼</span>
          <van-icon name="cross" size="20" @click="showExchange = false" />
        </div>
        <div class="exchange-points">
          <span>当前积分：</span>
          <span class="points-num">{{ pointsValue }}</span>
        </div>
        <div class="exchange-list">
          <div
            v-for="gift in giftList"
            :key="gift.id"
            class="gift-item"
            :class="{ disabled: !canAfford(gift.cost) }"
            @click="exchangeGift(gift)"
          >
            <div class="gift-icon">
              <van-icon name="coupon-o" size="32" color="#e50914" />
            </div>
            <div class="gift-info">
              <div class="gift-name">{{ gift.name }}</div>
              <div class="gift-desc">{{ gift.desc }}</div>
            </div>
            <div class="gift-cost">
              <van-icon name="gold-coin-o" size="14" color="#d4a017" />
              <span>{{ gift.cost }}</span>
            </div>
          </div>
        </div>
      </div>
    </van-popup>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue';
import { showToast, showConfirmDialog } from 'vant';
import { useUserStore } from '../stores/userStore';
import { getImageUrl } from '../api/request';

const store = useUserStore();
const orderSection = ref<any>(null);
const currentFilter = ref<string>('all');
const showExchange = ref(false);

const giftList = [
  { id: 1, name: '¥5 无门槛优惠券', desc: '下单立减5元', cost: 500, discount: 5, minAmount: 0 },
  { id: 2, name: '¥10 无门槛优惠券', desc: '下单立减10元', cost: 1000, discount: 10, minAmount: 0 },
  { id: 3, name: '¥30 无门槛优惠券', desc: '下单立减30元', cost: 2500, discount: 30, minAmount: 0 },
  { id: 4, name: '¥50 无门槛优惠券', desc: '下单立减50元', cost: 4000, discount: 50, minAmount: 0 },
  { id: 5, name: '¥100 无门槛优惠券', desc: '下单立减100元', cost: 8000, discount: 100, minAmount: 0 },
];

const currentPoints = computed(() => {
  const totalSpent = (store.orderList || []).reduce((sum, order) => {
    return sum + Number(order.total_amount || 0);
  }, 0);
  const earned = Math.floor(totalSpent);
  const spent = (store.availableCoupons || [])
    .filter((c: any) => c.fromExchange)
    .reduce((sum: number, c: any) => sum + (c.cost || 0), 0);
  return Math.max(0, earned - spent);
});

const pointsValue = computed(() => currentPoints.value.toLocaleString('en-US'));

const canAfford = (cost: number) => currentPoints.value >= cost;

const exchangeGift = async (gift: typeof giftList[number]) => {
  if (!canAfford(gift.cost)) {
    showToast('积分不足');
    return;
  }
  try {
    await showConfirmDialog({
      title: '确认兑换',
      message: `使用 ${gift.cost} 积分兑换「${gift.name}」？`,
    });
  } catch {
    return;
  }

  const newCoupon = {
    id: Date.now(),
    name: gift.name,
    discount: gift.discount,
    min_amount: gift.minAmount,
    valid_until: new Date(Date.now() + 30 * 24 * 60 * 60 * 1000).toISOString().slice(0, 10),
    used: false,
    fromExchange: true,
    cost: gift.cost,
  };

  const existing = JSON.parse(localStorage.getItem('exchangedCoupons') || '[]');
  existing.push(newCoupon);
  localStorage.setItem('exchangedCoupons', JSON.stringify(existing));

  if (!store.availableCoupons) {
    store.availableCoupons = [];
  }
  store.availableCoupons.push(newCoupon);

  showToast('兑换成功');
};

onMounted(async () => {
  await store.fetchOrders();
  await store.fetchAddresses();
  await store.fetchCoupons();
  await store.fetchFavorites();

  const stored = JSON.parse(localStorage.getItem('exchangedCoupons') || '[]');
  if (stored.length > 0) {
    if (!store.availableCoupons) {
      store.availableCoupons = [];
    }
    stored.forEach((c: any) => {
      const exists = store.availableCoupons.some((ac: any) => ac.id === c.id);
      if (!exists) {
        store.availableCoupons.push(c);
      }
    });
  }
});

const orderTabs = computed(() => [
  { name: '全部', icon: 'orders-o', status: 'all', count: store.orderList.length },
  { name: '待支付', icon: 'paid', status: 'pending', count: store.pendingOrders.length },
  { name: '待发货', icon: 'logistics', status: 'paid', count: 0 },
  { name: '待收货', icon: 'bag-o', status: 'paid', count: store.shippedOrders.length },
  { name: '待评价', icon: 'star-o', status: 'received', count: store.receivedOrders.length },
  { name: '退换/售后', icon: 'service-o', status: 'refund', count: 0 },
]);

const filteredOrders = computed(() => {
  if (currentFilter.value === 'all') return store.orderList;
  return store.orderList.filter(o => o.status === currentFilter.value);
});

const filterOrders = (status: string) => {
  currentFilter.value = status;
};

const getStatusText = (status: string) => {
  switch (status) {
    case 'pending': return '待支付';
    case 'paid': return '待收货';
    case 'received': return '已完成';
    default: return '未知';
  }
};

const scrollToOrders = () => {
  if (orderSection.value) {
    orderSection.value.scrollIntoView({ behavior: 'smooth' });
  }
};

const handleLogout = () => {
  store.logout();
  showToast('已退出登录');
};
</script>

<style scoped>
.hw-profile {
  min-height: 100vh;
  background: #f5f6f7;
  padding-bottom: 80px;
}

.profile-header {
  position: relative;
  padding-bottom: 24px;
}

.header-bg {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 200px;
  background: linear-gradient(135deg, #e50914 0%, #c40812 100%);
  border-radius: 0 0 32px 32px;
}

.user-info {
  position: relative;
  display: flex;
  align-items: center;
  padding: 32px 16px 20px;
  color: #fff;
}

.avatar {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 14px;
}

.user-detail h2 {
  font-size: 20px;
  font-weight: 600;
  margin: 0 0 6px;
}

.user-detail p {
  font-size: 14px;
  opacity: 0.8;
  margin: 0;
}

.settings-icon {
  margin-left: auto;
}

.stats-row {
  position: relative;
  display: flex;
  justify-content: space-around;
  background: #fff;
  margin: 0 16px;
  border-radius: 16px;
  padding: 20px 0;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.06);
}

.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  flex: 1;
}

.stat-value {
  font-size: 20px;
  font-weight: 700;
  color: #111;
}

.stat-label {
  font-size: 13px;
  color: #6b7280;
}

.stat-divider {
  width: 1px;
  background: #f3f4f6;
}

.points-card {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: linear-gradient(135deg, #fff8e1 0%, #fff3e0 100%);
  margin: 16px;
  padding: 16px;
  border-radius: 12px;
}

.points-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

.points-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  background: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
}

.points-title {
  font-size: 13px;
  color: #6b7280;
  margin-bottom: 4px;
}

.points-value {
  font-size: 22px;
  font-weight: 700;
  color: #d4a017;
}

.order-section {
  margin: 0 16px 16px;
  background: #fff;
  border-radius: 12px;
  padding: 16px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.section-header h3 {
  font-size: 16px;
  font-weight: 600;
  margin: 0;
}

.more-link {
  font-size: 13px;
  color: #9ca3af;
}

.order-tabs {
  display: flex;
  justify-content: space-around;
  padding-bottom: 16px;
  border-bottom: 1px solid #f3f4f6;
}

.order-tab {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  font-size: 12px;
  color: #6b7280;
  cursor: pointer;
}

.tab-badge {
  position: absolute;
  top: -2px;
  right: -8px;
}

.order-list {
  margin-top: 16px;
}

.order-card {
  border: 1px solid #f3f4f6;
  border-radius: 10px;
  padding: 14px;
  margin-bottom: 12px;
}

.order-card:last-child {
  margin-bottom: 0;
}

.order-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 12px;
}

.order-id {
  font-size: 12px;
  color: #9ca3af;
}

.order-status {
  font-size: 13px;
  font-weight: 600;
}

.order-status.pending {
  color: #e50914;
}

.order-status.paid {
  color: #f59e0b;
}

.order-status.received {
  color: #10b981;
}

.order-items {
  margin-bottom: 12px;
}

.order-item {
  display: flex;
  gap: 12px;
}

.order-item img {
  width: 80px;
  height: 80px;
  object-fit: cover;
  border-radius: 8px;
}

.order-item-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.order-item-info h4 {
  font-size: 14px;
  font-weight: 600;
  margin: 0;
  color: #111;
}

.order-item-info p {
  font-size: 12px;
  color: #9ca3af;
  margin: 0;
}

.order-item-meta {
  display: flex;
  justify-content: space-between;
  margin-top: auto;
}

.order-price {
  font-size: 15px;
  font-weight: 700;
  color: #e50914;
}

.order-quantity {
  font-size: 12px;
  color: #9ca3af;
}

.order-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 12px;
  border-top: 1px dashed #f3f4f6;
}

.order-total {
  font-size: 13px;
  color: #374151;
}

.menu-section {
  margin: 0 16px 16px;
}

.service-section {
  margin: 0 16px 24px;
  background: #fff;
  border-radius: 12px;
  padding: 16px;
}

.service-title {
  font-size: 15px;
  font-weight: 600;
  margin-bottom: 16px;
}

.service-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}

.service-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  font-size: 12px;
  color: #6b7280;
}

.exchange-dialog {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: #f5f6f7;
}

.exchange-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  background: #fff;
  border-bottom: 1px solid #f3f4f6;
}

.exchange-title {
  font-size: 16px;
  font-weight: 600;
  color: #111;
}

.exchange-points {
  padding: 12px 16px;
  background: #fff8e1;
  font-size: 14px;
  color: #6b7280;
  display: flex;
  align-items: center;
  gap: 6px;
}

.points-num {
  font-size: 18px;
  font-weight: 700;
  color: #d4a017;
}

.exchange-list {
  flex: 1;
  overflow-y: auto;
  padding: 12px 16px;
}

.gift-item {
  display: flex;
  align-items: center;
  background: #fff;
  border-radius: 12px;
  padding: 14px;
  margin-bottom: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
  transition: opacity 0.2s;
}

.gift-item.disabled {
  opacity: 0.4;
}

.gift-icon {
  width: 56px;
  height: 56px;
  border-radius: 12px;
  background: linear-gradient(135deg, #fff5f5 0%, #ffe0e0 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 12px;
}

.gift-info {
  flex: 1;
}

.gift-name {
  font-size: 15px;
  font-weight: 600;
  color: #111;
  margin-bottom: 4px;
}

.gift-desc {
  font-size: 12px;
  color: #9ca3af;
}

.gift-cost {
  display: flex;
  align-items: center;
  gap: 4px;
  background: #fff8e1;
  padding: 6px 10px;
  border-radius: 16px;
  font-size: 13px;
  font-weight: 600;
  color: #d4a017;
}
</style>
