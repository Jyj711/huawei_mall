content = """import request from "./request";

export const getFavorites = () => {
  return request.get("/api/favorites");
};

export const addFavorite = (data: { product_id: number }) => {
  return request.post("/api/favorites", data);
};

export const deleteFavorite = (id: number) => {
  return request.delete(`/api/favorites/${id}`);
};
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\frontend\src\api\favorites.ts", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
