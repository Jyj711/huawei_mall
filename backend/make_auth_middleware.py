content = """const jwt = require("jsonwebtoken");
const pool = require("../config/db");

const JWT_SECRET = "hauwei_mall_secret_key";

const authMiddleware = async (ctx, next) => {
  const authHeader = ctx.headers.authorization;
  
  if (!authHeader || !authHeader.startsWith("Bearer ")) {
    ctx.status = 401;
    ctx.body = { success: false, message: "Unauthorized" };
    return;
  }
  
  const token = authHeader.split(" ")[1];
  
  try {
    const decoded = jwt.verify(token, JWT_SECRET);
    const [rows] = await pool.execute("SELECT id, username, email FROM users WHERE id = ?", [decoded.userId]);
    
    if (rows.length === 0) {
      ctx.status = 401;
      ctx.body = { success: false, message: "User not found" };
      return;
    }
    
    ctx.state.user = rows[0];
    await next();
  } catch (error) {
    ctx.status = 401;
    ctx.body = { success: false, message: "Invalid token" };
  }
};

const generateToken = (userId) => {
  return jwt.sign({ userId }, JWT_SECRET, { expiresIn: "7d" });
};

module.exports = { authMiddleware, generateToken, JWT_SECRET };
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\backend\middleware\auth.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
