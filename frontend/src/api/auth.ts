import request from "./request";

export const register = (data: { username: string; password: string; email?: string }) => {
  return request.post("/api/auth/register", data);
};

export const login = (data: { username: string; password: string }) => {
  return request.post("/api/auth/login", data);
};
