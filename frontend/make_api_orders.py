content = """import request from "./request";

export const getOrders = (params?: { status?: string }) => {
  return request.get("/api/orders", { params });
};

export const getOrderById = (id: number) => {
  return request.get(`/api/orders/${id}`);
};

export const createOrder = (data: { address_id: number; items: { product_id: number; quantity: number }[] }) => {
  return request.post("/api/orders", data);
};

export const payOrder = (id: number) => {
  return request.post(`/api/orders/${id}/pay`);
};

export const receiveOrder = (id: number) => {
  return request.post(`/api/orders/${id}/receive`);
};
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\api\orders.ts", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
