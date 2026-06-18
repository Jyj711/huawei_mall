import os

routes = {
    "categories": """const Router = require("@koa/router");
const { getDB } = require("../config/db");

const router = new Router({ prefix: "/api/categories" });

router.get("/", async (ctx) => {
  try {
    const db = getDB();
    const categories = db.data.categories;
    
    const rootCategories = categories.filter(c => c.parent_id === null);
    rootCategories.forEach(cat => {
      cat.children = categories.filter(c => c.parent_id === cat.id);
    });
    
    ctx.body = { success: true, data: rootCategories };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get categories" };
  }
});

router.get("/:id", async (ctx) => {
  try {
    const db = getDB();
    const category = db.data.categories.find(c => c.id === parseInt(ctx.params.id));
    
    if (!category) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Category not found" };
      return;
    }
    
    ctx.body = { success: true, data: category };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get category" };
  }
});

module.exports = router;
""",
    "products": """const Router = require("@koa/router");
const { getDB } = require("../config/db");

const router = new Router({ prefix: "/api/products" });

router.get("/", async (ctx) => {
  try {
    const { category_id, page = 1, pageSize = 20 } = ctx.query;
    const db = getDB();
    
    let products = db.data.products;
    
    if (category_id) {
      products = products.filter(p => p.category_id === parseInt(category_id));
    }
    
    const total = products.length;
    const start = (parseInt(page) - 1) * parseInt(pageSize);
    const list = products.slice(start, start + parseInt(pageSize));
    
    ctx.body = {
      success: true,
      data: {
        list,
        total,
        page: parseInt(page),
        pageSize: parseInt(pageSize)
      }
    };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get products" };
  }
});

router.get("/:id", async (ctx) => {
  try {
    const db = getDB();
    const product = db.data.products.find(p => p.id === parseInt(ctx.params.id));
    
    if (!product) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Product not found" };
      return;
    }
    
    const specs = db.data.product_specs.filter(s => s.product_id === product.id);
    const colors = db.data.product_colors.filter(c => c.product_id === product.id).map(c => c.color);
    const tags = db.data.product_tags.filter(t => t.product_id === product.id).map(t => t.tag);
    
    ctx.body = {
      success: true,
      data: {
        ...product,
        specs,
        colors,
        tags
      }
    };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get product" };
  }
});

module.exports = router;
""",
    "carts": """const Router = require("@koa/router");
const { getDB } = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/carts" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const db = getDB();
    
    const cartItems = db.data.carts
      .filter(c => c.user_id === userId)
      .map(c => {
        const product = db.data.products.find(p => p.id === c.product_id);
        return {
          ...c,
          title: product ? product.title : "",
          price: product ? product.price : 0,
          image: product ? product.image : "",
          stock: product ? product.stock : 0
        };
      });
    
    ctx.body = { success: true, data: cartItems };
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
    
    const db = getDB();
    const existing = db.data.carts.find(c => c.user_id === userId && c.product_id === product_id);
    
    if (existing) {
      existing.quantity += quantity;
    } else {
      db.data.carts.push({
        id: Date.now(),
        user_id: userId,
        product_id,
        quantity,
        selected: true
      });
    }
    
    await db.write();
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
    
    const db = getDB();
    const cart = db.data.carts.find(c => c.id === parseInt(ctx.params.id));
    
    if (!cart || cart.user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Cart item not found" };
      return;
    }
    
    if (quantity !== undefined) cart.quantity = quantity;
    if (selected !== undefined) cart.selected = selected;
    
    await db.write();
    ctx.body = { success: true, message: "Cart updated" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to update cart" };
  }
});

router.delete("/:id", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    
    const db = getDB();
    const index = db.data.carts.findIndex(c => c.id === parseInt(ctx.params.id));
    
    if (index === -1 || db.data.carts[index].user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Cart item not found" };
      return;
    }
    
    db.data.carts.splice(index, 1);
    await db.write();
    
    ctx.body = { success: true, message: "Cart item deleted" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to delete cart item" };
  }
});

module.exports = router;
""",
    "orders": """const Router = require("@koa/router");
const { getDB } = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/orders" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const { status } = ctx.query;
    const db = getDB();
    
    let orders = db.data.orders.filter(o => o.user_id === userId);
    
    if (status) {
      orders = orders.filter(o => o.status === status);
    }
    
    orders.sort((a, b) => new Date(b.created_at) - new Date(a.created_at));
    
    const result = orders.map(order => {
      const address = db.data.addresses.find(a => a.id === order.address_id);
      const items = db.data.order_items
        .filter(oi => oi.order_id === order.id)
        .map(oi => {
          const product = db.data.products.find(p => p.id === oi.product_id);
          return {
            ...oi,
            title: product ? product.title : "",
            image: product ? product.image : ""
          };
        });
      
      return {
        ...order,
        name: address ? address.name : "",
        phone: address ? address.phone : "",
        province: address ? address.province : "",
        city: address ? address.city : "",
        district: address ? address.district : "",
        detail: address ? address.detail : "",
        items
      };
    });
    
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
    
    const order = db.data.orders.find(o => o.id === parseInt(ctx.params.id) && o.user_id === userId);
    
    if (!order) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Order not found" };
      return;
    }
    
    const address = db.data.addresses.find(a => a.id === order.address_id);
    const items = db.data.order_items
      .filter(oi => oi.order_id === order.id)
      .map(oi => {
        const product = db.data.products.find(p => p.id === oi.product_id);
        return {
          ...oi,
          title: product ? product.title : "",
          image: product ? product.image : ""
        };
      });
    
    ctx.body = {
      success: true,
      data: {
        ...order,
        name: address ? address.name : "",
        phone: address ? address.phone : "",
        province: address ? address.province : "",
        city: address ? address.city : "",
        district: address ? address.district : "",
        detail: address ? address.detail : "",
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
    
    const db = getDB();
    const address = db.data.addresses.find(a => a.id === address_id && a.user_id === userId);
    
    if (!address) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Address not found" };
      return;
    }
    
    let totalAmount = 0;
    
    for (const item of items) {
      const product = db.data.products.find(p => p.id === item.product_id);
      
      if (!product || product.stock < item.quantity) {
        ctx.status = 400;
        ctx.body = { success: false, message: "Product out of stock" };
        return;
      }
      
      totalAmount += product.price * item.quantity;
    }
    
    const orderId = Date.now();
    
    db.data.orders.push({
      id: orderId,
      user_id: userId,
      address_id,
      status: "pending",
      total_amount: totalAmount,
      created_at: new Date().toISOString()
    });
    
    for (const item of items) {
      const product = db.data.products.find(p => p.id === item.product_id);
      
      db.data.order_items.push({
        id: Date.now(),
        order_id: orderId,
        product_id: item.product_id,
        quantity: item.quantity,
        price: product ? product.price : 0
      });
      
      if (product) {
        product.stock -= item.quantity;
        product.sales += item.quantity;
      }
    }
    
    db.data.carts = db.data.carts.filter(c => !items.some(i => i.product_id === c.product_id));
    
    await db.write();
    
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
    
    const order = db.data.orders.find(o => o.id === parseInt(ctx.params.id) && o.user_id === userId);
    
    if (!order) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Order not found" };
      return;
    }
    
    if (order.status !== "pending") {
      ctx.status = 400;
      ctx.body = { success: false, message: "Order cannot be paid" };
      return;
    }
    
    order.status = "paid";
    await db.write();
    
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
    
    const order = db.data.orders.find(o => o.id === parseInt(ctx.params.id) && o.user_id === userId);
    
    if (!order) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Order not found" };
      return;
    }
    
    if (order.status !== "paid") {
      ctx.status = 400;
      ctx.body = { success: false, message: "Order cannot be received" };
      return;
    }
    
    order.status = "received";
    await db.write();
    
    ctx.body = { success: true, message: "Order received" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to receive order" };
  }
});

module.exports = router;
""",
    "addresses": """const Router = require("@koa/router");
const { getDB } = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/addresses" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const db = getDB();
    
    const addresses = db.data.addresses.filter(a => a.user_id === userId);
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
      db.data.addresses.forEach(a => {
        if (a.user_id === userId) a.is_default = false;
      });
    }
    
    const newAddress = {
      id: Date.now(),
      user_id: userId,
      name,
      phone,
      province,
      city,
      district,
      detail,
      is_default
    };
    
    db.data.addresses.push(newAddress);
    await db.write();
    
    ctx.body = { success: true, data: { id: newAddress.id } };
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
    const address = db.data.addresses.find(a => a.id === parseInt(ctx.params.id));
    
    if (!address || address.user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Address not found" };
      return;
    }
    
    if (is_default) {
      db.data.addresses.forEach(a => {
        if (a.user_id === userId) a.is_default = false;
      });
      address.is_default = true;
    }
    
    if (name) address.name = name;
    if (phone) address.phone = phone;
    if (province) address.province = province;
    if (city) address.city = city;
    if (district) address.district = district;
    if (detail) address.detail = detail;
    
    await db.write();
    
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
    const index = db.data.addresses.findIndex(a => a.id === parseInt(ctx.params.id));
    
    if (index === -1 || db.data.addresses[index].user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Address not found" };
      return;
    }
    
    db.data.addresses.splice(index, 1);
    await db.write();
    
    ctx.body = { success: true, message: "Address deleted" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to delete address" };
  }
});

module.exports = router;
""",
    "coupons": """const Router = require("@koa/router");
const { getDB } = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/coupons" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const db = getDB();
    
    const coupons = db.data.coupons.filter(c => c.user_id === userId);
    ctx.body = { success: true, data: coupons };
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
    
    const newCoupon = {
      id: Date.now(),
      user_id: userId,
      name,
      discount,
      min_amount,
      valid_until,
      used: false
    };
    
    db.data.coupons.push(newCoupon);
    await db.write();
    
    ctx.body = { success: true, data: { id: newCoupon.id } };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to add coupon" };
  }
});

router.put("/:id/use", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const db = getDB();
    
    const coupon = db.data.coupons.find(c => c.id === parseInt(ctx.params.id));
    
    if (!coupon || coupon.user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Coupon not found" };
      return;
    }
    
    if (coupon.used) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Coupon already used" };
      return;
    }
    
    coupon.used = true;
    await db.write();
    
    ctx.body = { success: true, message: "Coupon used" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to use coupon" };
  }
});

module.exports = router;
""",
    "favorites": """const Router = require("@koa/router");
const { getDB } = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/favorites" });

router.get("/", authMiddleware, async (ctx) => {
  try {
    const userId = ctx.state.user.id;
    const db = getDB();
    
    const favorites = db.data.favorites
      .filter(f => f.user_id === userId)
      .map(f => {
        const product = db.data.products.find(p => p.id === f.product_id);
        return {
          ...f,
          title: product ? product.title : "",
          price: product ? product.price : 0,
          image: product ? product.image : ""
        };
      })
      .sort((a, b) => new Date(b.created_at) - new Date(a.created_at));
    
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
    const existing = db.data.favorites.find(f => f.user_id === userId && f.product_id === product_id);
    
    if (existing) {
      ctx.body = { success: true, message: "Already in favorites" };
      return;
    }
    
    db.data.favorites.push({
      id: Date.now(),
      user_id: userId,
      product_id,
      created_at: new Date().toISOString()
    });
    
    await db.write();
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
    const index = db.data.favorites.findIndex(f => f.id === parseInt(ctx.params.id));
    
    if (index === -1 || db.data.favorites[index].user_id !== userId) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Favorite not found" };
      return;
    }
    
    db.data.favorites.splice(index, 1);
    await db.write();
    
    ctx.body = { success: true, message: "Removed from favorites" };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to remove from favorites" };
  }
});

module.exports = router;
"""
}

for name, content in routes.items():
    filepath = rf"C:\Users\JYJ\Desktop\hauwei-mall\backend\routes\{name}.js"
    with open(filepath, "w", encoding="utf-8