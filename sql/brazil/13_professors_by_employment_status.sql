-- Query 13 | Count professors by recorded employment status
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    TP_SITUACAO,
    COUNT(DISTINCT CPF_MASC) AS QTD_DOCENTES
FROM `raw.SUP_DOCENTE_2023`
GROUP BY TP_SITUACAO
ORDER BY TP_SITUACAO;
