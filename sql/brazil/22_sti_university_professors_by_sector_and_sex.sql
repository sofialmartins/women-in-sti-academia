-- Query 22 | Count active university professors in selected STI fields by sector and sex
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
  CASE
    WHEN CAST(d.TP_CATEGORIA_ADMINISTRATIVA AS STRING)
      IN ('1', '2', '3') THEN 'Pública'
    WHEN CAST(d.TP_CATEGORIA_ADMINISTRATIVA AS STRING)
      IN ('4', '5', '7') THEN 'Privada'
    ELSE 'Outras'
  END AS REDE_ENSINO,

  CAST(d.TP_SEXO AS STRING) AS TP_SEXO,

  CASE
    WHEN CAST(d.TP_SEXO AS STRING) = '1' THEN 'Feminino'
    WHEN CAST(d.TP_SEXO AS STRING) = '2' THEN 'Masculino'
    ELSE 'Não informado'
  END AS DS_SEXO,

  COUNT(DISTINCT d.CPF_MASC) AS QT_DOCENTES_UNICOS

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
WHERE
  -- 1. Docentes em exercício
  CAST(d.TP_SITUACAO AS STRING) = '1'

  -- 2. Vínculo em universidades
  AND CAST(d.TP_ORGANIZACAO_ACADEMICA AS STRING) = '1'

  -- 3. Recorte das 28 áreas detalhadas da Cine Brasil
  AND SUBSTR(CAST(c.CO_CINE_ROTULO AS STRING), 1, 4) IN (
    '0512', '0521',
    '0531', '0532', '0533',
    '0541', '0542', '0588',
    '0612', '0613', '0614',
    '0615', '0616', '0688',
    '0710', '0711', '0712',
    '0713', '0714', '0715', '0716',
    '0721', '0722', '0723',
    '0724', '0725', '0732', '0788'
  )
GROUP BY
  REDE_ENSINO,
  TP_SEXO,
  DS_SEXO
ORDER BY
  REDE_ENSINO,
  TP_SEXO;
