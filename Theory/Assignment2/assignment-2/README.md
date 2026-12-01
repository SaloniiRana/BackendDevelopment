# Assignment 2 — PostgreSQL as SQL + NoSQL: Working with JSONB

## Part A: Conceptual Questions

### 1. What is `jsonb` in PostgreSQL, and how does it differ from the plain `json` type?

In PostgreSQL, both `json` and `jsonb` store JSON data, but they differ fundamentally in storage representation and query efficiency. The plain `json` type stores an exact character-for-character copy of the input text. Because it is stored as raw text, PostgreSQL must re-parse the entire JSON string every time a query inspects or extracts a field, though it preserves whitespace, key order, and duplicate keys.

By contrast, `jsonb` decomposes JSON into a parsed binary format before writing it to disk. This parsing step makes **write speed** (`INSERT` and `UPDATE`) slightly slower than plain `json` because PostgreSQL validates and converts the text into binary structures on write (and does not preserve whitespace or key ordering). However, **query and index speed** is dramatically faster with `jsonb`: reads do not require re-parsing text, and `jsonb` supports indexing—most notably Generalized Inverted Indexes (GIN)—for rapid containment and key-existence lookups.

~~~sql
CREATE TABLE storage_demo (
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    raw_json JSON,
    binary_jsonb JSONB
);

INSERT INTO storage_demo (raw_json, binary_jsonb)
VALUES ('{"cpu": "Ryzen 7",   "ram_gb": 16}', '{"cpu": "Ryzen 7",   "ram_gb": 16}');
~~~

### 2. How can PostgreSQL work as both a SQL and a NoSQL database in the same table?

PostgreSQL can function simultaneously as a relational (SQL) and document-oriented (NoSQL) database within a single table by combining strictly typed relational columns with a flexible `jsonb` column. Core attributes that apply to every record, participate in foreign-key relationships, or require strict constraints—such as `id`, `name`, `category`, and `price`—are defined as standard SQL columns with types and constraints (`NOT NULL`, `UNIQUE`, `CHECK`).

At the same time, category-specific or evolving attributes that vary across rows—such as a book's `author` and `pages`, a laptop's `ram_gb` and `cpu`, or an accessory's `wireless` flag—are stored inside a single `jsonb` column. This hybrid schema enforces relational integrity and enables fast SQL joins and aggregations on fixed columns while allowing schemaless document storage without running `ALTER TABLE` migrations whenever new product attributes appear.

~~~sql
CREATE TABLE products (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    price NUMERIC(10, 2) NOT NULL CHECK (price >= 0),
    attributes JSONB NOT NULL DEFAULT '{}'::jsonb
);
~~~

### 3. Give an example of a `jsonb` query using `->`, `->>`, `@>`, and `?`, with the value it returns, and explain the difference between the first two.

PostgreSQL provides dedicated operators for navigating and filtering `jsonb` values:

- **`->` (get JSON object field):** Extracts a key or array element and returns it as **`jsonb`**, preserving JSON typing (strings remain JSON-quoted, numbers remain JSON numbers, and nested objects/arrays stay structured).
- **`->>` (get JSON object field as text):** Extracts a key or array element and returns it as plain SQL **`text`** (unquoted), allowing direct string comparisons or type casts like `::int`.
- **`@>` (contains):** Tests whether the left `jsonb` value contains the right `jsonb` key-value structure as a subset, returning a **`boolean`** (`true` or `false`).
- **`?` (key exists):** Tests whether a top-level string key exists inside the `jsonb` object, returning a **`boolean`** (`true` or `false`).

~~~sql
-- 1. -> returns jsonb (e.g., '"Ryzen 7 7730U"'::jsonb)
SELECT attributes -> 'cpu' AS cpu_jsonb FROM products WHERE category = 'laptop';

-- 2. ->> returns plain text (e.g., 'Ryzen 7 7730U')
SELECT attributes ->> 'cpu' AS cpu_text FROM products WHERE category = 'laptop';

