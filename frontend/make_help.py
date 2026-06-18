content = """<template>
  <div class="page help">
    <van-nav-bar title="Help" left-arrow @click="$router.back()" />
    <div class="help-list">
      <van-cell title="FAQ" is-link @click="goFaq" />
      <van-cell title="Contact" is-link @click="goContact" />
      <van-cell title="Feedback" is-link @click="goFeedback" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { showToast } from "vant";

const goFaq = () => { showToast("FAQ"); };
const goContact = () => { showToast("Contact us"); };
const goFeedback = () => { showToast("Feedback"); };
</script>

<style scoped>
.help { min-height: 100vh; background: #f5f6f7; }
.help-list { padding: 12px; }
</style>"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\views\Help.vue", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
