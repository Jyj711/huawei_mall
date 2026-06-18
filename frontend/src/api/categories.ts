import request from "./request";

export const getCategories = () => {
  return request.get("/api/categories");
};

export const getCategoryById = (id: number) => {
  return request.get(`/api/categories/${id}`);
};
