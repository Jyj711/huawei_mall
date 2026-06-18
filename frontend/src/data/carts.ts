export interface CartItem {
  id: number;
  productId: number;
  title: string;
  color: string;
  price: number;
  quantity: number;
  image: string;
  selected: boolean;
}

export const cartItems: CartItem[] = [
  { id: 1, productId: 1, title: 'nova 16 Ultra', color: '晨曦金', price: 4199, quantity: 1, image: '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png', selected: true },
  { id: 2, productId: 5, title: 'WATCH GT 4', color: '星空黑', price: 1499, quantity: 1, image: '/goods/428_428_162FFD53E0BD9BD021125F5296A50DC2.png', selected: false },
  { id: 3, productId: 6, title: 'FreeBuds 6', color: '陶瓷白', price: 899, quantity: 2, image: '/goods/428_428_2A62069271769EF152C076C2B4198DBE.png', selected: true },
];

export const addToCart = (productId: number, title: string, color: string, price: number, image: string): boolean => {
  const existing = cartItems.find(item => item.productId === productId && item.color === color);
  if (existing) {
    existing.quantity++;
    return true;
  }
  cartItems.push({
    id: Date.now(),
    productId,
    title,
    color,
    price,
    quantity: 1,
    image,
    selected: true,
  });
  return true;
};

export const updateCartQuantity = (id: number, quantity: number): boolean => {
  const item = cartItems.find(i => i.id === id);
  if (!item) return false;
  if (quantity <= 0) {
    removeFromCart(id);
  } else {
    item.quantity = quantity;
  }
  return true;
};

export const removeFromCart = (id: number): boolean => {
  const index = cartItems.findIndex(i => i.id === id);
  if (index === -1) return false;
  cartItems.splice(index, 1);
  return true;
};

export const toggleCartItem = (id: number): boolean => {
  const item = cartItems.find(i => i.id === id);
  if (!item) return false;
  item.selected = !item.selected;
  return true;
};

export const toggleAllCartItems = (selected: boolean): void => {
  cartItems.forEach(item => item.selected = selected);
};

export const getSelectedItems = (): CartItem[] => {
  return cartItems.filter(item => item.selected);
};

export const getCartTotal = (): { price: number; count: number } => {
  const selected = getSelectedItems();
  return selected.reduce((acc, item) => ({
    price: acc.price + item.price * item.quantity,
    count: acc.count + item.quantity,
  }), { price: 0, count: 0 });
};

export const clearSelectedItems = (): void => {
  const selectedIds = cartItems.filter(i => i.selected).map(i => i.id);
  selectedIds.forEach(id => removeFromCart(id));
};
