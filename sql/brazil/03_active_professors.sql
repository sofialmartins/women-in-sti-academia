-- Query 03 | Count active professors
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    TP_SITUACAO,
    COUNT(DISTINCT CPF_MASC) AS QTD_DOCENTES
FROM `raw.SUP_DOCENTE_2023`
WHERE CAST(TP_SITUACAO AS STRING) = '1'
GROUP BY TP_SITUACAO;
