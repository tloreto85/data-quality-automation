SELECT ABS(COALESCE((SELECT SUM(amount_cents) FROM source),0)-COALESCE((SELECT SUM(amount_cents) FROM target),0));
