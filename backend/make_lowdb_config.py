content = """const { Low, JSONFile } = require("lowdb");
const path = require("path");

const dbPath = path.join(__dirname, "..", "data", "db.json");

const defaultData = {
  users: [],
  categories: [
    { id: 1, name: "手机", icon: "/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png", parent_id: null },
    { id: 2, name: "笔记本", icon: "/goods/428_428_64C58FB8D8288D251CB84FEF30871DF0.png", parent_id: null },
    { id: 3, name: "平板", icon: "/goods/428_428_79286A7E45BAFD1B6B8D18CE78939547.png", parent_id: null },
    { id: 4, name: "穿戴", icon: "/goods/428_428_162FFD53E0BD9BD021125F5296A50DC2.png", parent_id: null },
    { id: 5, name: "耳机", icon: "/goods/428_428_1FC1B9C90B41EF17B297D24D07D91C8F.png", parent_id: null },
    { id: 6, name: "配件", icon: "/goods/428_428_4F0A5425DF2168590152D5FCBB16BBBC.png", parent_id: null },
    { id: 7, name: "Mate系列", icon: "/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png", parent_id: 1 },
    { id: 8, name: "P系列", icon: "/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png", parent_id: 1 },
    { id: 9, name: "nova系列", icon: "/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png", parent_id: 1 }
  ],
  products: [
    { id: 1, title: "HUAWEI Mate 70", subtitle: "麒麟9010芯片，超高速通信", price: 6999, original_price: 7499, image: "/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png", category_id: 1, series: "Mate系列", sales: 12580, rating: 4.9, stock: 500, description: "华为Mate 70系列搭载麒麟9010芯片，支持超高速通信，带来极致性能体验。" },
    { id: 2, title: "HUAWEI Mate 70 Pro", subtitle: "卫星通话，超高速通信", price: 8999, original_price: 9499, image: "/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png", category_id: 1, series: "Mate系列", sales: 8920, rating: 4.9, stock: 300, description: "华为Mate 70 Pro支持卫星通话，让你随时随地保持连接。" },
    { id: 3, title: "HUAWEI Pura 80", subtitle: "超高速通信，超感知影像", price: 5999, original_price: 6499, image: "/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png", category_id: 1, series: "P系列", sales: 15680, rating: 4.8, stock: 800, description: "华为Pura 80系列，超感知影像系统，记录每一个精彩瞬间。" },
    { id: 4, title: "HUAWEI nova 16", subtitle: "前置6000万超广角人像", price: 2499, original_price: 2799, image: "/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png", category_id: 1, series: "nova系列", sales: 23450, rating: 4.7, stock: 1000, description: "华为nova 16，6000万前置超广角人像镜头，自拍更美。" },
    { id: 5, title: "HUAWEI MateBook 16s", subtitle: "3.2K触控屏，轻薄便携", price: 7999, original_price: 8499, image: "/goods/428_428_64C58FB8D8288D251CB84FEF30871DF0.png", category_id: 2, series: "MateBook", sales: 6780, rating: 4.8, stock: 400, description: "华为MateBook 16s，3.2K触控屏，轻薄便携，办公首选。" },
    { id: 6, title: "HUAWEI MatePad Pro 12.2", subtitle: "生产力平板，轻办公首选", price: 4499, original_price: 4999, image: "/goods/428_428_79286A7E45BAFD1B6B8D18CE78939547.png", category_id: 3, series: "MatePad", sales: 9230, rating: 4.8, stock: 600, description: "华为MatePad Pro 12.2，生产力平板，轻办公首选。" },
    { id: 7, title: "HUAWEI WATCH 4", subtitle: "健康监测，运动助手", price: 2999, original_price: 3299, image: "/goods/428_428_162FFD53E0BD9BD021125F5296A50DC2.png", category_id: 4, series: "WATCH", sales: 11560, rating: 4.9, stock: 700, description: "华为WATCH 4，专业健康监测，你的贴心运动助手。" },
    { id: 8, title: "HUAWEI FreeBuds Pro 3", subtitle: "自适应降噪，沉浸式体验", price: 1199, original_price: 1399, image: "/goods/428_428_1FC1B9C90B41EF17B297D24D07D91C8F.png", category_id: 5, series: "FreeBuds", sales: 25680, rating: 4.7, stock: 1200, description: "华为FreeBuds Pro 3，自适应降噪，沉浸式音频体验。" },
    { id: 9, title: "HUAWEI 无线充电器", subtitle: "50W超级快充", price: 199, original_price: 249, image: "/goods/428_428_4F0A5425DF2168590152D5FCBB16BBBC.png", category_id: 6, series: "配件", sales: 45680, rating: 4.6, stock: 2000, description: "华为50W无线充电器，超级快充，充电更快更安全。" },
    { id: 10, title: "HUAWEI 原装数据线", subtitle: "6A快充线", price: 49, original_price: 69, image: "/goods/428_428_4F0A5425DF2168590152D5FCBB16BBBC.png", category_id: 6, series: "配件", sales: 89320, rating: 4.5, stock: 5000, description: "华为原装6A数据线，支持66W超级快充。" }
  ],
  product_specs: [
    { id: 1, product_id: 1, label: "处理器", value: "麒麟9010" },
    { id: 2, product_id: 1, label: "屏幕", value: "6.82英寸OLED" },
    { id: 3, product_id: 1, label: "电池", value: "5500mAh" },
    { id: 4, product_id: 1, label: "存储", value: "256GB/512GB/1TB" },
    { id: 5, product_id: 2, label: "处理器", value: "麒麟9010" },
    { id: 6, product_id: 2, label: "屏幕", value: "7.2英寸OLED" },
    { id: 7, product_id: 2, label: "电池", value: "5500mAh" },
    { id: 8, product_id: 2, label: "存储", value: "256GB/512GB/1TB" },
    { id: 9, product_id: 3, label: "处理器", value: "麒麟9010" },
    { id: 10, product_id: 3, label: "屏幕", value: "6.69英寸OLED" },
    { id: 11, product_id: 3, label: "电池", value: "5000mAh" },
    { id: 12, product_id: 3, label: "存储", value: "128GB/256GB/512GB" }
  ],
  product_colors: [
    { id: 1, product_id: 1, color: "曜石黑" },
    { id: 2, product_id: 1, color: "白沙银" },
    { id: 3, product_id: 1, color: "霞光红" },
    { id: 4, product_id: 1, color: "雅川青" },
    { id: 5, product_id: 2, color: "曜石黑" },
    { id: 6, product_id: 2, color: "白沙银" },
    { id: 7, product_id: 2, color: "霞光红" },
    { id: 8, product_id: 3, color: "羽砂黑" },
    { id: 9, product_id: 3, color: "羽砂白" },
    { id: 10, product_id: 3, color: "冰晶蓝" },
    { id: 11, product_id: 3, color: "樱花粉" }
  ],
  product_tags: [
    { id: 1, product_id: 1, tag: "新品" },
    { id: 2, product_id: 1, tag: "旗舰" },
    { id: 3, product_id: 2, tag: "新品" },
    { id: 4, product_id: 2, tag: "旗舰" },
    { id: 5, product_id: 2, tag: "卫星通话" },
    { id: 6, product_id: 3, tag: "新品" },
    { id: 7, product_id: 3, tag: "影像旗舰" }
  ],
  carts: [],
  orders: [],
  order_items: [],
  addresses: [],
  coupons: [],
  favorites: []
};

let db;

const initDB = async () => {
  db = new Low(new JSONFile(dbPath), defaultData);
  await db.read();
  db.data ||= defaultData;
  await db.write();
};

const getDB = () => db;

module.exports = { initDB, getDB };
"""
with open(r"C:\Users\JYJ\Desktop\hauwei-mall\backend\config\db.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done")
