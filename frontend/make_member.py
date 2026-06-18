content = """<template>
  <div class="page member">
    <van-nav-bar title="Member" left-arrow @click="$router.back()" />
    <div class="member-card">
      <div class="card-header">
        <div class="level">VIP</div>
        <div class="points">1200 Points</div>
      </div>
      <div class="card-body">
        <div class="benefit">Free Shipping</div>
        <div class="benefit">Exclusive Discount</div>
        <div class="benefit">Birthday Gift</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useUserStore } from "../stores/userStore";
const store = useUserStore();
</script>

<style scoped>
.member { min-height: 100vh; background: #f5f6f7; }
.member-card { margin: 12px; background: linear-gradient(135deg, #e50914 0%, #c40812 100%); border-radius: 12px; padding: 20px; color: #fff; }
.card-header { display: flex; justify-content: space-between; margin-bottom: 16px; }
.level { font-size: 24px; font-weight: 700; }
.card-body { display: flex; gap: 16px; }
.benefit { font-size: 14px; }
</style>"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\views\Member.vue", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
