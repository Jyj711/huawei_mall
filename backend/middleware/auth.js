const jwt = require("jsonwebtoken");
const { getDB } = require("../config/db");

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
    const db = getDB();
    const [users] = await db.query("SELECT id, username, email FROM users WHERE id = ?", [decoded.userId]);

    if (!users || users.length === 0) {
      ctx.status = 401;
      ctx.body = { success: false, message: "User not found" };
      return;
    }

    ctx.state.user = users[0];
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
