CREATE TABLE products (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    price NUMERIC(10, 2) NOT NULL,
    attributes JSONB
);

INSERT INTO products (name, category, price, attributes) VALUES
    ('Clean Code', 'book', 499.00, '{"author": "Robert C. Martin", "pages": 464}'),
    ('ThinkPad E14', 'laptop', 64999.00, '{"ram_gb": 16, "cpu": "Ryzen 7 7730U", "storage_gb": 512}'),
    ('Wireless Mouse', 'accessory', 799.00, '{"color": "black", "wireless": true}'),
    ('Designing Data-Intensive Applications', 'book', 899.00, '{"author": "Martin Kleppmann", "pages": 616}'),
    ('Gaming Laptop Pro', 'laptop', 92999.00, '{"ram_gb": 32, "cpu": "Intel i7-14700HX", "gpu": "RTX 4060"}');

SELECT name, attributes ->> 'cpu' AS cpu
FROM products
WHERE category = 'laptop'
  AND (attributes ->> 'ram_gb')::int >= 16;

SELECT name, attributes ->> 'author' AS author, (attributes ->> 'pages')::int AS pages
FROM products
WHERE category = 'book'
  AND (attributes ->> 'pages')::int >= 500;

SELECT name, attributes ->> 'color' AS color
FROM products
WHERE category = 'accessory'
  AND (attributes ->> 'wireless')::boolean = true;

SELECT name FROM products WHERE attributes @> '{"wireless": true}';

UPDATE products
SET attributes = attributes || '{"discount_pct": 10}'
WHERE name = 'Wireless Mouse';

SELECT name, attributes FROM products WHERE name = 'Wireless Mouse';

EXPLAIN ANALYZE
SELECT name FROM products WHERE attributes @> '{"wireless": true}';

CREATE INDEX idx_products_attributes ON products USING GIN (attributes);

EXPLAIN ANALYZE
SELECT name FROM products WHERE attributes @> '{"wireless": true}';
