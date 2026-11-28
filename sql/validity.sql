SELECT COUNT(*) FROM target WHERE currency NOT IN ('USD') OR status NOT IN ('posted','pending') OR amount_cents <= 0;
