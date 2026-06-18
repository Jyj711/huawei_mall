import request from "./request";

export const getFavorites = () => {
  return request.get("/api/favorites");
};

export const addFavorite = (data: { product_id: number }) => {
  return request.post("/api/favorites", data);
};

export const deleteFavorite = (id: number) => {
  return request.delete(`/api/favorites/${id}`);
};
