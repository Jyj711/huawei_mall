const Router = require("@koa/router");
const { getDB } = require("../config/db");

const router = new Router({ prefix: "/api/products" });

const toCamelCase = (obj) => {
  const result = {};
  const numericFields = ['price', 'original_price', 'sales', 'rating', 'stock'];
  for (const key in obj) {
    if (obj.hasOwnProperty(key)) {
      const camelKey = key.replace(/_([a-z])/g, (g) => g[1].toUpperCase());
      let value = obj[key];
      if (numericFields.includes(key) && value !== null && value !== undefined) {
        value = parseFloat(value);
      }
      result[camelKey] = value;
    }
  }
  return result;
};

router.get("/", async (ctx) => {
  try {
    const { category_id, page = 1, pageSize = 20 } = ctx.query;
    const db = getDB();
    
    let query = "SELECT * FROM products";
    let params = [];
    
    if (category_id) {
      query += " WHERE category_id = ?";
      params.push(category_id);
    }
    
    const [products] = await db.query(query, params);
    const total = products.length;
    const start = (parseInt(page) - 1) * parseInt(pageSize);
    const list = products.slice(start, start + parseInt(pageSize)).map(toCamelCase);
    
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
    const [products] = await db.query("SELECT * FROM products WHERE id = ?", [ctx.params.id]);
    
    if (products.length === 0) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Product not found" };
      return;
    }
    
    const product = toCamelCase(products[0]);
    const [specs] = await db.query("SELECT * FROM product_specs WHERE product_id = ?", [products[0].id]);
    const [colors] = await db.query("SELECT color FROM product_colors WHERE product_id = ?", [products[0].id]);
    const [tags] = await db.query("SELECT tag FROM product_tags WHERE product_id = ?", [products[0].id]);
    
    ctx.body = {
      success: true,
      data: {
        ...product,
        specs: specs.map(toCamelCase),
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
