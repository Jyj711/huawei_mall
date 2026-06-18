content = """const Router = require("@koa/router");
const pool = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/favorites" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const [rows] = await pool.execute(`
      SELECT f.id, f.product_id, f.created_at,
             p.title, p.price, p.image
      FROM favorites f
      JOIN products p ON f.product_id = p.id
      WHERE f.user_id = ?
      ORDER BY f.created_at DESC
    `, [userId]);
    
    ctx.body = { success: true, data: rows };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get favorites" };
  }
});

router.post("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const { product_id } = ctx.request.body;
    
    if (!product_id) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Product ID is required" };
      return;
    }
    
    try {
      await pool.execute(
        "INSERT INTO favorites (user_id, product_id) VALUES (?, ?)",
        [userId, product_id]
      );
    } catch (error) {
      if (error.code === "ER_DUP_ENTRY") {
        ctx.body = { success: true, message: "Already in favorites" };
        return;
      }
      throw error;
    }
    
    ctx.body = { success: true, message: "Added to favorites" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to add to favorites" };
  }
});

router.delete("/:id", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const [favorite] = await pool.execute("SELECT user_id FROM favorites WHERE id = ?", [ctx.params.id]);
    
    if (favorite.length === 0 || favorite[0].user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Favorite not found" };
      return;
    }
    
    await pool.execute("DELETE FROM favorites WHERE id = ?", [ctx.params.id]);
    
    ctx.body = { success: true, message: "Removed from favorites" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to remove from favorites" };
  }
});

module.exports = router;
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\backend\routes\favorites.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
