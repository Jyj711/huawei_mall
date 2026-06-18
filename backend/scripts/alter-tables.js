const mysql = require('mysql2/promise');

const alterTables = async () => {
  const pool = mysql.createPool({
    host: 'localhost',
    user: 'root',
    password: '123456',
    database: 'hauwei_mall'
  });

  await pool.query('SET FOREIGN_KEY_CHECKS=0');
  
  await pool.query('ALTER TABLE users MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE categories MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE categories MODIFY COLUMN parent_id BIGINT NULL');
  await pool.query('ALTER TABLE products MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE products MODIFY COLUMN category_id BIGINT');
  await pool.query('ALTER TABLE product_specs MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE product_specs MODIFY COLUMN product_id BIGINT');
  await pool.query('ALTER TABLE product_colors MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE product_colors MODIFY COLUMN product_id BIGINT');
  await pool.query('ALTER TABLE product_tags MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE product_tags MODIFY COLUMN product_id BIGINT');
  await pool.query('ALTER TABLE carts MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE carts MODIFY COLUMN user_id BIGINT');
  await pool.query('ALTER TABLE carts MODIFY COLUMN product_id BIGINT');
  await pool.query('ALTER TABLE orders MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE orders MODIFY COLUMN user_id BIGINT');
  await pool.query('ALTER TABLE orders MODIFY COLUMN address_id BIGINT');
  await pool.query('ALTER TABLE order_items MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE order_items MODIFY COLUMN order_id BIGINT');
  await pool.query('ALTER TABLE order_items MODIFY COLUMN product_id BIGINT');
  await pool.query('ALTER TABLE addresses MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE addresses MODIFY COLUMN user_id BIGINT');
  await pool.query('ALTER TABLE coupons MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE coupons MODIFY COLUMN user_id BIGINT');
  await pool.query('ALTER TABLE favorites MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE favorites MODIFY COLUMN user_id BIGINT');
  await pool.query('ALTER TABLE favorites MODIFY COLUMN product_id BIGINT');
  await pool.query('ALTER TABLE reviews MODIFY COLUMN id BIGINT');
  await pool.query('ALTER TABLE reviews MODIFY COLUMN user_id BIGINT');
  await pool.query('ALTER TABLE reviews MODIFY COLUMN order_id BIGINT');
  await pool.query('ALTER TABLE reviews MODIFY COLUMN product_id BIGINT');
  
  await pool.query('SET FOREIGN_KEY_CHECKS=1');
  
  console.log('All tables altered successfully!');
  process.exit(0);
};

alterTables().catch(err => {
  console.error('Error altering tables:', err);
  process.exit(1);
});
