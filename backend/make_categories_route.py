content = """const Router = require("@koa/router");
const pool = require("../config/db");

const router = new Router({ prefix: "/api/categories" });

router.get("/", async (ctx) => {
  try {
    const [rows] = await pool.execute("SELECT id, name, icon, parent_id FROM categories");
    
    const categories = rows.map(row => ({
      id: row.id,
      name: row.name,
      icon: row.icon,
      parent_id: row.parent_id
    }));
    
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
    const [rows] = await pool.execute("SELECT id, name, icon, parent_id FROM categories WHERE id = ?", [ctx.params.id]);
    
    if (rows.length === 0) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Category not found" };
      return;
    }
    
    ctx.body = { success: true, data: rows[0] };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get category" };
  }
});

module.exports = router;
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\backend\routes\categories.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
