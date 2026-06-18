content = """<template>
  <div class="page coupons">
    <van-nav-bar title="Coupons" left-arrow @click="$router.back()" />
    <div v-if="store.availableCoupons.length === 0" class="empty-state">
      <van-icon name="tickets-o" size="80" color="#ccc" />
      <p>No coupons</p>
    </div>
    <div v-else class="coupon-list">
      <div v-for="coupon in store.availableCoupons" :key="coupon.id" class="coupon-card">
        <div class="coupon-left">
          <div class="coupon-value">{{ coupon.discount }}</div>
          <div class="coupon-condition">Min {{ coupon.minAmount }}</div>
        </div>
        <div class="coupon-right">
          <div class="coupon-name">{{ coupon.name }}</div>
          <div class="coupon-valid">{{ coupon.validPeriod }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useUserStore } from "../stores/userStore";
const store = useUserStore();
</script>

<style scoped>
.coupons { min-height: 100vh; background: #f5f6f7; }
.empty-state { display: flex; flex-direction: column; align-items: center; padding-top: 120px; }
.coupon-list { padding: 12px; }
.coupon-card { display: flex; background: #fff; border-radius: 12px; margin-bottom: 12px; }
.coupon-left { width: 120px; background: #e50914; color: #fff; padding: 20px 0; text-align: center; }
.coupon-value { font-size: 32px; font-weight: 700; }
.coupon-right { flex: 1; padding: 16px; }
</style>"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\views\Coupons.vue", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
