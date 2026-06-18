const Router = require("@koa/router");
const { getDB } = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/addresses" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const db = getDB();
    
    const [addresses] = await db.query("SELECT * FROM addresses WHERE user_id = ?", [userId]);
    ctx.body = { success: true, data: addresses };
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
    
    const db = getDB();
    
    if (is_default) {
      await db.query("UPDATE addresses SET is_default = false WHERE user_id = ?", [userId]);
    }
    
    const [result] = await db.query(
      "INSERT INTO addresses (id, user_id, name, phone, province, city, district, detail, is_default) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
      [Date.now(), userId, name, phone, province, city, district, detail, is_default]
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
    
    const db = getDB();
    const [addresses] = await db.query("SELECT * FROM addresses WHERE id = ?", [ctx.params.id]);
    
    if (addresses.length === 0 || addresses[0].user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Address not found" };
      return;
    }
    
    if (is_default) {
      await db.query("UPDATE addresses SET is_default = false WHERE user_id = ?", [userId]);
    }
    
    await db.query(
      "UPDATE addresses SET name = COALESCE(?, name), phone = COALESCE(?, phone), province = COALESCE(?, province), city = COALESCE(?, city), district = COALESCE(?, district), detail = COALESCE(?, detail), is_default = COALESCE(?, is_default) WHERE id = ?",
      [name, phone, province, city, district, detail, is_default, ctx.params.id]
    );
    
    ctx.body = { success: true, message: "Address updated" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to update address" };
  }
});

router.delete("/:id", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const db = getDB();
    const [addresses] = await db.query("SELECT * FROM addresses WHERE id = ?", [ctx.params.id]);
    
    if (addresses.length === 0 || addresses[0].user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Address not found" };
      return;
    }
    
    await db.query("DELETE FROM addresses WHERE id = ?", [ctx.params.id]);
    
    ctx.body = { success: true, message: "Address deleted" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to delete address" };
  }
});

module.exports = router;