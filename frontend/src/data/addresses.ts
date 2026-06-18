export interface Address {
  id: number;
  name: string;
  phone: string;
  province: string;
  city: string;
  district: string;
  detail: string;
  isDefault: boolean;
}

export const addresses: Address[] = [
  {
    id: 1,
    name: '张三',
    phone: '138****8888',
    province: '北京市',
    city: '北京市',
    district: '朝阳区',
    detail: '建国路88号SOHO现代城A座1201室',
    isDefault: true,
  },
  {
    id: 2,
    name: '李四',
    phone: '139****9999',
    province: '上海市',
    city: '上海市',
    district: '浦东新区',
    detail: '陆家嘴环路1000号恒生银行大厦28层',
    isDefault: false,
  },
  {
    id: 3,
    name: '王五',
    phone: '137****7777',
    province: '广东省',
    city: '深圳市',
    district: '南山区',
    detail: '科技园南区深南大道9999号华润大厦',
    isDefault: false,
  },
];

export const getAddresses = (): Address[] => addresses;

export const getDefaultAddress = (): Address | undefined => addresses.find(a => a.isDefault);

export const addAddress = (address: Omit<Address, 'id'>): Address => {
  const newAddress: Address = { ...address, id: Date.now() };
  addresses.push(newAddress);
  return newAddress;
};

export const updateAddress = (id: number, updates: Partial<Address>): boolean => {
  const index = addresses.findIndex(a => a.id === id);
  if (index === -1) return false;
  addresses[index] = { ...addresses[index], ...updates };
  return true;
};

export const deleteAddress = (id: number): boolean => {
  const index = addresses.findIndex(a => a.id === id);
  if (index === -1) return false;
  addresses.splice(index, 1);
  return true;
}