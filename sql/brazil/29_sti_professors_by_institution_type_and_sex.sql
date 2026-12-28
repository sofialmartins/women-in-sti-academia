-- Query 29 | Count active professors in selected STI fields by institution type and sex
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
  CAST(d.TP_ORGANIZACAO_ACADEMICA AS STRING) AS ORG_DOCENTE,
  CAST(i.TP_ORGANIZACAO_ACADEMICA AS STRING) AS ORG_IES,

  CASE CAST(i.TP_ORGANIZACAO_ACADEMICA AS STRING)
    WHEN '1' THEN 'Universidade'
    WHEN '2' THEN 'Centro Universitário'
    WHEN '3' THEN 'Faculdade'
    WHEN '4' THEN 'Instituto Federal'
    WHEN '5' THEN 'CEFET'
    ELSE 'Outros/Não informado'
  END AS ORGANIZACAO_ACADEMICA,

  CASE CAST(d.TP_SEXO AS STRING)
    WHEN '1' THEN 'Feminino'
    WHEN '2' THEN 'Masculino'
    ELSE 'Não informado'
  END AS SEXO,

  COUNT(DISTINCT d.CPF_MASC) AS QT_DOCENTES_CTI

FROM
  `raw.SUP_DOCENTE_2023` d

INNER JOIN
  `raw.SUP_DOCENTE_CURSO_2023` dc
  ON d.CO_DOCENTE = dc.CO_DOCENTE
  AND d.CO_IES = dc.CO_IES

INNER JOIN
  `raw.SUP_CURSO_2023` c
  ON dc.CO_CURSO = c.CO_CURSO
  AND dc.CO_IES = c.CO_IES

LEFT JOIN
  `raw.SUP_IES_2023` i
  ON d.CO_IES = i.CO_IES

WHERE
  CAST(d.TP_SITUACAO AS STRING) = '1'

  AND SUBSTR(CAST(c.CO_CINE_ROTULO AS STRING), 1, 4) IN (
    '0512', '0521', '0531', '0532', '0533',
    '0541', '0542', '0588',
    '0612', '0613', '0614', '0615', '0616', '0688',
    '0710', '0711', '0712', '0713', '0714', '0715', '0716',
    '0721', '0722', '0723', '0724', '0725', '0732', '0788'
  )

GROUP BY
  ORG_DOCENTE,
  ORG_IES,
  ORGANIZACAO_ACADEMICA,
  SEXO

ORDER BY
  ORG_DOCENTE,
  ORG_IES,
  SEXO;
