SELECT COUNT(*) FROM target t LEFT JOIN accounts a ON t.account_id=a.id WHERE a.id IS NULL;
