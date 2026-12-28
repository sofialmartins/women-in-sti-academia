-- Query 11 | Count public universities
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    COUNT(DISTINCT CO_IES) AS qtd_universidades_publicas
FROM
    `raw.SUP_IES_2023`
WHERE
    TP_ORGANIZACAO_ACADEMICA = '1'
    AND (TP_CATEGORIA_ADMINISTRATIVA = '1' OR TP_CATEGORIA_ADMINISTRATIVA = '2' OR TP_CATEGORIA_ADMINISTRATIVA = '3');
