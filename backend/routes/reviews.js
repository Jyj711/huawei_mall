const Router = require("@koa/router");
const { getDB } = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/reviews" });

router.get("/", async (ctx) => {
  try {
    const db = getDB();
    const { product_id, user_id } = ctx.query;
    
    let query = "SELECT * FROM reviews";
    let params = [];
    
    if (product_id) {
      query += " WHERE product_id = ?";
      params.push(product_id);
    }
    if (user_id) {
      query += product_id ? " AND" : " WHERE";
      query += " user_id = ?";
      params.push(user_id);
    }
    
    const [reviews] = await db.query(query, params);
    
    ctx.body = {
      success: true,
      data: reviews
    };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get reviews" };
  }
});

router.post("/", authMiddleware, async (ctx) => {
  try {
    const { order_id, product_id, rating, content } = ctx.request.body;
    
    if (!order_id || !product_id || !rating || !content) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Missing required parameters" };
      return;
    }
    
    const db = getDB();
    
    const [result] = await db.query(
      "INSERT INTO reviews (id, user_id, order_id, product_id, rating, content) VALUES (?, ?, ?, ?, ?, ?)",
      [Date.now(), ctx.state.user.id, order_id, product_id, rating, content]
    );
    
    const [reviews] = await db.query("SELECT * FROM reviews WHERE id = ?", [result.insertId]);
    
    ctx.body = {
      success: true,
      data: reviews[0]
    };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to create review" };
  }
});

router.get("/:id", async (ctx) => {
  try {
    const db = getDB();
    const [reviews] = await db.query("SELECT * FROM reviews WHERE id = ?", [ctx.params.id]);
    
    if (reviews.length === 0) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Review not found" };
      return;
    }
    
    ctx.body = {
      success: true,
      data: reviews[0]
    };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get review" };
  }
});

module.exports = router;