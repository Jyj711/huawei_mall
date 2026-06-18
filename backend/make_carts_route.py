content = """const Router = require("@koa/router");
const pool = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/carts" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const [rows] = await pool.execute(`
      SELECT c.id, c.product_id, c.quantity, c.selected, 
             p.title, p.price, p.image, p.stock
      FROM carts c
      JOIN products p ON c.product_id = p.id
      WHERE c.user_id = ?
    `, [userId]);
    
    ctx.body = { success: true, data: rows };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get cart" };
  }
});

router.post("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const { product_id, quantity = 1 } = ctx.request.body;
    
    if (!product_id) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Product ID is required" };
      return;
    }
    
    const [existing] = await pool.execute(
      "SELECT id, quantity FROM carts WHERE user_id = ? AND product_id = ?",
      [userId, product_id]
    );
    
    if (existing.length > 0) {
      await pool.execute(
        "UPDATE carts SET quantity = quantity + ? WHERE id = ?",
        [quantity, existing[0].id]
      );
    } else {
      await pool.execute(
        "INSERT INTO carts (user_id, product_id, quantity) VALUES (?, ?, ?)",
        [userId, product_id, quantity]
      );
    }
    
    ctx.body = { success: true, message: "Added to cart" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to add to cart" };
  }
});

router.put("/:id", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const { quantity, selected } = ctx.request.body;
    
    const [cart] = await pool.execute("SELECT user_id FROM carts WHERE id = ?", [ctx.params.id]);
    
    if (cart.length === 0 || cart[0].user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Cart item not found" };
      return;
    }
    
    const updates = [];
    const params = [];
    
    if (quantity !== undefined) {
      updates.push("quantity = ?");
      params.push(quantity);
    }
    if (selected !== undefined) {
      updates.push("selected = ?");
      params.push(selected);
    }
    
    params.push(ctx.params.id);
    
    await pool.execute(`UPDATE carts SET ${updates.join(", ")} WHERE id = ?`, params);
    
    ctx.body = { success: true, message: "Cart updated" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to update cart" };
  }
});

router.delete("/:id", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const [cart] = await pool.execute("SELECT user_id FROM carts WHERE id = ?", [ctx.params.id]);
    
    if (cart.length === 0 || cart[0].user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Cart item not found" };
      return;
    }
    
    await pool.execute("DELETE FROM carts WHERE id = ?", [ctx.params.id]);
    
    ctx.body = { success: true, message: "Cart item deleted" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to delete cart item" };
  }
});

module.exports = router;
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\backend\routes\carts.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
