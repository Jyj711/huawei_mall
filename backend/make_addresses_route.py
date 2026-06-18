content = """const Router = require("@koa/router");
const pool = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/addresses" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const [rows] = await pool.execute(
      "SELECT id, name, phone, province, city, district, detail, is_default FROM addresses WHERE user_id = ?",
      [userId]
    );
    
    ctx.body = { success: true, data: rows };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get addresses" };
  }
});

router.post("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const { name, phone, province, city, district, detail, is_default = false } = ctx.request.body;
    
    if (!name || !phone || !province || !city || !detail) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Name, phone, province, city and detail are required" };
      return;
    }
    
    if (is_default) {
      await pool.execute("UPDATE addresses SET is_default = false WHERE user_id = ?", [userId]);
    }
    
    const [result] = await pool.execute(
      "INSERT INTO addresses (user_id, name, phone, province, city, district, detail, is_default) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
      [userId, name, phone, province, city, district, detail, is_default]
    );
    
    ctx.body = { success: true, data: { id: result.insertId } };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to add address" };
  }
});

router.put("/:id", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const { name, phone, province, city, district, detail, is_default } = ctx.request.body;
    
    const [address] = await pool.execute("SELECT user_id FROM addresses WHERE id = ?", [ctx.params.id]);
    
    if (address.length === 0 || address[0].user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Address not found" };
      return;
    }
    
    if (is_default) {
      await pool.execute("UPDATE addresses SET is_default = false WHERE user_id = ?", [userId]);
    }
    
    const updates = [];
    const params = [];
    
    if (name) { updates.push("name = ?"); params.push(name); }
    if (phone) { updates.push("phone = ?"); params.push(phone); }
    if (province) { updates.push("province = ?"); params.push(province); }
    if (city) { updates.push("city = ?"); params.push(city); }
    if (district) { updates.push("district = ?"); params.push(district); }
    if (detail) { updates.push("detail = ?"); params.push(detail); }
    if (is_default !== undefined) { updates.push("is_default = ?"); params.push(is_default); }
    
    params.push(ctx.params.id);
    
    await pool.execute(`UPDATE addresses SET ${updates.join(", ")} WHERE id = ?`, params);
    
    ctx.body = { success: true, message: "Address updated" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to update address" };
  }
});

router.delete("/:id", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const [address] = await pool.execute("SELECT user_id FROM addresses WHERE id = ?", [ctx.params.id]);
    
    if (address.length === 0 || address[0].user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Address not found" };
      return;
    }
    
    await pool.execute("DELETE FROM addresses WHERE id = ?", [ctx.params.id]);
    
    ctx.body = { success: true, message: "Address deleted" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to delete address" };
  }
});

module.exports = router;
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\backend\routes\addresses.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
