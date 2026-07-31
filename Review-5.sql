SELECT  c.customer_id,c.name,a.account_id,a.account_type,a.balance
FROM customers c
JOIN accounts a
ON c.customer_id = a.customer_id;


SELECT account_id,
    SUM(
    CASE
    WHEN txn_type = 'Deposit' THEN amount
    ELSE 0 
    END) AS total_deposits,
    SUM(
    CASE 
    WHEN txn_type = 'Withdrawal' THEN amount
    ELSE 0 
    END) AS total_withdrawals
FROM transactions
GROUP BY account_id;



SELECT c.customer_id, c.name, SUM(a.balance) AS total_balance
FROM customers c
JOIN accounts a ON c.customer_id = a.customer_id
GROUP BY c.customer_id, c.name
HAVING SUM(a.balance) > 50000; 


SELECT c.customer_id,c.name,l.loan_id,l.loan_amount,l.status,c.credit_score
FROM customers c
JOIN loans l
ON c.customer_id = l.customer_id
WHERE l.status = 'Active' AND c.credit_score < 600;


SELECT a.account_id,a.account_type
FROM accounts a
LEFT JOIN transactions t 
ON a.account_id = t.account_id
AND t.txn_date >= CURRENT_DATE - INTERVAL 90 DAY
WHERE t.account_id IS NULL;
