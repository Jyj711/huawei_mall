content = """const Router = require("@koa/router");
const pool = require("../config/db");

const router = new Router({ prefix: "/api/products" });

router.get("/", async (ctx) => {
  try {
    const { category_id, page = 1, pageSize = 20 } = ctx.query;
    
    let query = "SELECT id, title, subtitle, price, original_price, image, category_id, series, sales, rating, stock FROM products";
    const params = [];
    
    if (category_id) {
      query += " WHERE category_id = ?";
      params.push(category_id);
    }
    
    query += " LIMIT ? OFFSET ?";
    params.push(parseInt(pageSize), (parseInt(page) - 1) * parseInt(pageSize));
    
    const [rows] = await pool.execute(query, params);
    
    const [countResult] = await pool.execute("SELECT COUNT(*) as total FROM products" + (category_id ? " WHERE category_id = ?" : ""), category_id ? [category_id] : []);
    
    ctx.body = {
      success: true,
      data: {
        list: rows,
        total: countResult[0].total,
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
    const [productRows] = await pool.execute(
      "SELECT id, title, subtitle, price, original_price, image, category_id, series, sales, rating, stock, description FROM products WHERE id = ?",
      [ctx.params.id]
    );
    
    if (productRows.length === 0) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Product not found" };
      return;
    }
    
    const product = productRows[0];
    
    const [specs] = await pool.execute("SELECT label, value FROM product_specs WHERE product_id = ?", [ctx.params.id]);
    const [colors] = await pool.execute("SELECT color FROM product_colors WHERE product_id = ?", [ctx.params.id]);
    const [tags] = await pool.execute("SELECT tag FROM product_tags WHERE product_id = ?", [ctx.params.id]);
    
    ctx.body = {
      success: true,
      data: {
        ...product,
        specs,
        colors: colors.map(c => c.color),
        tags: tags.map(t => t.tag)
      }
    };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get product" };
  }
});

module.exports = router;
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\backend\routes\products.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
