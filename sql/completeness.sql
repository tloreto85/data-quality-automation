SELECT COUNT(*) FROM target WHERE id IS NULL OR account_id IS NULL OR amount_cents IS NULL OR currency IS NULL OR status IS NULL OR event_date IS NULL;
