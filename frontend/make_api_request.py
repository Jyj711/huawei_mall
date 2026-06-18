content = """import axios from "axios";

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
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\api\request.ts", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
