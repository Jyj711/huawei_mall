content = """import request from "./request";

export const getCategories = () => {
  return request.get("/api/categories");
};

export const getCategoryById = (id: number) => {
  return request.get(`/api/categories/${id}`);
};
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\api\categories.ts", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
