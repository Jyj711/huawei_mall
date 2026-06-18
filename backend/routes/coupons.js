const Router = require("@koa/router");
const { getDB } = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/coupons" });

const toCamelCase = (obj) => {
  const result = {};
  for (const key in obj) {
    if (obj.hasOwnProperty(key)) {
      const camelKey = key.replace(/_([a-z])/g, (g) => g[1].toUpperCase());
      let value = obj[key];
      if (key === 'valid_until') {
        result['expireDate'] = value;
      } else {
        result[camelKey] = value;
      }
    }
  }
  return result;
};

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const db = getDB();
    
    const [coupons] = await db.query("SELECT * FROM coupons WHERE user_id = ?", [userId]);
    ctx.body = { success: true, data: coupons.map(toCamelCase) };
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
    
    const db = getDB();
    
    const [result] = await db.query(
      "INSERT INTO coupons (user_id, name, discount, min_amount, valid_until, used) VALUES (?, ?, ?, ?, ?, false)",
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
    const db = getDB();
    
    const [coupons] = await db.query("SELECT * FROM coupons WHERE id = ? AND user_id = ?", [ctx.params.id, userId]);
    
    if (coupons.length === 0) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Coupon not found" };
      return;
    }
    
    const coupon = coupons[0];
    
    if (coupon.used) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Coupon already used" };
      return;
    }
    
    await db.query("UPDATE coupons SET used = true WHERE id = ?", [coupon.id]);
    
    ctx.body = { success: true, message: "Coupon used" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to use coupon" };
  }
});

module.exports = router;