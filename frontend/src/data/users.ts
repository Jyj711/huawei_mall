import { MD5 } from 'crypto-js';

export interface User {
  id: number;
  username: string;
  password: string;
  email: string;
  phone: string;
  avatar: string;
  points: number;
  coupons: number;
}

const encryptPassword = (password: string): string => {
  return MD5(password + 'huawei_mall_salt').toString();
};

const defaultUsers: User[] = [
  {
    id: 1,
    username: 'admin',
    password: encryptPassword('123456'),
    email: 'admin@huawei.com',
    phone: '13800138000',
    avatar: '',
    points: 1258,
    coupons: 12,
  },
];

const users = JSON.parse(localStorage.getItem('hwUsers') || JSON.stringify(defaultUsers));

export const saveUsers = () => {
  localStorage.setItem('hwUsers', JSON.stringify(users));
};

export const register = (username: string, password: string, email: string, phone: string): boolean => {
  const existing = users.find((u: User) => u.username === username || u.phone === phone);
  if (existing) {
    return false;
  }
  users.push({
    id: Date.now(),
    username,
    password: encryptPassword(password),
    email,
    phone,
    avatar: '',
    points: 0,
    coupons: 0,
  });
  saveUsers();
  return true;
};

export const login = (username: string, password: string): User | null => {
  const encryptedPwd = encryptPassword(password);
  const user = users.find((u: User) => u.username === username && u.password === encryptedPwd);
  return user || null;
};

export const saveCurrentUser = (user: User | null) => {
  localStorage.setItem('hwCurrentUser', JSON.stringify(user));
};

export const getCurrentUser = (): User | null => {
  const user = localStorage.getItem('hwCurrentUser');
  return user ? JSON.parse(user) : null;
};

export const logout = () => {
  localStorage.removeItem('hwCurrentUser');
};
