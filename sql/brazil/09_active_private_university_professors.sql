-- Query 09 | Count active private university professors
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    COUNT(DISTINCT CPF_MASC) AS qtd_docentes_privadas_exercicio
FROM
    `raw.SUP_DOCENTE_2023`
WHERE
    TP_ORGANIZACAO_ACADEMICA = '1'
    AND (TP_CATEGORIA_ADMINISTRATIVA = '4' OR TP_CATEGORIA_ADMINISTRATIVA = '5' OR TP_CATEGORIA_ADMINISTRATIVA = '6' OR TP_CATEGORIA_ADMINISTRATIVA = '7')
    AND TP_SITUACAO = '1';
