content = """import request from "./request";

export const getAddresses = () => {
  return request.get("/api/addresses");
};

export const addAddress = (data: { name: string; phone: string; province: string; city: string; district?: string; detail: string; is_default?: boolean }) => {
  return request.post("/api/addresses", data);
};

export const updateAddress = (id: number, data: { name?: string; phone?: string; province?: string; city?: string; district?: string; detail?: string; is_default?: boolean }) => {
  return request.put(`/api/addresses/${id}`, data);
};

export const deleteAddress = (id: number) => {
  return request.delete(`/api/addresses/${id}`);
};
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\api\addresses.ts", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
