const mysql = require('mysql2/promise');

const fixTables = async () => {
  const pool = mysql.createPool({
    host: 'localhost',
    user: 'root',
    password: '123456',
    database: 'hauwei_mall'
  });

  await pool.query('SET FOREIGN_KEY_CHECKS=0');

  try { await pool.query('ALTER TABLE categories DROP FOREIGN KEY categories_ibfk_1'); } catch(e) {}
  try { await pool.query('ALTER TABLE products DROP FOREIGN KEY products_ibfk_1'); } catch(e) {}
  try { await pool.query('ALTER TABLE product_specs DROP FOREIGN KEY product_specs_ibfk_1'); } catch(e) {}
  try { await pool.query('ALTER TABLE product_colors DROP FOREIGN KEY product_colors_ibfk_1'); } catch(e) {}
  try { await pool.query('ALTER TABLE product_tags DROP FOREIGN KEY product_tags_ibfk_1'); } catch(e) {}
  try { await pool.query('ALTER TABLE carts DROP FOREIGN KEY carts_ibfk_1'); } catch(e) {}
  try { await pool.query('ALTER TABLE carts DROP FOREIGN KEY carts_ibfk_2'); } catch(e) {}
  try { await pool.query('ALTER TABLE orders DROP FOREIGN KEY orders_ibfk_1'); } catch(e) {}
  try { await pool.query('ALTER TABLE orders DROP FOREIGN KEY orders_ibfk_2'); } catch(e) {}
  try { await pool.query('ALTER TABLE order_items DROP FOREIGN KEY order_items_ibfk_1'); } catch(e) {}
  try { await pool.query('ALTER TABLE order_items DROP FOREIGN KEY order_items_ibfk_2'); } catch(e) {}
  try { await pool.query('ALTER TABLE addresses DROP FOREIGN KEY addresses_ibfk_1'); } catch(e) {}
  try { await pool.query('ALTER TABLE coupons DROP FOREIGN KEY coupons_ibfk_1'); } catch(e) {}
  try { await pool.query('ALTER TABLE favorites DROP FOREIGN KEY favorites_ibfk_1'); } catch(e) {}
  try { await pool.query('ALTER TABLE favorites DROP FOREIGN KEY favorites_ibfk_2'); } catch(e) {}
  try { await pool.query('ALTER TABLE reviews DROP FOREIGN KEY reviews_ibfk_1'); } catch(e) {}
  try { await pool.query('ALTER TABLE reviews DROP FOREIGN KEY reviews_ibfk_2'); } catch(e) {}
  try { await pool.query('ALTER TABLE reviews DROP FOREIGN KEY reviews_ibfk_3'); } catch(e) {}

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

  await pool.query('ALTER TABLE categories ADD CONSTRAINT categories_ibfk_1 FOREIGN KEY (parent_id) REFERENCES categories(id) ON DELETE SET NULL');
  await pool.query('ALTER TABLE products ADD CONSTRAINT products_ibfk_1 FOREIGN KEY (category_id) REFERENCES categories(id)');
  await pool.query('ALTER TABLE product_specs ADD CONSTRAINT product_specs_ibfk_1 FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE');
  await pool.query('ALTER TABLE product_colors ADD CONSTRAINT product_colors_ibfk_1 FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE');
  await pool.query('ALTER TABLE product_tags ADD CONSTRAINT product_tags_ibfk_1 FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE');
  await pool.query('ALTER TABLE carts ADD CONSTRAINT carts_ibfk_1 FOREIGN KEY (user_id) REFERENCES users(id)');
  await pool.query('ALTER TABLE carts ADD CONSTRAINT carts_ibfk_2 FOREIGN KEY (product_id) REFERENCES products(id)');
  await pool.query('ALTER TABLE orders ADD CONSTRAINT orders_ibfk_1 FOREIGN KEY (user_id) REFERENCES users(id)');
  await pool.query('ALTER TABLE orders ADD CONSTRAINT orders_ibfk_2 FOREIGN KEY (address_id) REFERENCES addresses(id)');
  await pool.query('ALTER TABLE order_items ADD CONSTRAINT order_items_ibfk_1 FOREIGN KEY (order_id) REFERENCES orders(id)');
  await pool.query('ALTER TABLE order_items ADD CONSTRAINT order_items_ibfk_2 FOREIGN KEY (product_id) REFERENCES products(id)');
  await pool.query('ALTER TABLE addresses ADD CONSTRAINT addresses_ibfk_1 FOREIGN KEY (user_id) REFERENCES users(id)');
  await pool.query('ALTER TABLE coupons ADD CONSTRAINT coupons_ibfk_1 FOREIGN KEY (user_id) REFERENCES users(id)');
  await pool.query('ALTER TABLE favorites ADD CONSTRAINT favorites_ibfk_1 FOREIGN KEY (user_id) REFERENCES users(id)');
  await pool.query('ALTER TABLE favorites ADD CONSTRAINT favorites_ibfk_2 FOREIGN KEY (product_id) REFERENCES products(id)');
  await pool.query('ALTER TABLE reviews ADD CONSTRAINT reviews_ibfk_1 FOREIGN KEY (user_id) REFERENCES users(id)');
  await pool.query('ALTER TABLE reviews ADD CONSTRAINT reviews_ibfk_2 FOREIGN KEY (order_id) REFERENCES orders(id)');
  await pool.query('ALTER TABLE reviews ADD CONSTRAINT reviews_ibfk_3 FOREIGN KEY (product_id) REFERENCES products(id)');

  await pool.query('SET FOREIGN_KEY_CHECKS=1');
  
  console.log('All tables fixed successfully!');
  process.exit(0);
};

fixTables().catch(err => {
  console.error('Error fixing tables:', err);
  process.exit(1);
});
