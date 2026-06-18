export interface OrderItem {
  id: number;
  productId: number;
  title: string;
  color: string;
  price: number;
  quantity: number;
  image: string;
}

export interface Order {
  id: string;
  status: 'pending' | 'shipped' | 'received';
  statusText: string;
  createTime: string;
  payment: string;
  totalPrice: number;
  totalCount: number;
  items: OrderItem[];
  addressId: number;
}

export const orders: Order[] = [
  {
    id: '2026061700001',
    status: 'pending',
    statusText: '待支付',
    createTime: '2026-06-17 14:30:00',
    payment: '在线支付',
    totalPrice: 5698,
    totalCount: 2,
    addressId: 1,
    items: [
      { id: 1, productId: 1, title: 'nova 16 Ultra', color: '晨曦金', price: 4199, quantity: 1, image: '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png' },
      { id: 5, productId: 5, title: 'WATCH GT 4', color: '星空黑', price: 1499, quantity: 1, image: '/goods/428_428_162FFD53E0BD9BD021125F5296A50DC2.png' },
    ],
  },
  {
    id: '2026061500002',
    status: 'shipped',
    statusText: '已发货',
    createTime: '2026-06-15 10:20:00',
    payment: '在线支付',
    totalPrice: 899,
    totalCount: 1,
    addressId: 1,
    items: [
      { id: 6, productId: 6, title: 'FreeBuds 6', color: '陶瓷白', price: 899, quantity: 1, image: '/goods/428_428_2A62069271769EF152C076C2B4198DBE.png' },
    ],
  },
  {
    id: '2026061000003',
    status: 'received',
    statusText: '已收货',
    createTime: '2026-06-10 09:15:00',
    payment: '在线支付',
    totalPrice: 2599,
    totalCount: 1,
    addressId: 2,
    items: [
      { id: 8, productId: 8, title: 'MatePad 11', color: '曜石灰', price: 2599, quantity: 1, image: '/goods/428_428_64C58FB8D8288D251CB84FEF30871DF0.png' },
    ],
  },
];

export const updateOrderStatus = (id: string, status: 'pending' | 'shipped' | 'received'): boolean => {
  const order = orders.find(o => o.id === id);
  if (!order) return false;
  order.status = status;
  switch (status) {
    case 'pending': order.statusText = '待支付'; break;
    case 'shipped': order.statusText = '已发货'; break;
    case 'received': order.statusText = '已收货'; break;
  }
  return true;
};

export const addOrder = (order: Omit<Order, 'id'>): Order => {
  const newOrder: Order = {
    ...order,
    id: '2026' + Date.now().toString().slice(-8),
  };
  orders.push(newOrder);
  return newOrder;
};

export const getOrdersByStatus = (status?: string): Order[] => {
  if (!status || status === 'all') return orders;
  return orders.filter(o => o.status === status);
};
