SELECT segment AS start_hour, COUNT(*) AS observations,
       ROUND(AVG(actual),2) AS actual_mean,
       ROUND(AVG(expected),2) AS estimate_mean,
       ROUND(AVG(ABS(gap)),2) AS mae,
       ROUND(AVG(gap),2) AS underprediction,
       ROUND(AVG(ABS(actual-baseline)),2) AS baseline_mae,
       ROUND(AVG(ABS(actual-model)),2) AS model_mae
FROM predictions GROUP BY segment ORDER BY segment;
