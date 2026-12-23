
-- =========================================
-- DATABASE CATEGORY FIELD TEST
-- =========================================

-- 1. Create database table
CREATE TABLE products (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    category VARCHAR(100)
);

-- 2. Insert test data
INSERT INTO products (id, name, category) VALUES
(1, 'Laptop', 'Electronics'),
(2, 'Chair', 'Furniture'),
(3, 'Apple', 'Groceries'),
(4, 'T-Shirt', 'Clothing'),
(5, 'Mobile', 'Electronics'),
(6, 'Desk', 'Furniture'),
(7, 'Shoes', 'Clothing'),
(8, 'Headphones', 'Electronics'),
(9, 'Notebook', 'Stationery'),
(10, 'Watch', 'Accessories'),
(11, 'Unknown', NULL),
(12, 'Special Item', 'Other'),
(13, 'Test Item', ''),
(14, 'Lowercase Test', 'electronics'),
(15, 'Uppercase Test', 'ELECTRONICS'),
(16, 'Numeric Test', '123');

-- 3. Display all records
SELECT * FROM products;

-- 4. Get unique categories
SELECT DISTINCT category FROM products;

-- 5. Count products by category
SELECT category, COUNT(*) AS total
FROM products
GROUP BY category;

-- 6. Find NULL categories
SELECT * FROM products
WHERE category IS NULL;

-- 7. Find empty categories
SELECT * FROM products
WHERE category = '';

-- 8. Search Electronics category
SELECT * FROM products
WHERE category = 'Electronics';

-- 9. Find duplicate categories
SELECT category, COUNT(*) AS total
FROM products
GROUP BY category
HAVING COUNT(*) > 1;

-- 10. Case-insensitive category search
SELECT * FROM products
WHERE LOWER(category) = 'electronics';

-- 11. Find categories containing special characters
SELECT * FROM products
WHERE category LIKE '%&%';

-- 12. Find records with numeric categories
SELECT * FROM products
WHERE category = '123';

-- 13. Update a category
UPDATE products
SET category = 'Technology'
WHERE id = 1;

-- 14. Delete a test record
DELETE FROM products
WHERE id = 16;

-- 15. Final verification
SELECT * FROM products
ORDER BY id;