-- 3. @> returns boolean true/false (filters rows where wireless is true)
SELECT name, (attributes @> '{"wireless": true}') AS is_wireless FROM products;

-- 4. ? returns boolean true/false (filters rows that have a top-level 'pages' key)
SELECT name, (attributes ? 'pages') AS has_pages FROM products;
~~~

### 4. How can a GIN index on a `jsonb` column change query performance?

A Generalized Inverted Index (GIN) on a `jsonb` column indexes the internal keys and values inside JSON documents so PostgreSQL can jump directly to matching rows instead of performing a full sequential table scan. On tables with substantial row counts, a GIN index (`USING GIN (attributes)`) dramatically speeds up containment queries (`@>`) and key-existence checks (`?`, `?|`, `?&`) by converting `Seq Scan` plans into `Bitmap Index Scan` plans.

The tradeoff is slightly slower `INSERT` and `UPDATE` operations because PostgreSQL must update the inverted index entries whenever a JSON document changes. Additionally, a standard GIN index on `attributes` **does not help** with queries that cast extracted text values for range comparisons or wildcard pattern matching—such as `WHERE (attributes ->> 'pages')::int >= 500` or `WHERE (attributes ->> 'author') LIKE '%Martin%'`—because those operations evaluate extracted `text`/`int` expressions rather than `jsonb` containment operators.

~~~sql
CREATE INDEX idx_products_attributes ON products USING GIN (attributes);

-- Speeds up with GIN index:
EXPLAIN ANALYZE SELECT name FROM products WHERE attributes @> '{"wireless": true}';

-- Does NOT use the default GIN index:
EXPLAIN ANALYZE SELECT name FROM products WHERE (attributes ->> 'author') LIKE '%Martin%';
~~~

### 5. Where could PostgreSQL + `jsonb` replace a MongoDB deployment, and where would MongoDB still be the better fit?

PostgreSQL with `jsonb` can effectively replace MongoDB when an application benefits from managing relational and semi-structured data inside a single database engine. In terms of **transactions**, PostgreSQL provides full multi-row, multi-table ACID compliance out of the box. For **joins**, PostgreSQL excels whenever document data in `jsonb` needs to be joined with normalized relational tables such as `users`, `orders`, or `payments`. For **schema enforcement**, PostgreSQL lets developers lock down critical columns with strict types, foreign keys, and `CHECK` constraints while keeping only variable attributes flexible in `jsonb`.

However, MongoDB remains a better fit when the entire domain consists of deeply nested, rapidly evolving documents with minimal relational joins, or when **horizontal scaling** via native, built-in auto-sharding across many commodity nodes is required from day one. While PostgreSQL scales vertically very efficiently and supports read replicas and table partitioning, native distributed sharding is much simpler in MongoDB.

~~~sql
-- Combining relational tables + JSONB filtering in one ACID-compliant query
SELECT o.id AS order_id, p.name, p.attributes ->> 'cpu' AS cpu
FROM orders o
JOIN products p ON p.id = o.product_id
WHERE p.attributes @> '{"ram_gb": 16}';
~~~

---

## Part B: Hands-On Exercise — Product Catalog

### Task 1: Schema

~~~sql
CREATE TABLE products (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    price NUMERIC(10, 2) NOT NULL,
    attributes JSONB
);
~~~

### Task 2: Insert Data

~~~sql
INSERT INTO products (name, category, price, attributes) VALUES
    ('Clean Code', 'book', 499.00, '{"author": "Robert C. Martin", "pages": 464}'),
    ('ThinkPad E14', 'laptop', 64999.00, '{"ram_gb": 16, "cpu": "Ryzen 7 7730U", "storage_gb": 512}'),
    ('Wireless Mouse', 'accessory', 799.00, '{"color": "black", "wireless": true}'),
    ('Designing Data-Intensive Applications', 'book', 899.00, '{"author": "Martin Kleppmann", "pages": 616}'),
    ('Gaming Laptop Pro', 'laptop', 92999.00, '{"ram_gb": 32, "cpu": "Intel i7-14700HX", "gpu": "RTX 4060"}');
