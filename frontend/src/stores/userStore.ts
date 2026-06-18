import { defineStore } from "pinia";
import { ref, computed } from "vue";
import { login as apiLogin, register as apiRegister } from "../api/auth";
import { getProducts, getProductById } from "../api/products";
import { getCategories } from "../api/categories";
import { getCart, addToCart, updateCart, deleteCartItem } from "../api/carts";
import { getOrders, getOrderById, createOrder as apiCreateOrder, payOrder as apiPayOrder, receiveOrder as apiReceiveOrder } from "../api/orders";
import { getAddresses, addAddress, updateAddress, deleteAddress } from "../api/addresses";
import { getCoupons } from "../api/coupons";
import { getFavorites, addFavorite, deleteFavorite } from "../api/favorites";

export const useUserStore = defineStore("user", () => {
  const currentUser = ref<any>(null);
  const token = ref<string | null>(localStorage.getItem("token"));
  
  const orderList = ref<any[]>([]);
  const cartList = ref<any[]>([]);
  const favoriteList = ref<any[]>([]);
  const couponList = ref<any[]>([]);
  const addressList = ref<any[]>([]);
  const productList = ref<any[]>([]);
  const categoryList = ref<any[]>([]);

  const allOrders = computed(() => orderList.value);
  const pendingOrders = computed(() => orderList.value.filter(o => o.status === "pending"));
  const shippedOrders = computed(() => orderList.value.filter(o => o.status === "paid"));
  const receivedOrders = computed(() => orderList.value.filter(o => o.status === "received" && !o.allReviewed));
  const unreviewedReceivedOrders = computed(() => orderList.value.filter(o => o.status === "received" && !o.allReviewed));

  const cartTotal = computed(() => {
    return cartList.value
      .filter(item => item.selected)
      .reduce((acc, item) => ({
        price: acc.price + item.price * item.quantity,
        count: acc.count + item.quantity,
      }), { price: 0, count: 0 });
  });

  const availableCoupons = computed(() => couponList.value.filter(c => !c.used));
  const usedCoupons = computed(() => couponList.value.filter(c => c.used));

  const defaultAddress = computed(() => addressList.value.find(a => a.is_default) || addressList.value[0]);

  const login = async (username: string, password: string) => {
    try {
      const result = await apiLogin({ username, password });
      if (result.success) {
        currentUser.value = result.data;
        token.value = result.data.token;
        localStorage.setItem("token", result.data.token);
        localStorage.setItem("user", JSON.stringify(result.data));
        return true;
      }
      return false;
    } catch (error) {
      console.error("Login failed:", error);
      return false;
    }
  };

  const register = async (username: string, password: string, email?: string) => {
    try {
      const result = await apiRegister({ username, password, email });
      if (result.success) {
        currentUser.value = result.data;
        token.value = result.data.token;
        localStorage.setItem("token", result.data.token);
        localStorage.setItem("user", JSON.stringify(result.data));
        return true;
      }
      return false;
    } catch (error) {
      console.error("Register failed:", error);
      return false;
    }
  };

  const logout = () => {
    currentUser.value = null;
    token.value = null;
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    orderList.value = [];
    cartList.value = [];
    favoriteList.value = [];
    couponList.value = [];
    addressList.value = [];
  };

  const fetchOrders = async () => {
    try {
      const result = await getOrders();
      if (result.success) {
        orderList.value = result.data;
      }
    } catch (error) {
      console.error("Failed to fetch orders:", error);
    }
  };

  const fetchCart = async () => {
    try {
      const result = await getCart();
      if (result.success) {
        cartList.value = result.data;
      }
    } catch (error) {
      console.error("Failed to fetch cart:", error);
    }
  };

  const fetchFavorites = async () => {
    try {
      const result = await getFavorites();
      if (result.success) {
        favoriteList.value = result.data;
      }
    } catch (error) {
      console.error("Failed to fetch favorites:", error);
    }
  };

  const fetchCoupons = async () => {
    try {
      const result = await getCoupons();
      if (result.success) {
        couponList.value = result.data;
      }
    } catch (error) {
      console.error("Failed to fetch coupons:", error);
    }
  };

  const fetchAddresses = async () => {
    try {
      const result = await getAddresses();
      if (result.success) {
        addressList.value = result.data;
      }
    } catch (error) {
      console.error("Failed to fetch addresses:", error);
    }
  };

  const fetchProducts = async (params?: { category_id?: number }) => {
    try {
      const result = await getProducts(params);
      if (result.success) {
        productList.value = result.data.list;
        return result.data;
      }
    } catch (error) {
      console.error("Failed to fetch products:", error);
    }
    return { list: [], total: 0 };
  };

  const fetchCategories = async () => {
    try {
      const result = await getCategories();
      if (result.success) {
        categoryList.value = result.data;
      }
    } catch (error) {
      console.error("Failed to fetch categories:", error);
    }
  };

  const confirmOrder = async (orderId: number) => {
    try {
      const result = await apiReceiveOrder(orderId);
      if (result.success) {
        await fetchOrders();
        return true;
      }
    } catch (error) {
      console.error("Failed to confirm order:", error);
    }
    return false;
  };

  const payForOrder = async (orderId: number) => {
    try {
      const result = await apiPayOrder(orderId);
      if (result.success) {
        await fetchOrders();
        return true;
      }
    } catch (error) {
      console.error("Failed to pay order:", error);
    }
    return false;
  };

  const submitOrder = async (address_id: number, items: { product_id: number; quantity: number }[]) => {
    try {
      const result = await apiCreateOrder({ address_id, items });
      if (result.success) {
        await fetchOrders();
        await fetchCart();
        return result.data.order_id;
      }
    } catch (error) {
      console.error("Failed to create order:", error);
    }
    return null;
  };

  const addProductToCart = async (product_id: number, quantity: number = 1) => {
    try {
      const result = await addToCart({ product_id, quantity });
      if (result.success) {
        await fetchCart();
        return true;
      }
    } catch (error) {
      console.error("Failed to add to cart:", error);
    }
    return false;
  };

  const changeCartQuantity = async (id: number, quantity: number) => {
    try {
      if (quantity <= 0) {
        await deleteCartItem(id);
      } else {
        await updateCart(id, { quantity });
      }
      await fetchCart();
      return true;
    } catch (error) {
      console.error("Failed to update cart:", error);
    }
    return false;
  };

  const removeCartItem = async (id: number) => {
    try {
      const result = await deleteCartItem(id);
      if (result.success) {
        await fetchCart();
        return true;
      }
    } catch (error) {
      console.error("Failed to remove cart item:", error);
    }
    return false;
  };

  const selectCartItem = async (id: number) => {
    try {
      const item = cartList.value.find(i => i.id === id);
      if (item) {
        await updateCart(id, { selected: !item.selected });
        await fetchCart();
      }
      return true;
    } catch (error) {
      console.error("Failed to select cart item:", error);
    }
    return false;
  };

  const selectAllCartItems = async (selected: boolean) => {
    try {
      await Promise.all(cartList.value.map(item => updateCart(item.id, { selected })));
      await fetchCart();
      return true;
    } catch (error) {
      console.error("Failed to select all cart items:", error);
    }
    return false;
  };

  const addFavoriteItem = async (product_id: number) => {
    try {
      const result = await addFavorite({ product_id });
      if (result.success) {
        await fetchFavorites();
        return true;
      }
    } catch (error) {
      console.error("Failed to add favorite:", error);
    }
    return false;
  };

  const removeFavoriteItem = async (id: number) => {
    try {
      const result = await deleteFavorite(id);
      if (result.success) {
        await fetchFavorites();
        return true;
      }
    } catch (error) {
      console.error("Failed to remove favorite:", error);
    }
    return false;
  };

  const checkFavorite = (productId: number) => {
    return favoriteList.value.some(f => f.product_id === productId);
  };

  const deleteAddressItem = async (id: number) => {
    try {
      const result = await deleteAddress(id);
      if (result.success) {
        await fetchAddresses();
        return true;
      }
    } catch (error) {
      console.error("Failed to delete address:", error);
    }
    return false;
  };

  const addAddressItem = async (data: { name: string; phone: string; province: string; city: string; district?: string; detail: string; is_default?: boolean }) => {
    try {
      const result = await addAddress(data);
      if (result.success) {
        await fetchAddresses();
        return true;
      }
    } catch (error) {
      console.error("Failed to add address:", error);
    }
    return false;
  };

  const updateAddressItem = async (id: number, data: { name?: string; phone?: string; province?: string; city?: string; district?: string; detail?: string; is_default?: boolean }) => {
    try {
      const result = await updateAddress(id, data);
      if (result.success) {
        await fetchAddresses();
        return true;
      }
    } catch (error) {
      console.error("Failed to update address:", error);
    }
    return false;
  };

  const initUser = () => {
    const savedUser = localStorage.getItem("user");
    if (savedUser) {
      currentUser.value = JSON.parse(savedUser);
    }
  };

  return {
    currentUser,
    token,
    orderList,
    cartList,
    favoriteList,
    couponList,
    addressList,
    productList,
    categoryList,
    allOrders,
    pendingOrders,
    shippedOrders,
    receivedOrders,
    cartTotal,
    availableCoupons,
    usedCoupons,
    defaultAddress,
    login,
    register,
    logout,
    fetchOrders,
    fetchCart,
    fetchFavorites,
    fetchCoupons,
    fetchAddresses,
    fetchProducts,
    fetchCategories,
    confirmOrder,
    payForOrder,
    submitOrder,
    addProductToCart,
    changeCartQuantity,
    removeCartItem,
    selectCartItem,
    selectAllCartItems,
    addFavoriteItem,
    removeFavoriteItem,
    checkFavorite,
    deleteAddressItem,
    addAddressItem,
    updateAddressItem,
    initUser,
  };
});
