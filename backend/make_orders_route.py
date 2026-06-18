content = """const Router = require("@koa/router");
const pool = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/orders" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const { status } = ctx.query;
    
    let query = `
      SELECT o.id, o.status, o.total_amount, o.created_at,
             a.name, a.phone, a.province, a.city, a.district, a.detail
      FROM orders o
      JOIN addresses a ON o.address_id = a.id
      WHERE o.user_id = ?
    `;
    const params = [userId];
    
    if (status) {
      query += " AND o.status = ?";
      params.push(status);
    }
    
    query += " ORDER BY o.created_at DESC";
    
    const [orders] = await pool.execute(query, params);
    
    const result = await Promise.all(orders.map(async (order) => {
      const [items] = await pool.execute(`
        SELECT oi.product_id, oi.quantity, oi.price,
               p.title, p.image
        FROM order_items oi
        JOIN products p ON oi.product_id = p.id
        WHERE oi.order_id = ?
      `, [order.id]);
      
      return {
        ...order,
        items
      };
    }));
    
    ctx.body = { success: true, data: result };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get orders" };
  }
});

router.get("/:id", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const [orders] = await pool.execute(`
      SELECT o.id, o.status, o.total_amount, o.created_at,
             a.name, a.phone, a.province, a.city, a.district, a.detail
      FROM orders o
      JOIN addresses a ON o.address_id = a.id
      WHERE o.id = ? AND o.user_id = ?
    `, [ctx.params.id, userId]);
    
    if (orders.length === 0) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Order not found" };
      return;
    }
    
    const order = orders[0];
    
    const [items] = await pool.execute(`
      SELECT oi.product_id, oi.quantity, oi.price,
             p.title, p.image
      FROM order_items oi
      JOIN products p ON oi.product_id = p.id
      WHERE oi.order_id = ?
    `, [ctx.params.id]);
    
    ctx.body = {
      success: true,
      data: {
        ...order,
        items
      }
    };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get order" };
  }
});

router.post("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const { address_id, items } = ctx.request.body;
    
    if (!address_id || !items || items.length === 0) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Address ID and items are required" };
      return;
    }
    
    const [address] = await pool.execute("SELECT id FROM addresses WHERE id = ? AND user_id = ?", [address_id, userId]);
    
    if (address.length === 0) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Address not found" };
      return;
    }
    
    let totalAmount = 0;
    
    for (const item of items) {
      const [product] = await pool.execute("SELECT price, stock FROM products WHERE id = ?", [item.product_id]);
      
      if (product.length === 0 || product[0].stock < item.quantity) {
        ctx.status = 400;
        ctx.body = { success: false, message: "Product out of stock" };
        return;
      }
      
      totalAmount += product[0].price * item.quantity;
    }
    
    const [orderResult] = await pool.execute(
      "INSERT INTO orders (user_id, address_id, total_amount) VALUES (?, ?, ?)",
      [userId, address_id, totalAmount]
    );
    
    const orderId = orderResult.insertId;
    
    for (const item of items) {
      const [product] = await pool.execute("SELECT price FROM products WHERE id = ?", [item.product_id]);
      
      await pool.execute(
        "INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (?, ?, ?, ?)",
        [orderId, item.product_id, item.quantity, product[0].price]
      );
      
      await pool.execute(
        "UPDATE products SET stock = stock - ?, sales = sales + ? WHERE id = ?",
        [item.quantity, item.quantity, item.product_id]
      );
    }
    
    await pool.execute("DELETE FROM carts WHERE user_id = ? AND product_id IN (?)", [userId, items.map(i => i.product_id)]);
    
    ctx.body = { success: true, data: { order_id: orderId } };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to create order" };
  }
});

router.post("/:id/pay", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const [orders] = await pool.execute("SELECT id, status FROM orders WHERE id = ? AND user_id = ?", [ctx.params.id, userId]);
    
    if (orders.length === 0) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Order not found" };
      return;
    }
    
    const order = orders[0];
    
    if (order.status !== "pending") {
      ctx.status = 400;
      ctx.body = { success: false, message: "Order cannot be paid" };
      return;
    }
    
    await pool.execute("UPDATE orders SET status = ? WHERE id = ?", ["paid", ctx.params.id]);
    
    ctx.body = { success: true, message: "Payment successful" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Payment failed" };
  }
});

router.post("/:id/receive", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const [orders] = await pool.execute("SELECT id, status FROM orders WHERE id = ? AND user_id = ?", [ctx.params.id, userId]);
    
    if (orders.length === 0) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Order not found" };
      return;
    }
    
    const order = orders[0];
    
    if (order.status !== "paid") {
      ctx.status = 400;
      ctx.body = { success: false, message: "Order cannot be received" };
      return;
    }
    
    await pool.execute("UPDATE orders SET status = ? WHERE id = ?", ["received", ctx.params.id]);
    
    ctx.body = { success: true, message: "Order received" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to receive order" };
  }
});

module.exports = router;
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\backend\routes\orders.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
