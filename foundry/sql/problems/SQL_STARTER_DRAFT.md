*S2-01* (SELECT, 5 min) Name and city of every customer in Boston, by name.
*S2-02* (SELECT, 5 min) Id and placed date of every order placed in March 2026, earliest first.
*S2-03* (SELECT, 5 min) Each distinct order status, once, in alphabetical order.
*S2-04* (SELECT, 6 min) Name and joined date of the 3 customers who joined most recently, newest first.
*S2-05* (JOIN, 8 min) Order id and customer name for every paid order, by order id.
*S2-06* (JOIN, 8 min) Name of every customer who has never placed an order, by name.
*S2-07* (JOIN, 10 min) Order id and order total in cents (qty times unit_cents, summed over its items) for every order, largest total first, then by order id.
*S2-08* (GROUP BY, 8 min) Every customer name with how many orders they have placed in any status (0 when none), by name.
*S2-09* (GROUP BY, 10 min) Units sold per sku, counting paid orders only: sku and units, most units first, then by sku.
*S2-10* (GROUP BY, 10 min) Name and paid-order count of every customer with at least 2 paid orders, by name.
*S2-11* (GROUP BY, 10 min) For every customer who has ordered: name, date of first order, date of latest order, by name.
*S2-12* (GROUP BY, 12 min) Paid revenue in cents per city: every city once, 0 when it has no paid orders, by city.
