-- 1. Summary


SELECT
    run_id,
    COUNT(*) AS total_cases,
    SUM(passed) AS passed_cases,
    ROUND(AVG(json_valid) * 100, 1) AS json_valid_pct,
    ROUND(AVG(passed) * 100, 1) AS pass_rate_pct
FROM eval_results
GROUP BY run_id;

-- 2. Summary grouped by language 

SELECT
    expected_language,
    run_id,
    COUNT(*) AS total_cases,
    SUM(passed) AS passed_cases,
    ROUND(AVG(json_valid) * 100, 1) AS json_valid_pct,
    ROUND(AVG(passed) * 100, 1) AS pass_rate_pct
FROM eval_results
GROUP BY run_id, expected_language;

-- 3. Inspect failed cases

SELECT
    case_num,
    customer_message,
    expected_status,
    actual_status,
    expected_next_step,
    actual_next_step
FROM eval_results
WHERE passed = 0;
