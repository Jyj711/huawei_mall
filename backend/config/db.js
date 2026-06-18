const mysql = require("mysql2/promise");

const dbConfig = {
  host: "localhost",
  user: "root",
  password: "123456",
  database: "hauwei_mall",
  charset: "utf8mb4"
};

let pool;

const initDB = async () => {
  try {
    pool = mysql.createPool(dbConfig);
    const [rows] = await pool.query("SELECT 1");
    console.log("MySQL connected successfully");
    
    await initTables();
    await insertInitialData();
  } catch (error) {
    console.error("MySQL connection failed:", error.message);
    throw error;
  }
};

const getDB = () => pool;

const initTables = async () => {
  const tables = [
    `CREATE TABLE IF NOT EXISTS users (
      id INT AUTO_INCREMENT PRIMARY KEY,
      username VARCHAR(50) NOT NULL UNIQUE,
      password VARCHAR(255) NOT NULL,
      email VARCHAR(100),
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`,
    `CREATE TABLE IF NOT EXISTS categories (
      id INT AUTO_INCREMENT PRIMARY KEY,
      name VARCHAR(50) NOT NULL,
      icon VARCHAR(255),
      parent_id INT DEFAULT NULL,
      FOREIGN KEY (parent_id) REFERENCES categories(id) ON DELETE SET NULL
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`,
    `CREATE TABLE IF NOT EXISTS products (
      id INT AUTO_INCREMENT PRIMARY KEY,
      title VARCHAR(200) NOT NULL,
      subtitle VARCHAR(200),
      price DECIMAL(10,2) NOT NULL,
      original_price DECIMAL(10,2),
      image VARCHAR(255),
      category_id INT NOT NULL,
      series VARCHAR(50),
      sales INT DEFAULT 0,
      rating DECIMAL(2,1) DEFAULT 5.0,
      stock INT DEFAULT 0,
      description TEXT,
      FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`,
    `CREATE TABLE IF NOT EXISTS product_specs (
      id INT AUTO_INCREMENT PRIMARY KEY,
      product_id INT NOT NULL,
      label VARCHAR(50) NOT NULL,
      value VARCHAR(200) NOT NULL,
      FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`,
    `CREATE TABLE IF NOT EXISTS product_colors (
      id INT AUTO_INCREMENT PRIMARY KEY,
      product_id INT NOT NULL,
      color VARCHAR(50) NOT NULL,
      FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`,
    `CREATE TABLE IF NOT EXISTS product_tags (
      id INT AUTO_INCREMENT PRIMARY KEY,
      product_id INT NOT NULL,
      tag VARCHAR(50) NOT NULL,
      FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`,
    `CREATE TABLE IF NOT EXISTS carts (
      id INT AUTO_INCREMENT PRIMARY KEY,
      user_id INT NOT NULL,
      product_id INT NOT NULL,
      quantity INT DEFAULT 1,
      selected BOOLEAN DEFAULT TRUE,
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
      FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`,
    `CREATE TABLE IF NOT EXISTS addresses (
      id INT AUTO_INCREMENT PRIMARY KEY,
      user_id INT NOT NULL,
      name VARCHAR(50) NOT NULL,
      phone VARCHAR(20) NOT NULL,
      province VARCHAR(50) NOT NULL,
      city VARCHAR(50) NOT NULL,
      district VARCHAR(50),
      detail VARCHAR(200) NOT NULL,
      is_default BOOLEAN DEFAULT FALSE,
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`,
    `CREATE TABLE IF NOT EXISTS orders (
      id INT AUTO_INCREMENT PRIMARY KEY,
      user_id INT NOT NULL,
      address_id INT NOT NULL,
      status VARCHAR(20) DEFAULT 'pending',
      total_amount DECIMAL(10,2) NOT NULL,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
      FOREIGN KEY (address_id) REFERENCES addresses(id) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`,
    `CREATE TABLE IF NOT EXISTS order_items (
      id INT AUTO_INCREMENT PRIMARY KEY,
      order_id INT NOT NULL,
      product_id INT NOT NULL,
      quantity INT DEFAULT 1,
      price DECIMAL(10,2) NOT NULL,
      image VARCHAR(255),
      title VARCHAR(200),
      color VARCHAR(50),
      FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
      FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`,
    `CREATE TABLE IF NOT EXISTS coupons (
      id INT AUTO_INCREMENT PRIMARY KEY,
      user_id INT NOT NULL,
      name VARCHAR(100) NOT NULL,
      discount DECIMAL(10,2) NOT NULL,
      min_amount DECIMAL(10,2) NOT NULL,
      valid_until DATE NOT NULL,
      used BOOLEAN DEFAULT FALSE,
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`,
    `CREATE TABLE IF NOT EXISTS favorites (
      id INT AUTO_INCREMENT PRIMARY KEY,
      user_id INT NOT NULL,
      product_id INT NOT NULL,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
      FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE,
      UNIQUE KEY unique_favorite (user_id, product_id)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`,
    `CREATE TABLE IF NOT EXISTS reviews (
      id INT AUTO_INCREMENT PRIMARY KEY,
      user_id INT NOT NULL,
      order_id INT NOT NULL,
      product_id INT NOT NULL,
      rating INT NOT NULL,
      content TEXT NOT NULL,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
      FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
      FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`
  ];
  
  for (const sql of tables) {
    await pool.query(sql);
  }
};

