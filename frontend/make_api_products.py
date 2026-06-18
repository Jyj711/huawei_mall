content = """import request from "./request";

export const getProducts = (params?: { category_id?: number; page?: number; pageSize?: number }) => {
  return request.get("/api/products", { params });
};

export const getProductById = (id: number) => {
  return request.get(`/api/products/${id}`);
};
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\api\products.ts", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
