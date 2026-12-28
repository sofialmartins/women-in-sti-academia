-- Query 15 | Count active university professors by sector and sex
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    CASE
        WHEN TP_CATEGORIA_ADMINISTRATIVA IN ('1', '2', '3') THEN 'Pública'
        WHEN TP_CATEGORIA_ADMINISTRATIVA IN ('4', '5', '6', '7') THEN 'Privada'
    END AS rede_universidade,
    TP_SEXO,
    COUNT(DISTINCT CPF_MASC) AS qtd_docentes
FROM
    `raw.SUP_DOCENTE_2023`
WHERE
    TP_ORGANIZACAO_ACADEMICA = '1'
    AND TP_SITUACAO = '1'
GROUP BY
    rede_universidade,
    TP_SEXO
ORDER BY
    rede_universidade,
    TP_SEXO;
