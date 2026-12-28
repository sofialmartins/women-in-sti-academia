-- Query 28 | Count active university professors in selected STI fields by broad CINE field and sex
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
  SUBSTR(CAST(c.CO_CINE_ROTULO AS STRING), 1, 2)
    AS CO_CINE_AREA_GERAL,

  CASE SUBSTR(CAST(c.CO_CINE_ROTULO AS STRING), 1, 2)
    WHEN '05' THEN 'Ciências naturais, matemática e estatística'
    WHEN '06' THEN 'Computação e Tecnologias da Informação e Comunicação'
    WHEN '07' THEN 'Engenharia, produção e construção'
    ELSE 'Outras'
  END AS AREA_GERAL,

  CASE CAST(d.TP_SEXO AS STRING)
    WHEN '1' THEN '1 - Feminino'
    WHEN '2' THEN '2 - Masculino'
    ELSE 'Outros'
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
  CO_CINE_AREA_GERAL,
  AREA_GERAL,
  SEXO

ORDER BY
  CO_CINE_AREA_GERAL,
  SEXO;
