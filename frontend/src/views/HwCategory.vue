<template>
  <div class="page hw-category">
    <header class="category-header">
      <van-search
        v-model="keyword"
        placeholder="搜索商品"
        background="#fff"
        clearable
        @search="handleSearch"
      />
    </header>

    <div class="category-body">
      <aside class="category-sidebar">
        <div v-for="item in sidebar" :key="item.id" :class="['sidebar-item', { active: activeId === item.id }]" @click="activeId = item.id">
          <span>{{ item.name }}</span>
          <div v-if="activeId === item.id" class="active-indicator"></div>
        </div>
      </aside>

      <main class="category-main">
        <div class="main-header">
          <h2>{{ activeSection.title }}</h2>
          <span class="view-all">查看全部</span>
        </div>

        <div class="product-grid">
          <div
            v-for="item in activeSection.items"
            :key="item.id"
            class="product-card"
            @click="$router.push(`/product/${item.id}`)"
          >
            <div class="product-image">
              <img :src="getImageUrl(item.image)" :alt="item.title" />
              <span v-if="item.originalPrice" class="discount-tag">优惠{{ item.originalPrice - item.price }}</span>
            </div>
            <div class="product-info">
              <h3>{{ item.title }}</h3>
              <p>{{ item.subtitle }}</p>
              <div class="product-price">
                <span class="price">¥{{ item.price }}</span>
                <span v-if="item.originalPrice" class="original-price">¥{{ item.originalPrice }}</span>
              </div>
              <span class="sales">已售{{ formatSales(item.sales) }}</span>
            </div>
          </div>
        </div>

        <div v-if="secondarySection.items.length > 0" class="secondary-section">
          <h3>{{ secondarySection.title }}</h3>
          <div class="product-grid">
            <div
              v-for="item in secondarySection.items"
              :key="item.id"
              class="product-card"
              @click="$router.push(`/product/${item.id}`)"
            >
              <div class="product-image">
                <img :src="getImageUrl(item.image)" :alt="item.title" />
              </div>
              <div class="product-info">
                <h3>{{ item.title }}</h3>
                <div class="product-price">
                  <span class="price">¥{{ item.price }}</span>
                  <span v-if="item.originalPrice" class="original-price">¥{{ item.originalPrice }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';
import { useRouter } from 'vue-router';
import { products } from '../data/products';
import { getImageUrl } from '../api/request';

const router = useRouter();
const keyword = ref('');
const activeId = ref(1);

const sidebar = computed(() => [
  {
    id: 1,
    name: '新品',
    section: {
      title: '手机新品',
      items: products.filter(p => p.category === '手机').slice(0, 3),
    },
    secondary: {
      title: '穿戴新品',
      items: products.filter(p => p.category === '穿戴').slice(0, 2),
    },
  },
  {
    id: 2,
    name: '手机',
    section: {
      title: '热门手机',
      items: products.filter(p => p.category === '手机'),
    },
    secondary: {
      title: '手机配件',
      items: products.filter(p => p.category === '手机').slice(0, 2),
    },
  },
  {
    id: 3,
    name: '穿戴',
    section: {
      title: '智能穿戴',
      items: products.filter(p => p.category === '穿戴'),
    },
    secondary: {
      title: '穿戴配件',
      items: products.filter(p => p.category === '穿戴').slice(1, 3),
    },
  },
  {
    id: 4,
    name: '平板',
    section: {
      title: '平板系列',
      items: products.filter(p => p.category === '平板'),
    },
    secondary: {
      title: '平板配件',
      items: products.filter(p => p.category === '平板').slice(0, 2),
    },
  },
  {
    id: 5,
    name: '笔记本',
    section: {
      title: '笔记本电脑',
      items: products.filter(p => p.category === '笔记本'),
    },
    secondary: {
      title: '笔记本配件',
      items: products.filter(p => p.category === '笔记本').slice(0, 2),
    },
  },
  {
    id: 6,
    name: '台显打印',
    section: {
      title: '桌面设备',
      items: products.filter(p => p.category === '台显打印'),
    },
    secondary: {
      title: '办公配件',
      items: products.filter(p => p.category === '台显打印').slice(0, 2),
    },
  },
]);

const activeSection = computed(() => {
  const current = sidebar.value.find((item) => item.id === activeId.value);
  return current ? current.section : sidebar.value[0].section;
});

const secondarySection = computed(() => {
  const current = sidebar.value.find((item) => item.id === activeId.value);
  return current ? current.secondary : sidebar.value[0].secondary;
});

const formatSales = (sales: number) => {
  if (sales >= 10000) {
    return (sales / 10000).toFixed(1) + '万';
  }
  return sales.toString();
};

const handleSearch = () => {
  if (keyword.value) {
    router.push('/find?keyword=' + keyword.value);
  }
};
</script>

<style scoped>
.hw-category {
  min-height: calc(100vh - 58px);
  background: #f5f6f7;
}

.category-header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 100;
  background: #fff;
  padding: 8px 12px;
}

.category-body {
  display: flex;
  padding-top: 56px;
}

.category-sidebar {
  width: 90px;
  background: #f8f9fa;
  padding: 12px 0;
}

.sidebar-item {
  position: relative;
  padding: 16px 8px;
  font-size: 14px;
  color: #6b7280;
  text-align: center;
  cursor: pointer;
  transition: all 0.2s;
}

.sidebar-item.active {
  background: #fff;
  color: #e50914;
  font-weight: 600;
}

.active-indicator {
  position: absolute;
  left: 0;
  top: 50%;
  transform: translateY(-50%);
  width: 3px;
  height: 20px;
  background: #e50914;
  border-radius: 0 2px 2px 0;
}

.category-main {
  flex: 1;
  padding: 12px;
}

.main-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.main-header h2 {
  font-size: 16px;
  font-weight: 600;
  margin: 0;
}

.view-all {
  font-size: 13px;
  color: #9ca3af;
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
  height: 130px;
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

.price {
  font-size: 16px;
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
  display: block;
  margin-top: 4px;
}

.secondary-section {
  margin-top: 20px;
}

.secondary-section h3 {
  font-size: 15px;
  font-weight: 600;
  margin: 0 0 12px;
  color: #111;
}

@media (max-width: 640px) {
  .category-sidebar {
    width: 70px;
  }

  .sidebar-item {
    padding: 14px 4px;
    font-size: 12px;
  }

  .product-image {
    height: 110px;
  }
}
</style>
