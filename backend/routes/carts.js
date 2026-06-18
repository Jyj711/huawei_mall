const Router = require("@koa/router");
const { getDB } = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/carts" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const db = getDB();
    const [carts] = await db.query(
      "SELECT c.*, p.title, p.image, p.price, p.original_price as originalPrice FROM carts c JOIN products p ON c.product_id = p.id WHERE c.user_id = ?",
      [ctx.state.user.id]
    );
    
    ctx.body = { success: true, data: carts };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "获取购物车失败" };
  }
});

router.post("/", authMiddleware, async (ctx) => {
  try {
    const { product_id, quantity = 1 } = ctx.request.body;
    
    if (!product_id) {
      ctx.status = 400;
      ctx.body = { success: false, message: "缺少必要参数" };
      return;
    }
    
    const db = getDB();
    const [existing] = await db.query("SELECT * FROM carts WHERE user_id = ? AND product_id = ?", [ctx.state.user.id, product_id]);
    
    if (existing.length > 0) {
      await db.query("UPDATE carts SET quantity = quantity + ? WHERE id = ?", [quantity, existing[0].id]);
    } else {
      const newId = Date.now();
      await db.query("INSERT INTO carts (id, user_id, product_id, quantity, selected) VALUES (?, ?, ?, ?, 1)", [newId, ctx.state.user.id, product_id, quantity]);
    }
    
    ctx.body = { success: true, message: "添加成功" };
  } catch (error) {
    console.error('Add to cart error:', error);
    ctx.status = 500;
    ctx.body = { success: false, message: "添加购物车失败: " + error.message };
  }
});

router.put("/:id", authMiddleware, async (ctx) => {
  try {
    const { quantity } = ctx.request.body;
    
    const db = getDB();
    await db.query("UPDATE carts SET quantity = ? WHERE id = ? AND user_id = ?", [quantity, ctx.params.id, ctx.state.user.id]);
    
    ctx.body = { success: true, message: "更新成功" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "更新购物车失败" };
  }
});

router.delete("/:id", authMiddleware, async (ctx) => {
  try {
    const db = getDB();
    await db.query("DELETE FROM carts WHERE id = ? AND user_id = ?", [ctx.params.id, ctx.state.user.id]);
    
    ctx.body = { success: true, message: "删除成功" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "删除购物车失败" };
  }
});

module.exports = router;