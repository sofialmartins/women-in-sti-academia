-- Query 14 | Count active university professors by sex
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    TP_SEXO,
    COUNT(DISTINCT CPF_MASC) AS qtd_docentes_sexo
FROM
    `raw.SUP_DOCENTE_2023`
WHERE
    TP_ORGANIZACAO_ACADEMICA = '1'
    AND TP_SITUACAO = '1'
GROUP BY
    TP_SEXO;
