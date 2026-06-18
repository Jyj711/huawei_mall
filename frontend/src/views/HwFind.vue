<template>
  <div class="page hw-find">
    <header class="find-header">
      <van-search
        v-model="keyword"
        placeholder="搜索手机 / 智能穿戴 / 配件"
        background="#f5f6f7"
        clearable
        show-action
        @search="handleSearch"
        @action="handleSearch"
      >
        <template #action>
          <span class="search-btn" @click="handleSearch">搜索</span>
        </template>
      </van-search>
    </header>

    <div v-if="searchResults.length > 0" class="search-results">
      <div class="results-header">
        <span class="results-count">找到 {{ searchResults.length }} 件商品</span>
      </div>
      <div class="product-list">
        <div
          v-for="product in searchResults"
          :key="product.id"
          class="product-item"
          @click="$router.push(`/product/${product.id}`)"
        >
          <img :src="getImageUrl(product.image)" :alt="product.title" />
          <div class="product-content">
            <h3>{{ product.title }}</h3>
            <p>{{ product.subtitle }}</p>
            <div class="product-tags">
              <span v-for="tag in product.tags.slice(0, 2)" :key="tag" class="tag">{{ tag }}</span>
            </div>
            <div class="product-footer">
              <span class="price">¥{{ product.price }}</span>
              <span class="sales">已售{{ formatSales(product.sales) }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div v-else class="find-content">
      <div class="hot-search-section">
        <div class="section-header">
          <h2>热门搜索</h2>
          <span class="more-link">换一批</span>
        </div>
        <div class="hot-tags">
          <span
            v-for="tag in hotTags"
            :key="tag"
            class="hot-tag"
            @click="keyword = tag; handleSearch()"
          >{{ tag }}</span>
        </div>
      </div>

      <div class="banner-section">
        <div class="banner-card" @click="$router.push('/product/1')">
          <img src="/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png" alt="banner" />
          <div class="banner-text">
            <h3>nova 16系列新品上市</h3>
            <p>轻薄旗舰，开启影像新体验</p>
            <span class="banner-btn">立即查看</span>
          </div>
        </div>
      </div>

      <div class="recommend-section">
        <div class="section-header">
          <h2>猜你喜欢</h2>
        </div>
        <div class="product-grid">
          <div
            v-for="product in recommendProducts"
            :key="product.id"
            class="product-card"
            @click="$router.push(`/product/${product.id}`)"
          >
            <div class="product-image">
              <img :src="getImageUrl(product.image)" :alt="product.title" />
              <span v-if="product.originalPrice" class="discount-tag">优惠</span>
            </div>
            <div class="product-info">
              <h3>{{ product.title }}</h3>
              <p>{{ product.subtitle }}</p>
              <div class="product-price">
                <span class="price">¥{{ product.price }}</span>
                <span v-if="product.originalPrice" class="original-price">¥{{ product.originalPrice }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="topic-section">
        <div class="section-header">
          <h2>热门话题</h2>
        </div>
        <div class="topic-list">
          <div v-for="topic in topics" :key="topic.id" class="topic-item">
            <img :src="getImageUrl(topic.image)" :alt="topic.title" />
            <div class="topic-info">
              <h3>{{ topic.title }}</h3>
              <p>{{ topic.description }}</p>
              <div class="topic-meta">
                <span class="topic-tag">#{{ topic.tag }}</span>
                <span class="topic-count">{{ topic.count }}人参与</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';
import { products, hotTags } from '../data/products';
import { getImageUrl } from '../api/request';

const keyword = ref('');

const searchResults = computed(() => {
  if (!keyword.value.trim()) return [];
  const searchTerm = keyword.value.toLowerCase();
  return products.filter(
    (p) =>
      p.title.toLowerCase().includes(searchTerm) ||
      p.subtitle.toLowerCase().includes(searchTerm) ||
      p.category.toLowerCase().includes(searchTerm) ||
      p.tags.some((tag) => tag.toLowerCase().includes(searchTerm))
  );
});

const recommendProducts = computed(() => products.slice(4, 10));

const topics = [
  {
    id: 1,
    title: 'nova 16系列开箱体验',
    description: '一起来看看这款轻薄旗舰的真实表现',
    tag: '新品体验',
    count: 1258,
    image: '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png',
  },
  {
    id: 2,
    title: 'WATCH GT 4健康功能详解',
    description: '全天候健康监测，守护你的每一天',
    tag: '智能穿戴',
    count: 892,
    image: '/goods/428_428_162FFD53E0BD9BD021125F5296A50DC2.png',
  },
  {
    id: 3,
    title: 'MatePad 11办公效率提升',
    description: '平板办公新姿势，效率翻倍不是梦',
    tag: '生产力',
    count: 658,
    image: '/goods/428_428_64C58FB8D8288D251CB84FEF30871DF0.png',
  },
];

const formatSales = (sales: number) => {
  if (sales >= 10000) {
    return (sales / 10000).toFixed(1) + '万';
  }
  return sales.toString();
};

const handleSearch = () => {};
</script>

<style scoped>
.hw-find {
  min-height: calc(100vh - 58px);
  background: #f5f6f7;
}

.find-header {
  padding: 8px 12px;
}

.search-btn {
  color: #e50914;
  font-size: 14px;
}

.search-results {
  padding: 0 12px;
}

.results-header {
  margin-bottom: 12px;
}

.results-count {
  font-size: 14px;
  color: #6b7280;
}

.product-list {
  background: #fff;
  border-radius: 12px;
  overflow: hidden;
}

.product-item {
  display: flex;
  gap: 12px;
  padding: 12px;
  border-bottom: 1px solid #f3f4f6;
}

.product-item:last-child {
  border-bottom: none;
}

.product-item img {
  width: 100px;
  height: 100px;
  object-fit: cover;
  border-radius: 8px;
  flex-shrink: 0;
}

.product-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.product-content h3 {
  font-size: 15px;
  font-weight: 600;
  margin: 0;
  color: #111;
}

.product-content p {
  font-size: 12px;
  color: #9ca3af;
  margin: 0;
}

.product-tags {
  display: flex;
  gap: 6px;
}

.tag {
  font-size: 11px;
  color: #e50914;
  background: rgba(229, 9, 20, 0.08);
  padding: 3px 8px;
  border-radius: 4px;
}

.product-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: auto;
}

.price {
  font-size: 16px;
  font-weight: 700;
  color: #e50914;
}

.sales {
  font-size: 12px;
  color: #9ca3af;
}

.find-content {
  padding: 0 12px;
}

.hot-search-section {
  margin-bottom: 16px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.section-header h2 {
  font-size: 16px;
  font-weight: 600;
  margin: 0;
}

.more-link {
  font-size: 13px;
  color: #9ca3af;
}

.hot-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.hot-tag {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 10px 16px;
  background: #fff;
  border-radius: 20px;
  font-size: 14px;
  color: #374151;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
}

.banner-section {
  margin-bottom: 16px;
}

.banner-card {
  position: relative;
  border-radius: 16px;
  overflow: hidden;
  height: 200px;
}

.banner-card img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.banner-text {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 20px 16px;
  background: linear-gradient(transparent, rgba(0, 0, 0, 0.7));
  color: #fff;
}

.banner-text h3 {
  font-size: 18px;
  font-weight: 600;
  margin: 0 0 6px;
}

.banner-text p {
  font-size: 13px;
  opacity: 0.9;
  margin: 0 0 10px;
}

.banner-btn {
  display: inline-block;
  font-size: 13px;
  color: #fff;
  background: #e50914;
  padding: 6px 14px;
  border-radius: 12px;
}

.recommend-section {
  margin-bottom: 16px;
}

.product-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}

.product-card {
  background: #fff;
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
}

.product-image {
  position: relative;
  width: 100%;
  height: 140px;
}

.product-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.discount-tag {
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
  padding: 10px;
}

.product-info h3 {
  font-size: 14px;
  font-weight: 600;
  margin: 0 0 4px;
  color: #111;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.product-info p {
  font-size: 12px;
  color: #9ca3af;
  margin: 0 0 8px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.product-price {
  display: flex;
  align-items: baseline;
  gap: 6px;
}

.original-price {
  font-size: 12px;
  color: #9ca3af;
  text-decoration: line-through;
}

.topic-section {
  margin-bottom: 24px;
}

.topic-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.topic-item {
  display: flex;
  gap: 12px;
  background: #fff;
  border-radius: 12px;
  padding: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
}

.topic-item img {
  width: 80px;
  height: 80px;
  object-fit: cover;
  border-radius: 8px;
  flex-shrink: 0;
}

.topic-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.topic-info h3 {
  font-size: 15px;
  font-weight: 600;
  margin: 0;
  color: #111;
}

.topic-info p {
  font-size: 13px;
  color: #6b7280;
  margin: 0;
}

.topic-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: auto;
}

.topic-tag {
  font-size: 12px;
  color: #e50914;
}

.topic-count {
  font-size: 12px;
  color: #9ca3af;
}
</style>
