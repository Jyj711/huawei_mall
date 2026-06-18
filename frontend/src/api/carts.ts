import request from "./request";

export const getCart = () => {
  return request.get("/api/carts");
};

export const addToCart = (data: { product_id: number; quantity?: number }) => {
  return request.post("/api/carts", data);
};

export const updateCart = (id: number, data: { quantity?: number; selected?: boolean }) => {
  return request.put(`/api/carts/${id}`, data);
};

export const deleteCartItem = (id: number) => {
  return request.delete(`/api/carts/${id}`);
};
