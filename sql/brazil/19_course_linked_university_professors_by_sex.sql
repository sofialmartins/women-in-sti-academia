-- Query 19 | Count active course-linked university professors by sex
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
  CAST(d.TP_SEXO AS STRING) AS TP_SEXO,
  CASE
    WHEN CAST(d.TP_SEXO AS STRING) = '1' THEN 'Feminino'
    WHEN CAST(d.TP_SEXO AS STRING) = '2' THEN 'Masculino'
    ELSE 'Não informado'
  END AS DS_SEXO,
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
  TP_SEXO,
  DS_SEXO
ORDER BY
  TP_SEXO;
