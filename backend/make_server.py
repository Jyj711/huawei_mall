content = """const Koa = require("koa");
const Router = require("@koa/router");
const serve = require("koa-static");
const path = require("path");
const bodyParser = require("koa-bodyparser");
const cors = require("koa-cors");

const app = new Koa();
const PORT = process.env.PORT || 8888;

const STATIC_DIR = path.join(__dirname, "..", "static-images");

app.use(cors());
app.use(bodyParser());
app.use(serve(STATIC_DIR));

const authRouter = require("./routes/auth");
const categoriesRouter = require("./routes/categories");
const productsRouter = require("./routes/products");
const cartsRouter = require("./routes/carts");
const ordersRouter = require("./routes/orders");
const addressesRouter = require("./routes/addresses");
const couponsRouter = require("./routes/coupons");
const favoritesRouter = require("./routes/favorites");

app.use(authRouter.routes());
app.use(authRouter.allowedMethods());
app.use(categoriesRouter.routes());
app.use(categoriesRouter.allowedMethods());
app.use(productsRouter.routes());
app.use(productsRouter.allowedMethods());
app.use(cartsRouter.routes());
app.use(cartsRouter.allowedMethods());
app.use(ordersRouter.routes());
app.use(ordersRouter.allowedMethods());
app.use(addressesRouter.routes());
app.use(addressesRouter.allowedMethods());
app.use(couponsRouter.routes());
app.use(couponsRouter.allowedMethods());
app.use(favoritesRouter.routes());
app.use(favoritesRouter.allowedMethods());

app.listen(PORT, () => {
  console.log(`Koa server is running at http://localhost:${PORT}`);
  console.log(`Static files served from ${STATIC_DIR}`);
});
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\backend\server.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
