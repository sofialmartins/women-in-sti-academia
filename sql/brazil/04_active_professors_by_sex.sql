-- Query 04 | Count active professors by sex
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    TP_SEXO,
    COUNT(DISTINCT CPF_MASC) AS QTD_DOCENTES
FROM `raw.SUP_DOCENTE_2023`
WHERE CAST(TP_SITUACAO AS STRING) = '1'
GROUP BY TP_SEXO;
