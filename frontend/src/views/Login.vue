<template>
  <div class="page login-page">
    <div class="login-header">
      <img src="/goods/428_428_4F0A5425DF2168590152D5FCBB16BBBC.png" class="login-logo" alt="华为商城" />
      <h1>华为商城</h1>
      <p>开启你的智能生活</p>
    </div>

    <div class="login-form">
      <van-form @submit="handleSubmit">
        <van-cell-group inset>
          <van-field
            v-model="username"
            name="username"
            label="用户名"
            placeholder="请输入用户名"
            required
          />
          <van-field
            v-model="password"
            type="password"
            name="password"
            label="密码"
            placeholder="请输入密码"
            required
            show-password
          />
        </van-cell-group>

        <div class="form-actions">
          <van-checkbox v-model="remember">记住密码</van-checkbox>
          <span class="forgot-link">忘记密码？</span>
        </div>

        <van-button type="primary" native-type="submit" block round class="login-btn">登录</van-button>

        <div class="register-link">
          <span>还没有账号？</span>
          <span class="link" @click="$router.push('/register')">立即注册</span>
        </div>
      </van-form>
    </div>

    <div class="login-footer">
      <div class="footer-tips">
        <van-icon name="shield-o" size="14" />
        <span>登录即表示同意</span>
        <span class="link">《用户协议》</span>
        <span>和</span>
        <span class="link">《隐私政策》</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { showToast, showDialog } from 'vant';
import { useRoute, useRouter } from 'vue-router';
import { useUserStore } from '../stores/userStore';

const route = useRoute();
const router = useRouter();
const store = useUserStore();
const username = ref('');
const password = ref('');
const remember = ref(false);

const handleSubmit = async () => {
  if (!username.value || !password.value) {
    showToast('请输入用户名和密码');
    return;
  }

  const success = await store.login(username.value, password.value);
  if (success) {
    showDialog({
      title: '登录成功',
      message: `欢迎回来，${store.currentUser.username}`,
      showCancelButton: false,
    }).then(() => {
      const redirect = (route.query.redirect as string) || '/';
      router.push(redirect);
    });
  } else {
    showToast('用户名或密码错误');
  }
};
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  background: #f5f6f7;
  display: flex;
  flex-direction: column;
}

.login-header {
  padding: 60px 16px 40px;
  text-align: center;
}

.login-logo {
  width: 80px;
  height: 80px;
  border-radius: 16px;
  margin-bottom: 16px;
}

.login-header h1 {
  font-size: 28px;
  font-weight: 700;
  color: #111;
  margin: 0 0 8px;
}

.login-header p {
  font-size: 14px;
  color: #9ca3af;
  margin: 0;
}

.login-form {
  padding: 0 16px;
  flex: 1;
}

.form-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding: 0 4px;
}

.forgot-link {
  font-size: 13px;
  color: #e50914;
}

.login-btn {
  height: 48px;
  font-size: 16px;
  font-weight: 600;
  background: linear-gradient(135deg, #e50914 0%, #c40812 100%);
  border: none;
}

.register-link {
  text-align: center;
  margin-top: 20px;
  font-size: 14px;
  color: #6b7280;
}

.register-link .link {
  color: #e50914;
  margin-left: 4px;
}

.login-footer {
  padding: 24px 16px;
}

.footer-tips {
  display: flex;
  align-items: center;
  justify-content: center;
  flex-wrap: wrap;
  gap: 4px;
  font-size: 12px;
  color: #9ca3af;
}

.footer-tips .link {
  color: #e50914;
}
</style>
