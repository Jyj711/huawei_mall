const Router = require("@koa/router");
const { getDB } = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/orders" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const { status } = ctx.query;
    const db = getDB();
    
    let query = "SELECT * FROM orders WHERE user_id = ?";
    let params = [userId];
    
    if (status) {
      query += " AND status = ?";
      params.push(status);
    }
    
    query += " ORDER BY created_at DESC";
    
    const [orders] = await db.query(query, params);
    
    const result = [];
    for (const order of orders) {
      const [addresses] = await db.query("SELECT * FROM addresses WHERE id = ?", [order.address_id]);
      const [items] = await db.query(
        "SELECT oi.*, p.image AS product_image, p.title AS product_title FROM order_items oi LEFT JOIN products p ON oi.product_id = p.id WHERE oi.order_id = ?",
        [order.id]
      );
      const [reviewedRows] = await db.query(
        "SELECT product_id FROM reviews WHERE order_id = ? AND user_id = ?",
        [order.id, userId]
      );
      const reviewedProductIds = reviewedRows.map(r => r.product_id);
      
      const address = addresses[0] || {};
      
      const mergedItems = items.map(it => ({
        ...it,
        image: it.image || it.product_image || "",
        title: it.title || it.product_title || "商品",
        reviewed: reviewedProductIds.includes(it.product_id)
      }));
      
      const allReviewed = mergedItems.length > 0 && mergedItems.every(it => it.reviewed);
      
      result.push({
        ...order,
        name: address.name || "",
        phone: address.phone || "",
        province: address.province || "",
        city: address.city || "",
        district: address.district || "",
        detail: address.detail || "",
        items: mergedItems,
        allReviewed
      });
    }
    
    ctx.body = { success: true, data: result };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get orders" };
  }
});

router.get("/:id", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const db = getDB();
    
    const [orders] = await db.query("SELECT * FROM orders WHERE id = ? AND user_id = ?", [ctx.params.id, userId]);
    
    if (orders.length === 0) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Order not found" };
      return;
    }
    
    const order = orders[0];
    const [addresses] = await db.query("SELECT * FROM addresses WHERE id = ?", [order.address_id]);
    const [items] = await db.query(
      "SELECT oi.*, p.image AS product_image, p.title AS product_title FROM order_items oi LEFT JOIN products p ON oi.product_id = p.id WHERE oi.order_id = ?",
      [order.id]
    );
    const [reviewedRows] = await db.query(
      "SELECT product_id FROM reviews WHERE order_id = ? AND user_id = ?",
      [order.id, userId]
    );
    const reviewedProductIds = reviewedRows.map(r => r.product_id);
    
    const address = addresses[0] || {};
    
    const mergedItems = items.map(it => ({
      ...it,
      image: it.image || it.product_image || "",
      title: it.title || it.product_title || "商品",
      reviewed: reviewedProductIds.includes(it.product_id)
    }));
    
    const allReviewed = mergedItems.length > 0 && mergedItems.every(it => it.reviewed);
    
    ctx.body = {
      success: true,
      data: {
        ...order,
        name: address.name || "",
        phone: address.phone || "",
        province: address.province || "",
        city: address.city || "",
        district: address.district || "",
        detail: address.detail || "",
        items: mergedItems,
        allReviewed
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
    
    const db = getDB();
    const [addresses] = await db.query("SELECT * FROM addresses WHERE id = ? AND user_id = ?", [address_id, userId]);
    
    if (addresses.length === 0) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Address not found" };
      return;
    }
    
    let totalAmount = 0;
    
    for (const item of items) {
      const [products] = await db.query("SELECT * FROM products WHERE id = ?", [item.product_id]);
      
      if (products.length === 0 || products[0].stock < item.quantity) {
        ctx.status = 400;
        ctx.body = { success: false, message: "Product out of stock" };
        return;
      }
      
      totalAmount += products[0].price * item.quantity;
    }
    
    const orderId = Date.now();
    
    await db.query(
      "INSERT INTO orders (id, user_id, address_id, status, total_amount) VALUES (?, ?, ?, 'pending', ?)",
      [orderId, userId, address_id, totalAmount]
    );
    
    for (const item of items) {
      const [products] = await db.query("SELECT * FROM products WHERE id = ?", [item.product_id]);
      const product = products[0];
      
      await db.query(
        "INSERT INTO order_items (id, order_id, product_id, quantity, price, image, title) VALUES (?, ?, ?, ?, ?, ?, ?)",
        [Date.now() + Math.floor(Math.random() * 1000), orderId, item.product_id, item.quantity, product.price, product.image, product.title]
      );
      
      await db.query("UPDATE products SET stock = stock - ?, sales = sales + ? WHERE id = ?", [item.quantity, item.quantity, item.product_id]);
    }
    
    await db.query("DELETE FROM carts WHERE user_id = ? AND product_id IN (?)", [userId, items.map(i => i.product_id)]);
    
    ctx.body = { success: true, data: { order_id: orderId } };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to create order" };
  }
});

router.post("/:id/pay", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const db = getDB();
    
    const [orders] = await db.query("SELECT * FROM orders WHERE id = ? AND user_id = ?", [ctx.params.id, userId]);
    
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
    
    await db.query("UPDATE orders SET status = 'paid' WHERE id = ?", [order.id]);
    
    ctx.body = { success: true, message: "Payment successful" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Payment failed" };
  }
});

router.post("/:id/receive", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const db = getDB();
    
    const [orders] = await db.query("SELECT * FROM orders WHERE id = ? AND user_id = ?", [ctx.params.id, userId]);
    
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
    
    await db.query("UPDATE orders SET status = 'received' WHERE id = ?", [order.id]);
    
    ctx.body = { success: true, message: "Order received" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to receive order" };
  }
});

module.exports = router;