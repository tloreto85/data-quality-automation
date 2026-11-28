SELECT COUNT(*) FROM (SELECT id FROM target GROUP BY id HAVING COUNT(*) > 1) AS duplicates;
