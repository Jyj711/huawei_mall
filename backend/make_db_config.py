content = """const mysql = require("mysql2/promise");

const pool = mysql.createPool({
  host: "localhost",
  user: "root",
  password: "123456",
  database: "hauwei_mall",
  waitForConnections: true,
  connectionLimit: 10,
  queueLimit: 0
});

module.exports = pool;
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\backend\config\db.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