~~~

### Task 3: Query by Category-Specific Attribute

~~~sql
-- Category 1: laptop (unique attributes: ram_gb, cpu)
SELECT name, attributes ->> 'cpu' AS cpu
FROM products
WHERE category = 'laptop'
  AND (attributes ->> 'ram_gb')::int >= 16;

-- Category 2: book (unique attributes: author, pages)
SELECT name, attributes ->> 'author' AS author, (attributes ->> 'pages')::int AS pages
FROM products
WHERE category = 'book'
  AND (attributes ->> 'pages')::int >= 500;

-- Category 3: accessory (unique attributes: color, wireless)
SELECT name, attributes ->> 'color' AS color
FROM products
WHERE category = 'accessory'
  AND (attributes ->> 'wireless')::boolean = true;
~~~

### Task 4: Containment Query

~~~sql
SELECT name FROM products WHERE attributes @> '{"wireless": true}';
~~~

### Task 5: Update JSONB Without Altering the Table

~~~sql
UPDATE products
SET attributes = attributes || '{"discount_pct": 10}'
WHERE name = 'Wireless Mouse';
~~~

### Task 6: Index and Compare

~~~sql
-- Before creating the GIN index
EXPLAIN ANALYZE
SELECT name, attributes ->> 'cpu' AS cpu
FROM products
WHERE category = 'laptop'
  AND (attributes ->> 'ram_gb')::int >= 16;

EXPLAIN ANALYZE
SELECT name FROM products WHERE attributes @> '{"wireless": true}';

-- Create GIN index on attributes
CREATE INDEX idx_products_attributes ON products USING GIN (attributes);

-- After creating the GIN index
EXPLAIN ANALYZE
SELECT name, attributes ->> 'cpu' AS cpu
FROM products
WHERE category = 'laptop'
  AND (attributes ->> 'ram_gb')::int >= 16;

EXPLAIN ANALYZE
SELECT name FROM products WHERE attributes @> '{"wireless": true}';
~~~

*Observation:* On a tiny 5-row table, PostgreSQL's query planner may still choose a `Seq Scan` even after `CREATE INDEX` because reading 1 data page sequentially is cheaper than reading both an index page and a heap page; on larger tables (thousands of rows), the `@>` containment query switches to a `Bitmap Index Scan` on `idx_products_attributes`, whereas the `(attributes ->> 'ram_gb')::int >= 16` cast continues to scan unless an expression B-tree index is added.

### Task 7: MongoDB Comparison (`mongosh`)

~~~javascript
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

// Equivalent of Task 3 queries in mongosh
db.products.find(
  { category: "laptop", "attributes.ram_gb": { $gte: 16 } },
  { _id: 0, name: 1, "attributes.cpu": 1 }
);

db.products.find(
  { category: "book", "attributes.pages": { $gte: 500 } },
  { _id: 0, name: 1, "attributes.author": 1, "attributes.pages": 1 }
);

db.products.find(
  { category: "accessory", "attributes.wireless": true },
  { _id: 0, name: 1, "attributes.color": 1 }
);
~~~

#### Differences in Syntax, Indexing, and Ease of Use
- **Syntax:** PostgreSQL uses SQL (`SELECT ... WHERE`) with `->>` text extraction, `::int` type casting, and `@>` containment operators, whereas `mongosh` uses JavaScript-style method calls (`db.products.find(...)`), quoted dot-notation (`"attributes.ram_gb"`), and `$`-prefixed comparison operators (`$gte`).
- **Indexing:** PostgreSQL uses a single `GIN` index (`USING GIN (attributes)`) for general JSONB containment/key queries, whereas MongoDB uses targeted B-tree indexes on nested paths (`db.products.createIndex({ "attributes.ram_gb": 1 })`) or wildcard indexes (`{ "attributes.$**": 1 }`).
- **Ease of Use:** MongoDB feels more concise and natural when querying pure JSON documents without type casts (`::int`), whereas PostgreSQL is much easier when enforcing relational constraints, ACID transactions, and joins across multiple tables.
