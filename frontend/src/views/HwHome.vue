<template>
  <div class="page hw-home">
    <header class="home-header">
      <div class="header-top">
        <div class="logo-area">
          <img class="logo" src="/goods/428_428_4F0A5425DF2168590152D5FCBB16BBBC.png" alt="华为商城" />
          <div class="logo-text">华为商城</div>
        </div>
        <div class="header-actions">
          <van-icon name="bell-o" size="22" />
          <van-icon name="search" size="22" @click="$router.push('/find')" />
        </div>
      </div>
      <div class="search-bar" @click="$router.push('/find')">
        <van-icon name="search" size="16" color="#999" />
        <span class="search-placeholder">搜索手机、智能穿戴、配件</span>
      </div>
    </header>

    <div class="banner-section">
      <van-swipe :autoplay="3000" indicator-color="rgba(255,255,255,0.5)" indicator-active-color="#e50914" circular>
        <van-swipe-item v-for="banner in banners" :key="banner.id" @click="$router.push(banner.link)">
          <div class="banner-item">
            <img :src="banner.image" :alt="banner.title" />
            <div class="banner-overlay">
              <div class="banner-title">{{ banner.title }}</div>
              <div class="banner-btn">立即查看</div>
            </div>
          </div>
        </van-swipe-item>
      </van-swipe>
    </div>

    <div class="category-section">
      <div class="section-header">
        <h2>热门分类</h2>
        <span class="more-link" @click="$router.push('/category')">查看全部</span>
      </div>
      <div class="category-grid">
        <div
          v-for="cat in categories()"
          :key="cat.id"
          class="category-card"
          @click="$router.push('/category')"
        >
          <div class="category-icon">
            <img :src="getImageUrl(cat.icon)" :alt="cat.name" @error="handleIconError($event, cat.id)" />
          </div>
          <p>{{ cat.name }}</p>
        </div>
      </div>
    </div>

    <div class="promo-section">
      <div class="promo-card">
        <div class="promo-left">
          <div class="promo-badge">限时特惠</div>
          <h3>新品首发</h3>
          <p>nova 16系列火爆预售中</p>
          <div class="promo-countdown">
            <span class="countdown-item">23</span>
            <span class="countdown-sep">:</span>
            <span class="countdown-item">59</span>
            <span class="countdown-sep">:</span>
            <span class="countdown-item">59</span>
          </div>
        </div>
        <div class="promo-right">
          <img src="/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png" alt="promo" />
        </div>
      </div>
    </div>

    <div class="recommend-section">
      <div class="section-header">
        <h2>精选推荐</h2>
        <span class="more-link">为你精选</span>
      </div>
      <div class="product-grid">
        <div
          v-for="product in recommendProducts()"
          :key="product.id"
          class="product-card"
          @click="$router.push(`/product/${product.id}`)"
        >
          <div class="product-image">
            <img :src="getImageUrl(product.image)" :alt="product.title" @error="handleProductImageError($event)" />
            <span v-if="product.originalPrice" class="product-tag">优惠</span>
          </div>
          <div class="product-info">
            <h3>{{ product.title }}</h3>
            <p>{{ product.subtitle }}</p>
            <div class="product-bottom">
              <div class="price-wrap">
                <span class="price">¥{{ product.price }}</span>
                <span v-if="product.originalPrice" class="original-price">¥{{ product.originalPrice }}</span>
              </div>
              <span class="sales">已售{{ formatSales(product.sales) }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="hot-section">
      <div class="section-header">
        <h2>热销榜单</h2>
        <span class="more-link">更多热销</span>
      </div>
      <div class="hot-list">
        <div
          v-for="(product, index) in hotProducts()"
          :key="product.id"
          class="hot-item"
          @click="$router.push(`/product/${product.id}`)"
        >
          <div class="hot-rank" :class="['rank-' + (index + 1)]">{{ index + 1 }}</div>
          <img :src="getImageUrl(product.image)" :alt="product.title" @error="handleProductImageError($event)" />
          <div class="hot-info">
            <h4>{{ product.title }}</h4>
            <p>{{ product.subtitle }}</p>
            <div class="hot-price">¥{{ product.price }}</div>
          </div>
          <van-icon name="arrow-right" size="18" color="#ccc" />
        </div>
      </div>
    </div>

    <div class="brand-section">
      <div class="section-header">
        <h2>华为生态</h2>
      </div>
      <div class="brand-grid">
        <div v-for="item in brandItems" :key="item.title" class="brand-card">
          <img :src="item.image" :alt="item.title" />
          <div class="brand-name">{{ item.title }}</div>
        </div>
      </div>
    </div>

    <div class="footer-section">
      <div class="footer-links">
        <span>关于我们</span>
        <span>帮助中心</span>
        <span>联系客服</span>
        <span>隐私政策</span>
      </div>
      <div class="footer-copy">© 2026 华为商城 版权所有</div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { useUserStore } from '../stores/userStore';
import { getImageUrl } from '../api/request';

const store = useUserStore();

const banners = ref([
  { id: 1, title: '新品发布', image: '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png', link: '/category' },
  { id: 2, title: '限时优惠', image: '/goods/428_428_162FFD53E0BD9BD021125F5296A50DC2.png', link: '/category' },
  { id: 3, title: '华为生态', image: '/goods/428_428_64C58FB8D8288D251CB84FEF30871DF0.png', link: '/category' },
]);

const recommendProducts = () => store.productList.slice(0, 6);
const hotProducts = () => [...store.productList].sort((a, b) => b.sales - a.sales).slice(0, 5);
const categories = () => store.categoryList.slice(0, 10);

const brandItems = [
  { title: 'HarmonyOS', image: '/goods/428_428_4F0A5425DF2168590152D5FCBB16BBBC.png' },
  { title: 'HUAWEI Phone', image: '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png' },
  { title: 'HUAWEI Watch', image: '/goods/428_428_162FFD53E0BD9BD021125F5296A50DC2.png' },
  { title: 'HUAWEI Pad', image: '/goods/428_428_64C58FB8D8288D251CB84FEF30871DF0.png' },
];

const formatSales = (sales: number) => {
  if (sales >= 10000) {
    return (sales / 10000).toFixed(1) + '万';
  }
  return sales.toString();
};

const iconFallbackMap: Record<number, string> = {
  3: '/goods/428_428_64C58FB8D8288D251CB84FEF30871DF0.png',
  5: '/goods/428_428_162FFD53E0BD9BD021125F5296A50DC2.png',
};

const handleIconError = (e: Event, catId: number) => {
  const img = e.target as HTMLImageElement;
  const fallback = iconFallbackMap[catId] || '/goods/428_428_4F0A5425DF2168590152D5FCBB16BBBC.png';
  if (img.src && !img.src.endsWith(fallback)) {
    img.src = fallback;
  }
};

const productFallback = '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png';

const handleProductImageError = (e: Event) => {
  const img = e.target as HTMLImageElement;
  if (img.src && !img.src.endsWith(productFallback)) {
    img.src = productFallback;
  }
};

onMounted(() => {
  store.fetchProducts();
  store.fetchCategories();
});
</script>

<style scoped>
.home-header {
  background: linear-gradient(135deg, #e50914 0%, #c40812 100%);
  padding: 12px 16px 20px;
  color: #fff;
}

.header-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 14px;
}

.logo-area {
  display: flex;
  align-items: center;
  gap: 10px;
}

.logo {
  width: 36px;
  height: 36px;
  border-radius: 8px;
  object-fit: cover;
}

.logo-text {
  font-size: 18px;
  font-weight: 700;
}

.header-actions {
  display: flex;
  gap: 20px;
}

.search-bar {
  display: flex;
  align-items: center;
  gap: 10px;
  background: rgba(255, 255, 255, 0.2);
  padding: 10px 14px;
  border-radius: 20px;
}

.search-placeholder {
  font-size: 14px;
  color: rgba(255, 255, 255, 0.8);
}

.banner-section {
  padding: 16px;
}

.banner-item {
  position: relative;
  border-radius: 16px;
  overflow: hidden;
}

.banner-item img {
  width: 100%;
  height: 180px;
  object-fit: cover;
}

.banner-overlay {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 16px;
  background: linear-gradient(transparent, rgba(0, 0, 0, 0.6));
}

.banner-title {
  font-size: 16px;
  font-weight: 600;
  color: #fff;
  margin-bottom: 8px;
}

.banner-btn {
  display: inline-block;
  font-size: 13px;
  color: #fff;
  background: #e50914;
  padding: 6px 14px;
  border-radius: 12px;
}

.category-section {
  padding: 0 16px;
  margin-bottom: 16px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.section-header h2 {
  font-size: 17px;
  font-weight: 600;
  margin: 0;
}

.more-link {
  font-size: 13px;
  color: #9ca3af;
}

.category-grid {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 12px;
}

.category-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}

.category-icon {
  width: 60px;
  height: 60px;
  background: #fff;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
}

.category-icon img {
  width: 36px;
  height: 36px;
  object-fit: contain;
}

.category-card p {
  font-size: 12px;
  margin: 0;
  color: #374151;
}

.promo-section {
  padding: 0 16px;
  margin-bottom: 16px;
}

.promo-card {
  display: flex;
  background: linear-gradient(135deg, #ff6b6b 0%, #ff8e53 100%);
  border-radius: 16px;
  padding: 16px;
  color: #fff;
}

.promo-left {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.promo-badge {
  display: inline-block;
  font-size: 11px;
  background: rgba(255, 255, 255, 0.2);
  padding: 4px 10px;
  border-radius: 10px;
  width: fit-content;
}

.promo-left h3 {
  font-size: 20px;
  font-weight: 700;
  margin: 0;
}

.promo-left p {
  font-size: 13px;
  opacity: 0.9;
  margin: 0;
}

.promo-countdown {
  display: flex;
  align-items: center;
  gap: 4px;
  margin-top: 8px;
}

.countdown-item {
  background: rgba(0, 0, 0, 0.2);
  padding: 6px 10px;
  border-radius: 6px;
  font-size: 16px;
  font-weight: 700;
}

.countdown-sep {
  font-size: 16px;
  font-weight: 700;
}

.promo-right img {
  width: 100px;
  height: 100px;
  object-fit: contain;
}

.recommend-section {
  padding: 0 16px;
  margin-bottom: 16px;
}

.product-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
}

.product-card {
  background: #fff;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
}

.product-image {
  position: relative;
  width: 100%;
  height: 160px;
}

.product-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.product-tag {
  position: absolute;
  top: 8px;
  left: 8px;
  font-size: 11px;
  color: #fff;
  background: #e50914;
  padding: 3px 8px;
  border-radius: 4px;
}

.product-info {
  padding: 12px;
}

.product-info h3 {
  font-size: 15px;
  font-weight: 600;
  margin: 0 0 6px;
  color: #111;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.product-info p {
  font-size: 12px;
  color: #9ca3af;
  margin: 0 0 10px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.product-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.price-wrap {
  display: flex;
  align-items: baseline;
  gap: 6px;
}

.price {
  font-size: 18px;
  font-weight: 700;
  color: #e50914;
}

.original-price {
  font-size: 12px;
  color: #9ca3af;
  text-decoration: line-through;
}

.sales {
  font-size: 11px;
  color: #9ca3af;
}

.hot-section {
  padding: 0 16px;
  margin-bottom: 16px;
}

.hot-list {
  background: #fff;
  border-radius: 12px;
  padding: 8px 12px;
}

.hot-item {
  display: flex;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid #f3f4f6;
}

.hot-item:last-child {
  border-bottom: none;
}

.hot-rank {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 700;
  background: #f3f4f6;
  color: #9ca3af;
  margin-right: 12px;
}

.hot-rank.rank-1 {
  background: #e50914;
  color: #fff;
}

.hot-rank.rank-2 {
  background: #ff6b6b;
  color: #fff;
}

.hot-rank.rank-3 {
  background: #ff8e53;
  color: #fff;
}

.hot-item img {
  width: 60px;
  height: 60px;
  object-fit: cover;
  border-radius: 8px;
  margin-right: 12px;
}

.hot-info {
  flex: 1;
}

.hot-info h4 {
  font-size: 15px;
  font-weight: 600;
  margin: 0 0 4px;
  color: #111;
}

.hot-info p {
  font-size: 12px;
  color: #9ca3af;
  margin: 0 0 6px;
}

.hot-price {
  font-size: 16px;
  font-weight: 700;
  color: #e50914;
}

.brand-section {
  padding: 0 16px;
  margin-bottom: 16px;
}

.brand-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
}

.brand-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  background: #fff;
  padding: 16px;
  border-radius: 12px;
}

.brand-card img {
  width: 50px;
  height: 50px;
  object-fit: contain;
}

.brand-name {
  font-size: 12px;
  color: #374151;
}

.footer-section {
  padding: 24px 16px;
  background: #fff;
  text-align: center;
}

.footer-links {
  display: flex;
  justify-content: center;
  gap: 20px;
  margin-bottom: 12px;
}

.footer-links span {
  font-size: 13px;
  color: #9ca3af;
}

.footer-copy {
  font-size: 12px;
  color: #d1d5db;
}
</style>
