const Router = require("@koa/router");
const bcrypt = require("bcryptjs");
const jwt = require("jsonwebtoken");
const { getDB } = require("../config/db");
const { authMiddleware } = require("../middleware/auth");

const router = new Router({ prefix: "/api/auth" });

router.post("/register", async (ctx) => {
  try {
    const { username, password, email } = ctx.request.body;

    if (!username || !password) {
      ctx.status = 400;
      ctx.body = { success: false, message: "缺少必要参数" };
      return;
    }

    const db = getDB();
    let query = "SELECT id FROM users WHERE username = ?";
    let params = [username];
    
    if (email) {
      query += " OR email = ?";
      params.push(email);
    }
    
    const [existingUsers] = await db.query(query, params);

    if (existingUsers.length > 0) {
      ctx.status = 400;
      ctx.body = { success: false, message: "用户名或邮箱已存在" };
      return;
    }

    const hashedPassword = await bcrypt.hash(password, 10);
    const newId = Date.now();

    const [result] = await db.query(
      "INSERT INTO users (id, username, password, email) VALUES (?, ?, ?, ?)",
      [newId, username, hashedPassword, email || null]
    );

    ctx.body = {
      success: true,
      message: "注册成功",
      data: {
        id: newId,
        username,
        email
      }
    };
  } catch (error) {
    console.error("Register error:", error);
    ctx.status = 500;
    ctx.body = { success: false, message: "注册失败" };
  }
});

router.post("/login", async (ctx) => {
  try {
    const { username, password } = ctx.request.body;

    if (!username || !password) {
      ctx.status = 400;
      ctx.body = { success: false, message: "用户名或密码不能为空" };
      return;
    }

    const db = getDB();
    const [users] = await db.query("SELECT * FROM users WHERE username = ? OR email = ?", [username, username]);

    if (users.length === 0) {
      ctx.status = 400;
      ctx.body = { success: false, message: "用户名或密码错误" };
      return;
    }

    const user = users[0];
    const isPasswordValid = await bcrypt.compare(password, user.password);

    if (!isPasswordValid) {
      ctx.status = 400;
      ctx.body = { success: false, message: "用户名或密码错误" };
      return;
    }

    const token = jwt.sign({ userId: user.id }, "hauwei_mall_secret_key", { expiresIn: "7d" });

    ctx.body = {
      success: true,
      message: "登录成功",
      data: {
        token,
        user: {
          id: user.id,
          username: user.username,
          email: user.email
        }
      }
    };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "登录失败" };
  }
});

router.get("/profile", authMiddleware, async (ctx) => {
  try {
    const user = ctx.state.user;
    ctx.body = {
      success: true,
      data: {
        id: user.id,
        username: user.username,
        email: user.email,
        created_at: user.created_at
      }
    };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "获取用户信息失败" };
  }
});

module.exports = router;