const insertInitialData = async () => {
  const [catCount] = await pool.query("SELECT COUNT(*) as count FROM categories");
  if (catCount[0].count > 0) {
    console.log("Data already exists, skipping insertion");
    return;
  }

  await pool.query(`
    INSERT INTO categories (name, icon, parent_id) VALUES
    ('手机', '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png', NULL),
    ('笔记本', '/goods/428_428_64C58FB8D8288D251CB84FEF30871DF0.png', NULL),
    ('平板', '/goods/428_428_79286A7E45BAFD1B6B8D18CE78939547.png', NULL),
    ('穿戴', '/goods/428_428_162FFD53E0BD9BD021125F5296A50DC2.png', NULL),
    ('耳机', '/goods/428_428_1FC1B9C90B41EF17B297D24D07D91C8F.png', NULL),
    ('配件', '/goods/428_428_4F0A5425DF2168590152D5FCBB16BBBC.png', NULL),
    ('Mate系列', '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png', 1),
    ('P系列', '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png', 1),
    ('nova系列', '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png', 1)
  `);

  await pool.query(`
    INSERT INTO products (title, subtitle, price, original_price, image, category_id, series, sales, rating, stock) VALUES
    ('HUAWEI Mate 70', '麒麟9010芯片，超高速通信', 6999, 7499, '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png', 1, 'Mate系列', 12580, 4.9, 500),
    ('HUAWEI Mate 70 Pro', '卫星通话，超高速通信', 8999, 9499, '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png', 1, 'Mate系列', 8920, 4.9, 300),
    ('HUAWEI Pura 80', '超高速通信，超感知影像', 5999, 6499, '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png', 1, 'P系列', 15680, 4.8, 800),
    ('HUAWEI nova 16', '前置6000万超广角人像', 2499, 2799, '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png', 1, 'nova系列', 23450, 4.7, 1000),
    ('HUAWEI MateBook 16s', '3.2K触控屏，轻薄便携', 7999, 8499, '/goods/428_428_64C58FB8D8288D251CB84FEF30871DF0.png', 2, 'MateBook', 6780, 4.8, 400),
    ('HUAWEI MatePad Pro 12.2', '生产力平板，轻办公首选', 4499, 4999, '/goods/428_428_79286A7E45BAFD1B6B8D18CE78939547.png', 3, 'MatePad', 9230, 4.8, 600),
    ('HUAWEI WATCH 4', '健康监测，运动助手', 2999, 3299, '/goods/428_428_162FFD53E0BD9BD021125F5296A50DC2.png', 4, 'WATCH', 11560, 4.9, 700),
    ('HUAWEI FreeBuds Pro 3', '自适应降噪，沉浸式体验', 1199, 1399, '/goods/428_428_1FC1B9C90B41EF17B297D24D07D91C8F.png', 5, 'FreeBuds', 25680, 4.7, 1200),
    ('HUAWEI 无线充电器', '50W超级快充', 199, 249, '/goods/428_428_4F0A5425DF2168590152D5FCBB16BBBC.png', 6, '配件', 45680, 4.6, 2000),
    ('HUAWEI 原装数据线', '6A快充线', 49, 69, '/goods/428_428_4F0A5425DF2168590152D5FCBB16BBBC.png', 6, '配件', 89320, 4.5, 5000)
  `);

  await pool.query(`
    INSERT INTO product_specs (product_id, label, value) VALUES
    (1, '处理器', '麒麟9010'),
    (1, '屏幕', '6.82英寸OLED'),
    (1, '电池', '5500mAh'),
    (1, '存储', '256GB/512GB/1TB'),
    (2, '处理器', '麒麟9010'),
    (2, '屏幕', '7.2英寸OLED'),
    (2, '电池', '5500mAh'),
    (2, '存储', '256GB/512GB/1TB'),
    (3, '处理器', '麒麟9010'),
    (3, '屏幕', '6.69英寸OLED'),
    (3, '电池', '5000mAh'),
    (3, '存储', '128GB/256GB/512GB')
  `);

  await pool.query(`
    INSERT INTO product_colors (product_id, color) VALUES
    (1, '曜石黑'),
    (1, '白沙银'),
    (1, '霞光红'),
    (1, '雅川青'),
    (2, '曜石黑'),
    (2, '白沙银'),
    (2, '霞光红'),
    (3, '羽砂黑'),
    (3, '羽砂白'),
    (3, '冰晶蓝'),
    (3, '樱花粉')
  `);

  await pool.query(`
    INSERT INTO product_tags (product_id, tag) VALUES
    (1, '新品'),
    (1, '旗舰'),
    (2, '新品'),
    (2, '旗舰'),
    (2, '卫星通话'),
    (3, '新品'),
    (3, '影像旗舰')
  `);

  await pool.query(`
    INSERT INTO users (username, password, email) VALUES
    ('admin', '$2b$10$jP/NEGzuaOToJhvrITccJu6IJp9gaE/2xdU8vuKSFtEs40HIGMUTK', 'admin@huawei.com')
  `);

  console.log("Initial data inserted successfully");
};

module.exports = { initDB, getDB };