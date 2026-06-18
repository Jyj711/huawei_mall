const Koa = require('koa');
const Router = require('@koa/router');
const serve = require('koa-static');
const path = require('path');

const app = new Koa();
const router = new Router();
const categories = require('./data/categories.json');

const STATIC_DIR = path.join(__dirname, 'static-images');
const PORT = process.env.PORT || 8888;

app.use(serve(STATIC_DIR));

router.get('/api/categories', (ctx) => {
  ctx.body = {
    success: true,
    data: categories,
  };
});

router.get('/api/categories/:id', (ctx) => {
  const category = categories.find((item) => item.id === Number(ctx.params.id));
  if (!category) {
    ctx.status = 404;
    ctx.body = {
      success: false,
      message: '分类未找到',
    };
    return;
  }

  ctx.body = {
    success: true,
    data: category,
  };
});

app.use(router.routes());
app.use(router.allowedMethods());

app.listen(PORT, () => {
  console.log(`Koa server is running at http://localhost:${PORT}`);
  console.log(`Static files served from /`);
  console.log(`Category API available at /api/categories`);
});
