const Router = require("@koa/router");
const { getDB } = require("../config/db");

const router = new Router({ prefix: "/api/categories" });

const toCamelCase = (obj) => {
  const result = {};
  for (const key in obj) {
    if (obj.hasOwnProperty(key)) {
      const camelKey = key.replace(/_([a-z])/g, (g) => g[1].toUpperCase());
      result[camelKey] = obj[key];
    }
  }
  return result;
};

router.get("/", async (ctx) => {
  try {
    const db = getDB();
    const [categories] = await db.query("SELECT * FROM categories");
    
    const camelCategories = categories.map(toCamelCase);
    const rootCategories = camelCategories.filter(c => c.parentId === null);
    rootCategories.forEach(cat => {
      cat.children = camelCategories.filter(c => c.parentId === cat.id);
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
    const [categories] = await db.query("SELECT * FROM categories WHERE id = ?", [ctx.params.id]);
    
    if (categories.length === 0) {
      ctx.status = 404;
      ctx.body = { success: false, message: "Category not found" };
      return;
    }
    
    ctx.body = { success: true, data: toCamelCase(categories[0]) };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Failed to get category" };
  }
});

module.exports = router;
