use assignment2_mongo;
db.products.drop();

db.products.insertMany([
  {
    name: "Clean Code",
    category: "book",
    price: 499.00,
    attributes: { author: "Robert C. Martin", pages: 464 }
  },
  {
    name: "ThinkPad E14",
    category: "laptop",
    price: 64999.00,
    attributes: { ram_gb: 16, cpu: "Ryzen 7 7730U", storage_gb: 512 }
  },
  {
    name: "Wireless Mouse",
    category: "accessory",
    price: 799.00,
    attributes: { color: "black", wireless: true }
  },
  {
    name: "Designing Data-Intensive Applications",
    category: "book",
    price: 899.00,
    attributes: { author: "Martin Kleppmann", pages: 616 }
  },
  {
    name: "Gaming Laptop Pro",
    category: "laptop",
    price: 92999.00,
    attributes: { ram_gb: 32, cpu: "Intel i7-14700HX", gpu: "RTX 4060" }
  }
]);

db.products.find(
  { category: "laptop", "attributes.ram_gb": { \$gte: 16 } },
  { _id: 0, name: 1, "attributes.cpu": 1 }
);

db.products.find(
  { category: "book", "attributes.pages": { \$gte: 500 } },
  { _id: 0, name: 1, "attributes.author": 1, "attributes.pages": 1 }
);

db.products.find(
  { category: "accessory", "attributes.wireless": true },
  { _id: 0, name: 1, "attributes.color": 1 }
);
