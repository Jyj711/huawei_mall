import request from "./request";

export const getProducts = (params?: { category_id?: number; page?: number; pageSize?: number }) => {
  return request.get("/api/products", { params });
};

export const getProductById = (id: number) => {
  return request.get(`/api/products/${id}`);
};
