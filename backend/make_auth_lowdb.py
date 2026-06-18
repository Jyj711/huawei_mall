content = """const Router = require("@koa/router");
const bcrypt = require("bcryptjs");
const { getDB } = require("../config/db");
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
    
    const db = getDB();
    const existingUser = db.data.users.find(u => u.username === username);
    
    if (existingUser) {
      ctx.status = 400;
      ctx.body = { success: false, message: "Username already exists" };
      return;
    }
    
    const hashedPassword = await bcrypt.hash(password, 10);
    
    const newUser = {
      id: Date.now(),
      username,
      password: hashedPassword,
      email,
      created_at: new Date().toISOString()
    };
    
    db.data.users.push(newUser);
    await db.write();
    
    const token = generateToken(newUser.id);
    
    ctx.body = {
      success: true,
      data: {
        id: newUser.id,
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
    
    const db = getDB();
    const user = db.data.users.find(u => u.username === username);
    
    if (!user) {
      ctx.status = 401;
      ctx.body = { success: false, message: "Invalid username or password" };
      return;
    }
    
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
