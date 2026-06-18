content = """import request from "./request";

export const getCoupons = () => {
  return request.get("/api/coupons");
};

export const addCoupon = (data: { name: string; discount: number; min_amount: number; valid_until: string }) => {
  return request.post("/api/coupons", data);
};

export const useCoupon = (id: number) => {
  return request.put(`/api/coupons/${id}/use`);
};
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\api\coupons.ts", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
