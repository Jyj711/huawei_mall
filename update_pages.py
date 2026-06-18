import os

views_dir = 'C:/Users/JYJ/Desktop/hauwei-mall/frontend/src/views'

product_detail_content = '''<template>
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
            <img :src="product.image" :alt="product.title" />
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
        <div class="bar-item" @click="toggleFavorite" v-if="product">
          <van-icon :name="isFavorited ? 'star' : 'star-o'" size="24" :color="isFavorited ? '#e50914' : ''" />
          <span>{{ isFavorited ? '已收藏' : '收藏' }}</span>
        </div>
        <div class="bar-item" @click="$router.push('/profile')">
          <van-icon name="user-o" size="24" />
          <span>客服</span>
        </div>
        <div class="bar-item" @click="$router.push('/cart')">
          <van-icon name="shopping-cart-o" size="24" />
          <span>购物车</span>
          <van-badge v-if="store.cartList.length > 0" :content="store.cartList.length" />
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
import { products, type Product } from '../data/products';
import { useUserStore } from '../stores/userStore';

const store = useUserStore();
const route = useRoute();
const router = useRouter();
const product = ref<Product | null>(null);
const selectedColor = ref('');
const quantity = ref(1);

const isFavorited = computed(() => {
  if (!product.value) return false;
  return store.checkFavorite(product.value.id);
});

onMounted(() => {
  const id = Number(route.params.id);
  product.value = products.find(p => p.id === id) || null;
  if (product.value && product.value.colors.length > 0) {
    selectedColor.value = product.value.colors[0];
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
  store.addProductToCart(product.value.id, product.value.title, selectedColor.value, product.value.price, product.value.image);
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
    showToast('已取消收藏');
  } else {
    store.addFavoriteItem(product.value.id, product.value.title, product.value.price, product.value.image);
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
</style>'''

cart_content = '''<template>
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
          <van-checkbox :checked="item.selected" shape="square" @change="store.selectCartItem(item.id)" />
          <div class="item-image" @click="$router.push('/product/' + item.productId)">
            <img :src="item.image" :alt="item.title" />
          </div>
          <div class="item-info">
            <h3 @click="$router.push('/product/' + item.productId)">{{ item.title }}</h3>
            <div class="item-color">颜色：{{ item.color }}</div>
            <div class="item-meta">
              <span class="price">¥{{ item.price }}</span>
              <div class="quantity-control">
                <van-stepper :model-value="item.quantity" :min="1" @change="(val) => store.changeCartQuantity(item.id, val)" />
              </div>
            </div>
          </div>
          <van-icon name="delete-o" size="20" color="#999" class="delete-btn" @click="store.removeCartItem(item.id)" />
        </div>
      </div>

      <div class="cart-toolbar">
        <van-checkbox :checked="isAllSelected" shape="square" @change="store.selectAllCartItems(!isAllSelected)" />
        <span class="select-text">全选</span>
        <div class="toolbar-right">
          <div class="total-section">
            <span class="total-label">合计：</span>
            <span class="total-price">¥{{ store.cartTotal.price }}</span>
          </div>
          <van-button type="primary" round size="large" :disabled="store.cartTotal.count === 0" @click="goCheckout">
            结算({{ store.cartTotal.count }})
          </van-button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue';
import { useRouter } from 'vue-router';
import { useUserStore } from '../stores/userStore';

const router = useRouter();
const store = useUserStore();

const isAllSelected = computed(() => {
  return store.cartList.length > 0 && store.cartList.every(item => item.selected);
});

const goCheckout = () => {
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
</style>'''

