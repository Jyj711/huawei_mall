content = """<template>
  <div class="page settings">
    <van-nav-bar title="Settings" left-arrow @click="$router.back()" />
    <div class="settings-list">
      <van-cell title="Account" is-link @click="goAccount" />
      <van-cell title="Privacy" is-link @click="goPrivacy" />
      <van-cell title="About" is-link @click="goAbout" />
    </div>
    <div class="logout-btn-container">
      <van-button v-if="store.currentUser" type="danger" round size="large" @click="handleLogout">Logout</van-button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { showToast } from "vant";
import { useUserStore } from "../stores/userStore";

const store = useUserStore();

const goAccount = () => { showToast("Account"); };
const goPrivacy = () => { showToast("Privacy"); };
const goAbout = () => { showToast("About Huawei Mall"); };

const handleLogout = () => {
  store.logout();
  showToast("Logged out");
};
</script>

<style scoped>
.settings { min-height: 100vh; background: #f5f6f7; }
.settings-list { padding: 12px; }
.logout-btn-container { padding: 20px; }
</style>"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\views\Settings.vue", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
