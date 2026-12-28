-- Query 10 | Cross-check distinct active university professors
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    COUNT(DISTINCT CPF_MASC) AS total_docentes_unicos_exercicio
FROM
    `raw.SUP_DOCENTE_2023`
WHERE
    TP_ORGANIZACAO_ACADEMICA = '1'
    AND TP_SITUACAO = '1';
