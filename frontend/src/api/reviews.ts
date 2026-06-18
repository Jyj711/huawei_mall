import request from "./request";

export const getReviews = (params?: { product_id?: number; user_id?: number }) => {
  return request.get("/api/reviews", { params });
};

export const createReview = (data: { order_id: number; product_id: number; rating: number; content: string }) => {
  return request.post("/api/reviews", data);
};

export const getReviewById = (id: number) => {
  return request.get(`/api/reviews/${id}`);
};
