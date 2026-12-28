-- Query 30 | Count active professors linked to courses with nonempty CINE codes
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    COUNT(DISTINCT d.CPF_MASC) AS QT_DOCENTES_UNICOS2

FROM `raw.SUP_DOCENTE_2023` d

INNER JOIN `raw.SUP_DOCENTE_CURSO_2023` dc
    ON d.CO_DOCENTE = dc.CO_DOCENTE
    AND d.CO_IES = dc.CO_IES

INNER JOIN `raw.SUP_CURSO_2023` c
    ON dc.CO_CURSO = c.CO_CURSO
    AND dc.CO_IES = c.CO_IES

WHERE CAST(d.TP_SITUACAO AS STRING) = '1'
    AND c.CO_CINE_ROTULO IS NOT NULL
    AND TRIM(CAST(c.CO_CINE_ROTULO AS STRING)) <> '';
