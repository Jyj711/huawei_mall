content = """const Router = require("@koa/router");
const bcrypt = require("bcryptjs");
const pool = require("../config/db");
const { generateToken } = require("../middleware/auth");

const router = new Router({ prefix: "/api/auth" });

router.post("/register", async (ctx) => {
  try {
    const { username, password, email } = ctx.request.body;
    
    if (!username || !password) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Username and password are required" };
      return;
    }
    
    const [existingUsers] = await pool.execute("SELECT id FROM users WHERE username = ?", [username]);
    if (existingUsers.length > 0) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Username already exists" };
      return;
    }
    
    const hashedPassword = await bcrypt.hash(password, 10);
    
    const [result] = await pool.execute(
      "INSERT INTO users (username, password, email) VALUES (?, ?, ?)",
      [username, hashedPassword, email]
    );
    
    const userId = result.insertId;
    const token = generateToken(userId);
    
    ctx.body = {
      success: true,
      data: {
        id: userId,
        username,
        email,
        token
      }
    };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Registration failed" };
  }
});

router.post("/login", async (ctx) => {
  try {
    const { username, password } = ctx.request.body;
    
    if (!username || !password) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Username and password are required" };
      return;
    }
    
    const [users] = await pool.execute("SELECT id, username, password, email FROM users WHERE username = ?", [username]);
    
    if (users.length === 0) {
      ctx.status = 401;
      ctx.body = { success: false, message: "Invalid username or password" };
      return;
    }
    
    const user = users[0];
    const isPasswordValid = await bcrypt.compare(password, user.password);
    
    if (!isPasswordValid) {
      ctx.status = 401;
      ctx.body = { success: false, message: "Invalid username or password" };
      return;
    }
    
    const token = generateToken(user.id);
    
    ctx.body = {
      success: true,
      data: {
        id: user.id,
        username: user.username,
        email: user.email,
        token
      }
    };
  } catch (error) {
    ctx.status = 500;
    ctx.body = { success: false, message: "Login failed" };
  }
});

module.exports = router;
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\backend\routes\auth.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
