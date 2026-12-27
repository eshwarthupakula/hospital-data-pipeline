-- 1. Revenue by branch
SELECT branch_id, COUNT(*) AS bills, SUM(total_bill) AS revenue,
       SUM(out_of_pocket_expenses) AS out_of_pocket
FROM billing GROUP BY branch_id ORDER BY revenue DESC;

-- 2. Insurance claim status
SELECT claim_status, COUNT(*) AS claims, SUM(total_bill) AS amount
FROM billing GROUP BY claim_status ORDER BY claims DESC;

-- 3. Top diagnoses
SELECT diagnosis, COUNT(*) AS cases
FROM appointments GROUP BY diagnosis ORDER BY cases DESC LIMIT 10;

-- 4. Busiest doctors
SELECT d.doctor_name, d.specialization, COUNT(*) AS appointments
FROM appointments a JOIN doctors d ON a.consulted_doctor_id = d.doctor_id
GROUP BY d.doctor_name, d.specialization ORDER BY appointments DESC LIMIT 10;

-- 5. Surgery outcomes
SELECT surgery_type, surgery_outcome, COUNT(*) AS total,
       ROUND(AVG(recovery_period_days),1) AS avg_recovery_days
FROM surgeries GROUP BY surgery_type, surgery_outcome ORDER BY total DESC LIMIT 10;

-- 6. Monthly appointments
SELECT DATE_TRUNC('month', date_of_consultation) AS month, COUNT(*) AS appointments
FROM appointments GROUP BY month ORDER BY month;

SELECT branch_id, COUNT(*) AS appointments, COUNT(DISTINCT patient_id) AS unique_patients FROM appointments GROUP BY branch_id ORDER BY appointments DESC;