const fs = require('fs');

const routes = {
  'categories': const Router = require('@koa/router');
const { getDB } = require('../config/db');

const router = new Router({ prefix: '/api/categories' });

router.get('/', async (ctx) => {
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
    ctx.body = { success: false, message: 'Failed to get categories' };
  }
});

router.get('/:id', async (ctx) => {
  try {
    const db = getDB();
    const category = db.data.categories.find(c => c.id === parseInt(ctx.params.id));
    if (!category) {
      ctx.status = 404;
      ctx.body = { success: false, message: 'Category not found' };
      return;
    }
    ctx.body = { success: true, data: category };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: 'Failed to get category' };
  }
});

module.exports = router;
,
  'products': const Router = require('@koa/router');
const { getDB } = require('../config/db');

const router = new Router({ prefix: '/api/products' });

router.get('/', async (ctx) => {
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
    ctx.body = { success: true, data: { list, total, page: parseInt(page), pageSize: parseInt(pageSize) } };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: 'Failed to get products' };
  }
});

router.get('/:id', async (ctx) => {
  try {
    const db = getDB();
    const product = db.data.products.find(p => p.id === parseInt(ctx.params.id));
    if (!product) {
      ctx.status = 404;
      ctx.body = { success: false, message: 'Product not found' };
      return;
    }
    const specs = db.data.product_specs.filter(s => s.product_id === product.id);
    const colors = db.data.product_colors.filter(c => c.product_id === product.id).map(c => c.color);
    const tags = db.data.product_tags.filter(t => t.product_id === product.id).map(t => t.tag);
    ctx.body = { success: true, data: { ...product, specs, colors, tags } };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: 'Failed to get product' };
  }
});

module.exports = router;
,
};

Object.keys(routes).forEach(name => {
  fs.writeFileSync('routes/' + name + '.js', routes[name], 'utf8');
  console.log('Updated ' + name + '.js');
});

console.log('Done!');

