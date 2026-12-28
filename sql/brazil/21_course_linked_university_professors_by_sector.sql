-- Query 21 | Count active course-linked university professors by sector
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
  CASE
    WHEN CAST(d.TP_CATEGORIA_ADMINISTRATIVA AS STRING) IN ('1', '2', '3') THEN 'Pública'
    WHEN CAST(d.TP_CATEGORIA_ADMINISTRATIVA AS STRING) IN ('4', '5', '7') THEN 'Privada'
    ELSE 'Outras'
  END AS REDE_ENSINO,
  COUNT(DISTINCT d.CPF_MASC) AS QT_DOCENTES_COM_CINE
FROM
  raw.SUP_DOCENTE_2023 d
INNER JOIN
  raw.SUP_DOCENTE_CURSO_2023 dc
  ON d.CO_DOCENTE = dc.CO_DOCENTE AND d.CO_IES = dc.CO_IES
INNER JOIN
  raw.SUP_CURSO_2023 c
  ON dc.CO_CURSO = c.CO_CURSO AND dc.CO_IES = c.CO_IES
WHERE
  CAST(d.TP_SITUACAO AS STRING) = '1'
  AND CAST(d.TP_ORGANIZACAO_ACADEMICA AS STRING) = '1'
GROUP BY
  REDE_ENSINO
ORDER BY
  REDE_ENSINO;
