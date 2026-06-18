import { defineStore } from 'pinia';
import axios from 'axios';

type Item = {
  id: number;
  name: string;
  price: number;
};

type Category = {
  id: number;
  name: string;
  description: string;
  items: Item[];
};

type CategoryState = {
  categories: Category[];
  activeCategory: Category | null;
  loading: boolean;
  error: string | null;
};

export const useCategoryStore = defineStore('category', {
  state: (): CategoryState => ({
    categories: [],
    activeCategory: null,
    loading: false,
    error: null,
  }),
  actions: {
    async fetchCategories() {
      this.loading = true;
      this.error = null;
      try {
        const response = await axios.get('/api/categories');
        this.categories = response.data.data;
      } catch (error) {
        this.error = '分类加载失败';
      } finally {
        this.loading = false;
      }
    },
    async fetchCategory(id: number) {
      this.loading = true;
      this.error = null;
      try {
        const response = await axios.get(`/api/categories/${id}`);
        this.activeCategory = response.data.data;
      } catch (error) {
        this.error = '分类详情加载失败';
      } finally {
        this.loading = false;
      }
    },
  },
});
