-- Query 31 | Count active professors linked to courses with nonempty CINE codes by institution type and sex
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    CAST(d.TP_ORGANIZACAO_ACADEMICA AS STRING) AS CO_ORGANIZACAO,

    CASE CAST(d.TP_ORGANIZACAO_ACADEMICA AS STRING)
        WHEN '1' THEN 'Universidade'
        WHEN '2' THEN 'Centro Universitário'
        WHEN '3' THEN 'Faculdade'
        WHEN '4' THEN 'Instituto Federal'
        WHEN '5' THEN 'CEFET'
        ELSE 'Outros'
    END AS ORGANIZACAO_ACADEMICA,

    CAST(d.TP_SEXO AS STRING) AS TP_SEXO,

    CASE CAST(d.TP_SEXO AS STRING)
        WHEN '1' THEN 'Feminino'
        WHEN '2' THEN 'Masculino'
        ELSE 'Não informado'
    END AS SEXO,

    COUNT(DISTINCT d.CPF_MASC) AS QT_DOCENTES_UNICOS

FROM `raw.SUP_DOCENTE_2023` d

INNER JOIN `raw.SUP_DOCENTE_CURSO_2023` dc
    ON d.CO_DOCENTE = dc.CO_DOCENTE
    AND d.CO_IES = dc.CO_IES

INNER JOIN `raw.SUP_CURSO_2023` c
    ON dc.CO_CURSO = c.CO_CURSO
    AND dc.CO_IES = c.CO_IES

WHERE CAST(d.TP_SITUACAO AS STRING) = '1'
    AND c.CO_CINE_ROTULO IS NOT NULL
    AND TRIM(CAST(c.CO_CINE_ROTULO AS STRING)) <> ''

GROUP BY 1, 2, 3, 4

ORDER BY 1, 3;
