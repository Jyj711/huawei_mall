<template>
  <div class="page address">
    <van-nav-bar title="收货地址" left-arrow @click="$router.back()" />
    <div v-if="store.addressList.length === 0" class="empty-state">
      <van-icon name="location-o" size="80" color="#ccc" />
      <p>暂无收货地址</p>
      <van-button type="primary" round size="large" @click="showAddDialog">添加地址</van-button>
    </div>
    <div v-else class="address-list">
      <div v-for="addr in store.addressList" :key="addr.id" class="address-card" @click="selectAddress(addr)">
        <div class="address-left">
          <div class="address-user">
            <span class="user-name">{{ addr.name }}</span>
            <span class="user-phone">{{ addr.phone }}</span>
          </div>
          <div v-if="addr.is_default" class="default-tag">默认</div>
        </div>
        <div class="address-right">
          <div class="address-detail">{{ addr.province }}{{ addr.city }}{{ addr.district }}{{ addr.detail }}</div>
        </div>
        <div class="address-actions">
          <van-button size="small" type="default" @click.stop="showEditDialog(addr)">编辑</van-button>
          <van-button size="small" type="danger" @click.stop="handleDelete(addr.id)">删除</van-button>
        </div>
      </div>
    </div>
    <div class="add-btn-container">
      <van-button type="primary" round size="large" @click="showAddDialog">添加收货地址</van-button>
    </div>
    <van-dialog v-model:show="dialogVisible" :title="dialogTitle" width="90%" @confirm="handleSave">
      <van-form @submit="handleSubmit">
        <van-field v-model="form.name" label="收货人" placeholder="请输入收货人姓名" />
        <van-field v-model="form.phone" label="手机号" placeholder="请输入手机号" />
        <van-field v-model="form.province" label="省份" placeholder="请输入省份" />
        <van-field v-model="form.city" label="城市" placeholder="请输入城市" />
        <van-field v-model="form.district" label="区县" placeholder="请输入区县" />
        <van-field v-model="form.detail" label="详细地址" placeholder="请输入详细地址" />
        <van-cell-group>
          <van-cell title="设为默认">
            <van-switch v-model="form.is_default" />
          </van-cell>
        </van-cell-group>
      </van-form>
    </van-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from "vue";
import { useRouter } from 'vue-router';
import { showDialog as vantShowDialog, showToast } from "vant";
import { useUserStore } from "../stores/userStore";

const router = useRouter();
const store = useUserStore();
const dialogVisible = ref(false);
const dialogTitle = ref("添加");
const editingId = ref<number | null>(null);

const form = reactive({ name: "", phone: "", province: "", city: "", district: "", detail: "", is_default: false });

onMounted(async () => {
  await store.fetchAddresses();
});

const showAddDialog = () => { 
  editingId.value = null; 
  dialogTitle.value = "添加"; 
  form.name = ""; 
  form.phone = ""; 
  form.province = ""; 
  form.city = ""; 
  form.district = ""; 
  form.detail = ""; 
  form.is_default = false; 
  dialogVisible.value = true; 
};

const showEditDialog = (addr: any) => { 
  editingId.value = addr.id; 
  dialogTitle.value = "编辑"; 
  form.name = addr.name; 
  form.phone = addr.phone; 
  form.province = addr.province; 
  form.city = addr.city; 
  form.district = addr.district; 
  form.detail = addr.detail; 
  form.is_default = addr.is_default; 
  dialogVisible.value = true; 
};

const handleSave = async () => {
  if (!form.name || !form.phone || !form.province || !form.city || !form.detail) { 
    showToast("请填写完整信息"); 
    return; 
  }
  if (editingId.value !== null) {
    await store.updateAddressItem(editingId.value, form);
    showToast("更新成功");
  } else {
    await store.addAddressItem(form);
    showToast("添加成功");
  }
  dialogVisible.value = false;
};

const handleDelete = (id: number) => {
  vantShowDialog({ 
    title: "删除", 
    message: "确定删除该地址？" 
  }).then(async () => {
    await store.deleteAddressItem(id);
    showToast("删除成功");
  }).catch(() => {
    // 用户取消
  });
};

const handleSubmit = () => { handleSave(); };

const selectAddress = (addr: any) => {
  router.back();
};
</script>

<style scoped>
.address { min-height: 100vh; background: #f5f6f7; padding-bottom: 100px; }
.empty-state { display: flex; flex-direction: column; align-items: center; padding-top: 120px; }
.address-list { padding: 12px; }
.address-card { background: #fff; border-radius: 12px; padding: 16px; margin-bottom: 12px; }
.address-left { display: flex; align-items: center; gap: 12px; margin-bottom: 8px; }
.user-name { font-size: 16px; font-weight: 600; }
.user-phone { font-size: 14px; color: #6b7280; }
.default-tag { font-size: 12px; color: #e50914; background: rgba(229,9,20,0.08); padding: 2px 8px; border-radius: 4px; }
.address-detail { font-size: 14px; color: #374151; }
.address-actions { display: flex; justify-content: flex-end; gap: 12px; margin-top: 12px; }
.add-btn-container { position: fixed; bottom: 0; left: 0; right: 0; padding: 16px; background: #fff; }
</style>