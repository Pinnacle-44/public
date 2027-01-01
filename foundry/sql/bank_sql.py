"""Week 2 SQL starter set (DRAFT). Schema, seed rows, 12 prompts with reference
queries. BOX ONLY: holds the reference queries. tools/build_sql.py builds from it."""
SCHEMA = """CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, city TEXT, joined TEXT);
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, placed TEXT, status TEXT);
CREATE TABLE items (order_id INTEGER, sku TEXT, qty INTEGER, unit_cents INTEGER);"""
SEED = """INSERT INTO customers VALUES (1,'Ann','Boston','2025-01-10'),(2,'Bo','Denver','2025-03-02'),(3,'Cy','Boston','2025-06-21'),(4,'Di','Austin','2026-01-05'),(5,'Ed','Denver','2026-02-14'),(6,'Flo','Austin','2026-04-30');
INSERT INTO orders VALUES (101,1,'2026-01-03','paid'),(102,1,'2026-02-10','paid'),(103,2,'2026-02-11','cancelled'),(104,3,'2026-03-01','paid'),(105,3,'2026-03-15','pending'),(106,4,'2026-03-20','paid'),(107,5,'2026-04-02','paid'),(108,1,'2026-04-18','pending'),(109,2,'2026-05-05','paid'),(110,5,'2026-05-09','cancelled');
INSERT INTO items VALUES (101,'pen',10,150),(101,'pad',2,500),(102,'ink',1,1200),(103,'pen',5,150),(104,'pad',4,500),(104,'ink',2,1200),(105,'pen',20,150),(106,'cap',3,900),(107,'pen',2,150),(107,'cap',1,900),(107,'pad',1,500),(108,'ink',3,1200),(109,'pad',6,500),(109,'pen',4,150),(110,'cap',2,900);"""
# (tier, bar minutes, prompt, reference query, hand-written expected rows or None)
Q = [
 ("SELECT", 5, "Name and city of every customer in Boston, by name.",
  "SELECT name, city FROM customers WHERE city = 'Boston' ORDER BY name", [["Ann", "Boston"], ["Cy", "Boston"]]),
 ("SELECT", 5, "Id and placed date of every order placed in March 2026, earliest first.",
  "SELECT id, placed FROM orders WHERE placed BETWEEN '2026-03-01' AND '2026-03-31' ORDER BY placed", [[104, "2026-03-01"], [105, "2026-03-15"], [106, "2026-03-20"]]),
 ("SELECT", 5, "Each distinct order status, once, in alphabetical order.",
  "SELECT DISTINCT status FROM orders ORDER BY status", [["cancelled"], ["paid"], ["pending"]]),
 ("SELECT", 6, "Name and joined date of the 3 customers who joined most recently, newest first.",
  "SELECT name, joined FROM customers ORDER BY joined DESC LIMIT 3", [["Flo", "2026-04-30"], ["Ed", "2026-02-14"], ["Di", "2026-01-05"]]),
 ("JOIN", 8, "Order id and customer name for every paid order, by order id.",
  "SELECT o.id, c.name FROM orders o JOIN customers c ON c.id = o.customer_id WHERE o.status = 'paid' ORDER BY o.id", [[101, "Ann"], [102, "Ann"], [104, "Cy"], [106, "Di"], [107, "Ed"], [109, "Bo"]]),
 ("JOIN", 8, "Name of every customer who has never placed an order, by name.",
  "SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.id WHERE o.id IS NULL ORDER BY c.name", [["Flo"]]),
 ("JOIN", 10, "Order id and order total in cents (qty times unit_cents, summed over its items) for every order, largest total first, then by order id.",
  "SELECT order_id, SUM(qty * unit_cents) AS total FROM items GROUP BY order_id ORDER BY total DESC, order_id", None),
 ("GROUP BY", 8, "Every customer name with how many orders they have placed in any status (0 when none), by name.",
  "SELECT c.name, COUNT(o.id) FROM customers c LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name ORDER BY c.name", [["Ann", 3], ["Bo", 2], ["Cy", 2], ["Di", 1], ["Ed", 2], ["Flo", 0]]),
 ("GROUP BY", 10, "Units sold per sku, counting paid orders only: sku and units, most units first, then by sku.",
  "SELECT i.sku, SUM(i.qty) AS units FROM items i JOIN orders o ON o.id = i.order_id WHERE o.status = 'paid' GROUP BY i.sku ORDER BY units DESC, i.sku", [["pen", 16], ["pad", 13], ["cap", 4], ["ink", 3]]),
 ("GROUP BY", 10, "Name and paid-order count of every customer with at least 2 paid orders, by name.",
  "SELECT c.name, COUNT(*) FROM customers c JOIN orders o ON o.customer_id = c.id WHERE o.status = 'paid' GROUP BY c.id, c.name HAVING COUNT(*) >= 2 ORDER BY c.name", [["Ann", 2]]),
 ("GROUP BY", 10, "For every customer who has ordered: name, date of first order, date of latest order, by name.",
  "SELECT c.name, MIN(o.placed), MAX(o.placed) FROM customers c JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name ORDER BY c.name", None),
 ("GROUP BY", 12, "Paid revenue in cents per city: every city once, 0 when it has no paid orders, by city.",
  "SELECT c.city, COALESCE(SUM(i.qty * i.unit_cents), 0) FROM customers c LEFT JOIN orders o ON o.customer_id = c.id AND o.status = 'paid' LEFT JOIN items i ON i.order_id = o.id GROUP BY c.city ORDER BY c.city", [["Austin", 2700], ["Boston", 8100], ["Denver", 5300]]),
]
