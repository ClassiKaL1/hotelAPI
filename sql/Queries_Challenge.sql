## Number of reservations and revenue per hotel
SELECT 
     h.name AS hotel, COUNT(r.id) AS number_of_reservations, COALESCE(SUM(r.total_price), 0) AS revenue
FROM hotels h
LEFT JOIN reservations r
       ON r.hotel_id = h.id
      AND r.status = 'active'
GROUP BY h.id, h.name
ORDER BY revenue DESC;

## Customers without reservations
SELECT 
    c.*
FROM customers c
LEFT JOIN reservations r 
ON r.customer_id = c.id
WHERE r.id IS NULL;

## Top 5 hotels by revenue
SELECT 
    h.name AS hotel,
    SUM(r.total_price) AS revenue
FROM hotels h
JOIN reservations r ON r.hotel_id = h.id
WHERE r.status = 'active'
GROUP BY h.id, h.name
ORDER BY revenue DESC
LIMIT 5;

-- A little Note: With EXPLAIN upfront we can see that the hotel/reservations join above uses the
-- FK index on reservations.hotel_id (type = ref), not a full table scan for optimizations reasons.
-- EXPLAIN only reveals the optimizer's chosen plan — it does not choose or
-- improve it itself. It is like /* + */ hints in Oracle It is a tool to help you understand what the optimizer is doing, and to help you tune your queries!!