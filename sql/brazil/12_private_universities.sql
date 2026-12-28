-- Query 12 | Count private universities
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    COUNT(DISTINCT CO_IES) AS qtd_universidades_privadas
FROM
    `raw.SUP_IES_2023`
WHERE
    TP_ORGANIZACAO_ACADEMICA = '1'
    AND (TP_CATEGORIA_ADMINISTRATIVA = '4' OR TP_CATEGORIA_ADMINISTRATIVA = '5' OR TP_CATEGORIA_ADMINISTRATIVA = '6' OR TP_CATEGORIA_ADMINISTRATIVA = '7');
