import axios from "axios";

const API_BASE_URL = "http://localhost:8888";

const request = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

request.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

request.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    if (error.response && error.response.status === 401) {
      localStorage.removeItem("token");
      localStorage.removeItem("user");
      window.location.href = "/login";
    }
    return Promise.reject(error);
  }
);

export default request;

export const getImageUrl = (path: string | undefined | null): string => {
  if (!path) return "";
  if (path.startsWith("http")) return path;
  if (path.startsWith("/")) {
    return path;
  }
  return "/" + path;
};