checkout_content = '''<template>
  <div class="page checkout">
    <van-nav-bar title="确认订单" left-text="返回" left-arrow @click-left="$router.back()" />
    
    <div class="checkout-content">
      <div class="address-section" @click="selectAddress">
        <div class="address-icon">
          <van-icon name="location-o" size="24" color="#e50914" />
        </div>
        <div class="address-info" v-if="selectedAddress">
          <div class="address-user">
            <span>{{ selectedAddress.name }}</span>
            <span>{{ selectedAddress.phone }}</span>
          </div>
          <div class="address-detail">{{ selectedAddress.province }}{{ selectedAddress.city }}{{ selectedAddress.district }}{{ selectedAddress.detail }}</div>
        </div>
        <div class="address-empty" v-else>
          <span>请选择收货地址</span>
        </div>
        <van-icon name="arrow" size="16" color="#999" />
      </div>

      <div class="product-section">
        <div class="section-header">
          <h3>商品信息</h3>
        </div>
        <div class="product-list">
          <div v-for="item in selectedItems" :key="item.id" class="product-item">
            <img :src="item.image" :alt="item.title" />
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

      <div class="coupon-section" @click="selectCoupon">
        <span>优惠券</span>
        <span class="coupon-value">{{ selectedCoupon ? '¥' + selectedCoupon.discount : '暂无可用' }}</span>
        <van-icon name="arrow" size="16" color="#999" />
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

      <div class="remark-section">
        <span class="remark-label">订单备注</span>
        <input type="text" v-model="remark" placeholder="选填，请输入订单备注" />
      </div>
    </div>

    <div class="footer-bar">
      <div class="total-info">
        <span class="total-label">实付：</span>
        <span class="total-price">¥{{ finalPrice }}</span>
      </div>
      <van-button type="primary" size="large" :disabled="!selectedAddress" @click="submitOrder">提交订单</van-button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { showToast, showDialog } from 'vant';
import { useUserStore } from '../stores/userStore';

const router = useRouter();
const store = useUserStore();

const selectedAddress = ref(store.defaultAddress);
const selectedCoupon = ref<any>(null);
const remark = ref('');

const selectedItems = computed(() => {
  return store.cartList.filter(item => item.selected);
});

const totalPrice = computed(() => {
  return selectedItems.value.reduce((sum, item) => sum + item.price * item.quantity, 0);
});

const finalPrice = computed(() => {
  let price = totalPrice.value;
  if (selectedCoupon.value && price >= selectedCoupon.value.minAmount) {
    price -= selectedCoupon.value.discount;
  }
  return Math.max(0, price);
});

const selectAddress = () => {
  router.push('/address');
};

const selectCoupon = () => {
  router.push('/coupons');
};

const submitOrder = () => {
  if (!selectedAddress.value) {
    showToast('请选择收货地址');
    return;
  }
  if (selectedItems.value.length === 0) {
    showToast('请选择商品');
    return;
  }

  const orderItems = selectedItems.value.map(item => ({
    id: item.id,
    productId: item.productId,
    title: item.title,
    color: item.color,
    price: item.price,
    quantity: item.quantity,
    image: item.image,
  }));

  const order = store.createOrder(orderItems, selectedAddress.value.id, finalPrice.value);

  store.cartList = store.cartList.filter(item => !item.selected);

  showDialog({
    title: '下单成功',
    message: '订单已提交，待支付',
    showCancelButton: false,
  }).then(() => {
    router.push('/order/' + order.id);
  });
};

onMounted(() => {
  if (selectedItems.value.length === 0) {
    showToast('请选择商品');
    router.push('/cart');
  }
});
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

.address-empty {
  flex: 1;
  font-size: 14px;
  color: #9ca3af;
}

.product-section {
  background: #fff;
  border-radius: 12px;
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
  width: 80px;
  height: 80px;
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

.coupon-section {
  display: flex;
  align-items: center;
  background: #fff;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;
}

.coupon-section span:first-child {
  font-size: 14px;
  color: #111;
}

.coupon-value {
  flex: 1;
  text-align: right;
  font-size: 14px;
  color: #e50914;
}

.price-section {
  background: #fff;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;
}

.price-row {
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  font-size: 14px;
}

.price-row .discount {
  color: #e50914;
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

.remark-section {
  display: flex;
  align-items: center;
  background: #fff;
  border-radius: 12px;
  padding: 16px;
}

.remark-label {
  font-size: 14px;
  color: #111;
  margin-right: 12px;
}

.remark-section input {
  flex: 1;
  font-size: 14px;
  border: none;
  outline: none;
}

.footer-bar {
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

.total-info {
  flex: 1;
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

.footer-bar .van-button {
  width: 140px;
}
</style>'''

with open(os.path.join(views_dir, 'ProductDetail.vue'), 'w', encoding='utf-8') as f:
    f.write(product_detail_content)
    print('Updated ProductDetail.vue')

with open(os.path.join(views_dir, 'HwCart.vue'), 'w', encoding='utf-8') as f:
    f.write(cart_content)
    print('Updated HwCart.vue')

with open(os.path.join(views_dir, 'Checkout.vue'), 'w', encoding='utf-8') as f:
    f.write(checkout_content)
    print('Created Checkout.vue')

print('Done!')