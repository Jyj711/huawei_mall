content = """<template>
  <div class="page address">
    <van-nav-bar title="Address" left-arrow @click="$router.back()" />
    <div v-if="store.addressList.length === 0" class="empty-state">
      <van-icon name="location-o" size="80" color="#ccc" />
      <p>No address</p>
      <van-button type="primary" round size="large" @click="showAddDialog">Add</van-button>
    </div>
    <div v-else class="address-list">
      <div v-for="addr in store.addressList" :key="addr.id" class="address-card">
        <div class="address-left">
          <div class="address-user">
            <span class="user-name">{{ addr.name }}</span>
            <span class="user-phone">{{ addr.phone }}</span>
          </div>
          <div v-if="addr.isDefault" class="default-tag">Default</div>
        </div>
        <div class="address-right">
          <div class="address-detail">{{ addr.province }}{{ addr.city }}{{ addr.district }}{{ addr.detail }}</div>
        </div>
        <div class="address-actions">
          <van-button size="small" type="default" @click="showEditDialog(addr)">Edit</van-button>
          <van-button size="small" type="danger" @click="handleDelete(addr.id)">Delete</van-button>
        </div>
      </div>
    </div>
    <div class="add-btn-container">
      <van-button type="primary" round size="large" @click="showAddDialog">Add Address</van-button>
    </div>
    <van-dialog v-model:show="showDialog" :title="dialogTitle" width="90%" @confirm="handleSave">
      <van-form @submit="handleSubmit">
        <van-field v-model="form.name" label="Name" placeholder="Name" />
        <van-field v-model="form.phone" label="Phone" placeholder="Phone" />
        <van-field v-model="form.province" label="Province" placeholder="Province" />
        <van-field v-model="form.city" label="City" placeholder="City" />
        <van-field v-model="form.district" label="District" placeholder="District" />
        <van-field v-model="form.detail" label="Detail" placeholder="Detail" />
        <van-cell-group>
          <van-cell title="Default">
            <van-switch v-model="form.isDefault" />
          </van-cell>
        </van-cell-group>
      </van-form>
    </van-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from "vue";
import { showDialog, showToast } from "vant";
import { useUserStore } from "../stores/userStore";
import type { Address } from "../data/addresses";

const store = useUserStore();
const showDialog = ref(false);
const dialogTitle = ref("Add");
const editingId = ref<number | null>(null);

const form = reactive({ name: "", phone: "", province: "", city: "", district: "", detail: "", isDefault: false });

const showAddDialog = () => { editingId.value = null; dialogTitle.value = "Add"; form.name = ""; form.phone = ""; form.province = ""; form.city = ""; form.district = ""; form.detail = ""; form.isDefault = false; showDialog.value = true; };

const showEditDialog = (addr: Address) => { editingId.value = addr.id; dialogTitle.value = "Edit"; form.name = addr.name; form.phone = addr.phone; form.province = addr.province; form.city = addr.city; form.district = addr.district; form.detail = addr.detail; form.isDefault = addr.isDefault; showDialog.value = true; };

const handleSave = () => {
  if (!form.name || !form.phone || !form.detail) { showToast("Fill all"); return; }
  if (editingId.value !== null) {
    const index = store.addressList.findIndex(a => a.id === editingId.value);
    if (index !== -1) { store.addressList[index] = { id: editingId.value, ...form }; }
    showToast("Updated");
  } else {
    const newAddr: Address = { id: Date.now(), ...form };
    store.addressList.push(newAddr);
    showToast("Added");
  }
  store.persistData();
  showDialog.value = false;
};

const handleDelete = (id: number) => {
  showDialog({ title: "Delete", message: "Confirm?" }).then(() => {
    store.addressList = store.addressList.filter(a => a.id !== id);
    store.persistData();
    showToast("Deleted");
  });
};

const handleSubmit = () => { handleSave(); };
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
</style>"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\views\Address.vue", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
