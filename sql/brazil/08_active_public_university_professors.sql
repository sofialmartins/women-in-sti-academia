-- Query 08 | Count active public university professors
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    COUNT(DISTINCT CPF_MASC) AS qtd_docentes_publicas_exercicio
FROM
    `raw.SUP_DOCENTE_2023`
WHERE
    TP_ORGANIZACAO_ACADEMICA = '1'
    AND (TP_CATEGORIA_ADMINISTRATIVA = '1' OR TP_CATEGORIA_ADMINISTRATIVA = '2' OR TP_CATEGORIA_ADMINISTRATIVA = '3')
    AND TP_SITUACAO = '1';
