const Router = require("@koa/router");
const { getDB } = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/favorites" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const db = getDB();
    
    const [favorites] = await db.query("SELECT f.*, p.title, p.price, p.image FROM favorites f JOIN products p ON f.product_id = p.id WHERE f.user_id = ? ORDER BY f.created_at DESC", [userId]);
    
    ctx.body = { success: true, data: favorites };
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
    
    const db = getDB();
    const [existing] = await db.query("SELECT * FROM favorites WHERE user_id = ? AND product_id = ?", [userId, product_id]);
    
    if (existing.length > 0) {
      ctx.body = { success: true, message: "Already in favorites" };
      return;
    }
    
    await db.query("INSERT INTO favorites (id, user_id, product_id) VALUES (?, ?, ?)", [Date.now(), userId, product_id]);
    
    ctx.body = { success: true, message: "Added to favorites" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to add to favorites" };
  }
});

router.delete("/:id", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const db = getDB();
    const [favorites] = await db.query("SELECT * FROM favorites WHERE id = ?", [ctx.params.id]);
    
    if (favorites.length === 0 || favorites[0].user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Favorite not found" };
      return;
    }
    
    await db.query("DELETE FROM favorites WHERE id = ?", [ctx.params.id]);
    
    ctx.body = { success: true, message: "Removed from favorites" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to remove from favorites" };
  }
});

module.exports = router;