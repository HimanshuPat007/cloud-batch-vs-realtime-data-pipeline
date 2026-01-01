-- Daily event count
SELECT DATE(event_time), COUNT(*)
FROM events
GROUP BY DATE(event_time);

-- Revenue calculation
SELECT DATE(event_time), SUM(value)
FROM events
WHERE event_type = 'purchase'
GROUP BY DATE(event_time);
