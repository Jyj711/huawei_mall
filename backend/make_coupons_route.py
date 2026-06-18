content = """const Router = require("@koa/router");
const pool = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/coupons" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const [rows] = await pool.execute(
      "SELECT id, name, discount, min_amount, valid_until, used FROM coupons WHERE user_id = ?",
      [userId]
    );
    
    ctx.body = { success: true, data: rows };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get coupons" };
  }
});

router.post("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const { name, discount, min_amount, valid_until } = ctx.request.body;
    
    if (!name || !discount || !min_amount || !valid_until) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Name, discount, min_amount and valid_until are required" };
      return;
    }
    
    const [result] = await pool.execute(
      "INSERT INTO coupons (user_id, name, discount, min_amount, valid_until) VALUES (?, ?, ?, ?, ?)",
      [userId, name, discount, min_amount, valid_until]
    );
    
    ctx.body = { success: true, data: { id: result.insertId } };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to add coupon" };
  }
});

router.put("/:id/use", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const [coupon] = await pool.execute("SELECT user_id, used FROM coupons WHERE id = ?", [ctx.params.id]);
    
    if (coupon.length === 0 || coupon[0].user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Coupon not found" };
      return;
    }
    
    if (coupon[0].used) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Coupon already used" };
      return;
    }
    
    await pool.execute("UPDATE coupons SET used = true WHERE id = ?", [ctx.params.id]);
    
    ctx.body = { success: true, message: "Coupon used" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to use coupon" };
  }
});

module.exports = router;
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\backend\routes\coupons.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
