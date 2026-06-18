<template>
  <div class="page register-page">
    <nav class="register-nav">
      <van-nav-bar title="用户注册" left-text="返回" left-arrow @click-left="$router.back()" />
    </nav>

    <div class="register-form">
      <van-form @submit="handleSubmit">
        <van-cell-group inset>
          <van-field
            v-model="username"
            name="username"
            label="用户名"
            placeholder="请输入用户名"
            required
            maxlength="20"
          />
          <van-field
            v-model="password"
            type="password"
            name="password"
            label="密码"
            placeholder="请输入密码（6-20位）"
            required
            show-password
            maxlength="20"
          />
          <van-field
            v-model="confirmPassword"
            type="password"
            name="confirmPassword"
            label="确认密码"
            placeholder="请再次输入密码"
            required
            show-password
            maxlength="20"
          />
          <van-field
            v-model="phone"
            name="phone"
            label="手机号"
            placeholder="请输入手机号"
            required
            type="number"
            maxlength="11"
          />
          <van-field
            v-model="email"
            name="email"
            label="邮箱"
            placeholder="请输入邮箱（选填）"
            type="email"
          />
        </van-cell-group>

        <van-button type="primary" native-type="submit" block round class="register-btn">注册</van-button>

        <div class="login-link">
          <span>已有账号？</span>
          <span class="link" @click="$router.push('/login')">立即登录</span>
        </div>
      </van-form>
    </div>

    <div class="register-footer">
      <div class="footer-tips">
        <van-icon name="shield-o" size="14" />
        <span>注册即表示同意</span>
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
import { useRouter } from 'vue-router';
import { useUserStore } from '../stores/userStore';

const router = useRouter();
const store = useUserStore();
const username = ref('');
const password = ref('');
const confirmPassword = ref('');
const phone = ref('');
const email = ref('');

const handleSubmit = async () => {
  if (!username.value || !password.value || !confirmPassword.value || !phone.value) {
    showToast('请填写必填项');
    return;
  }

  if (password.value !== confirmPassword.value) {
    showToast('两次输入的密码不一致');
    return;
  }

  if (password.value.length < 6) {
    showToast('密码长度不能少于6位');
    return;
  }

  try {
    const success = await store.register(username.value, password.value, email.value);
    if (success) {
      showDialog({
        title: '注册成功',
        message: '恭喜您注册成功！',
        showCancelButton: false,
      }).then(() => {
        router.push('/');
      });
    } else {
      showToast('注册失败，请重试');
    }
  } catch (error: any) {
    showToast(error.message || '注册失败');
  }
};
</script>

<style scoped>
.register-page {
  min-height: 100vh;
  background: #f5f6f7;
}

.register-nav {
  background: #fff;
}

.register-form {
  padding: 20px 16px;
}

.register-btn {
  height: 48px;
  font-size: 16px;
  font-weight: 600;
  background: linear-gradient(135deg, #e50914 0%, #c40812 100%);
  border: none;
  margin-top: 12px;
}

.login-link {
  text-align: center;
  margin-top: 20px;
  font-size: 14px;
  color: #6b7280;
}

.login-link .link {
  color: #e50914;
  margin-left: 4px;
}

.register-footer {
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
