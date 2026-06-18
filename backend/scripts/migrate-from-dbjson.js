const mysql = require('mysql2/promise');
const fs = require('fs');
const path = require('path');

const formatDate = (dateStr) => {
  if (!dateStr) return null;
  const date = new Date(dateStr);
  return date.toISOString().slice(0, 19).replace('T', ' ');
};

const migrateData = async () => {
  const dbJsonPath = path.join(__dirname, '../data/db.json');
  const dbJson = JSON.parse(fs.readFileSync(dbJsonPath, 'utf8'));

  const pool = mysql.createPool({
    host: 'localhost',
    user: 'root',
    password: '123456',
    database: 'hauwei_mall'
  });

  await pool.query('SET FOREIGN_KEY_CHECKS=0');

  await pool.query('DELETE FROM reviews');
  await pool.query('DELETE FROM favorites');
  await pool.query('DELETE FROM coupons');
  await pool.query('DELETE FROM addresses');
  await pool.query('DELETE FROM order_items');
  await pool.query('DELETE FROM orders');
  await pool.query('DELETE FROM carts');
  await pool.query('DELETE FROM product_tags');
  await pool.query('DELETE FROM product_colors');
  await pool.query('DELETE FROM product_specs');
  await pool.query('DELETE FROM products');
  await pool.query('DELETE FROM categories');
  await pool.query('DELETE FROM users');

  for (const user of dbJson.users) {
    await pool.query(
      'INSERT INTO users (id, username, password, email, created_at) VALUES (?, ?, ?, ?, ?)',
      [user.id, user.username, user.password, user.email || null, formatDate(user.created_at)]
    );
  }
  console.log('Users migrated:', dbJson.users.length);

  for (const cat of dbJson.categories) {
    await pool.query(
      'INSERT INTO categories (id, name, icon, parent_id) VALUES (?, ?, ?, ?)',
      [cat.id, cat.name, cat.icon, cat.parent_id]
    );
  }
  console.log('Categories migrated:', dbJson.categories.length);

  for (const product of dbJson.products) {
    await pool.query(
      'INSERT INTO products (id, title, subtitle, price, original_price, image, category_id, series, sales, rating, stock, description) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
      [product.id, product.title, product.subtitle, product.price, product.original_price, product.image, product.category_id, product.series, product.sales, product.rating, product.stock, product.description || null]
    );
  }
  console.log('Products migrated:', dbJson.products.length);

  for (const spec of dbJson.product_specs) {
    await pool.query(
      'INSERT INTO product_specs (id, product_id, label, value) VALUES (?, ?, ?, ?)',
      [spec.id, spec.product_id, spec.label, spec.value]
    );
  }
  console.log('Product specs migrated:', dbJson.product_specs.length);

  for (const color of dbJson.product_colors) {
    await pool.query(
      'INSERT INTO product_colors (id, product_id, color) VALUES (?, ?, ?)',
      [color.id, color.product_id, color.color]
    );
  }
  console.log('Product colors migrated:', dbJson.product_colors.length);

  for (const tag of dbJson.product_tags) {
    await pool.query(
      'INSERT INTO product_tags (id, product_id, tag) VALUES (?, ?, ?)',
      [tag.id, tag.product_id, tag.tag]
    );
  }
  console.log('Product tags migrated:', dbJson.product_tags.length);

  for (const cart of dbJson.carts) {
    await pool.query(
      'INSERT INTO carts (id, user_id, product_id, quantity, selected) VALUES (?, ?, ?, ?, ?)',
      [cart.id, cart.user_id, cart.product_id, cart.quantity, cart.selected ? 1 : 0]
    );
  }
  console.log('Carts migrated:', dbJson.carts.length);

  for (const order of dbJson.orders) {
    await pool.query(
      'INSERT INTO orders (id, user_id, address_id, status, total_amount, created_at) VALUES (?, ?, ?, ?, ?, ?)',
      [order.id, order.user_id, order.address_id, order.status, order.total_amount, formatDate(order.created_at)]
    );
  }
  console.log('Orders migrated:', dbJson.orders.length);

  for (const item of dbJson.order_items) {
    await pool.query(
      'INSERT INTO order_items (id, order_id, product_id, quantity, price) VALUES (?, ?, ?, ?, ?)',
      [item.id, item.order_id, item.product_id, item.quantity, item.price]
    );
  }
  console.log('Order items migrated:', dbJson.order_items.length);

  for (const addr of dbJson.addresses) {
    await pool.query(
      'INSERT INTO addresses (id, user_id, name, phone, province, city, district, detail, is_default) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)',
      [addr.id, addr.user_id, addr.name, addr.phone, addr.province, addr.city, addr.district, addr.detail, addr.is_default ? 1 : 0]
    );
  }
  console.log('Addresses migrated:', dbJson.addresses.length);

  for (const coupon of dbJson.coupons) {
    await pool.query(
      'INSERT INTO coupons (id, user_id, name, discount, min_amount, valid_until, used) VALUES (?, ?, ?, ?, ?, ?, ?)',
      [coupon.id, coupon.user_id, coupon.name, coupon.discount, coupon.min_amount, coupon.expire_date, coupon.used ? 1 : 0]
    );
  }
  console.log('Coupons migrated:', dbJson.coupons.length);

  for (const fav of dbJson.favorites) {
    await pool.query(
      'INSERT INTO favorites (id, user_id, product_id, created_at) VALUES (?, ?, ?, ?)',
      [fav.id, fav.user_id, fav.product_id, formatDate(fav.created_at)]
    );
  }
  console.log('Favorites migrated:', dbJson.favorites.length);

  for (const review of dbJson.reviews) {
    await pool.query(
      'INSERT INTO reviews (id, user_id, order_id, product_id, rating, content, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)',
      [review.id, review.user_id, review.order_id, review.product_id, review.rating, review.content, formatDate(review.created_at)]
    );
  }
  console.log('Reviews migrated:', dbJson.reviews.length);

  await pool.query('SET FOREIGN_KEY_CHECKS=1');
  
  console.log('\nAll data migrated successfully!');
  process.exit(0);
};

migrateData().catch(err => {
  console.error('Error migrating data:', err);
  process.exit(1);
});
