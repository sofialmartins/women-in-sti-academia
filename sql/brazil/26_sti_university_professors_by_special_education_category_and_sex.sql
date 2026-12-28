-- Query 26 | Count active university professors with positive special-education records by category and sex
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
  CASE
    -- 4. Sobreposição entre dois ou mais grupos
    WHEN (
      CASE WHEN (
        CAST(d.IN_DEFICIENCIA_CEGUEIRA AS STRING) = '1'
        OR CAST(d.IN_DEFICIENCIA_BAIXA_VISAO AS STRING) = '1'
        OR CAST(d.IN_DEFICIENCIA_SURDEZ AS STRING) = '1'
        OR CAST(d.IN_DEFICIENCIA_AUDITIVA AS STRING) = '1'
        OR CAST(d.IN_DEFICIENCIA_FISICA AS STRING) = '1'
        OR CAST(d.IN_DEFICIENCIA_SURDOCEGUEIRA AS STRING) = '1'
        OR CAST(d.IN_DEFICIENCIA_MULTIPLA AS STRING) = '1'
        OR CAST(d.IN_DEFICIENCIA_INTELECTUAL AS STRING) = '1'
      ) THEN 1 ELSE 0 END

      +

      CASE WHEN (
        CAST(d.IN_TGD AS STRING) = '1'
        OR CAST(d.IN_AUTISMO AS STRING) = '1'
      ) THEN 1 ELSE 0 END

      +

      CASE WHEN
        CAST(d.IN_DEFICIENCIA_SUPERDOTACAO AS STRING) = '1'
      THEN 1 ELSE 0 END
    ) >= 2
    THEN '4 - Sobreposição'

    -- 1. Registro afirmativo de deficiência
    WHEN (
      CAST(d.IN_DEFICIENCIA_CEGUEIRA AS STRING) = '1'
      OR CAST(d.IN_DEFICIENCIA_BAIXA_VISAO AS STRING) = '1'
      OR CAST(d.IN_DEFICIENCIA_SURDEZ AS STRING) = '1'
      OR CAST(d.IN_DEFICIENCIA_AUDITIVA AS STRING) = '1'
      OR CAST(d.IN_DEFICIENCIA_FISICA AS STRING) = '1'
      OR CAST(d.IN_DEFICIENCIA_SURDOCEGUEIRA AS STRING) = '1'
      OR CAST(d.IN_DEFICIENCIA_MULTIPLA AS STRING) = '1'
      OR CAST(d.IN_DEFICIENCIA_INTELECTUAL AS STRING) = '1'
    )
    THEN '1 - Deficiência'

    -- 2. Registro afirmativo de TGD ou TEA
    WHEN (
      CAST(d.IN_TGD AS STRING) = '1'
      OR CAST(d.IN_AUTISMO AS STRING) = '1'
    )
    THEN '2 - TGD/TEA'

    -- 3. Registro afirmativo de altas habilidades/superdotação
    WHEN
      CAST(d.IN_DEFICIENCIA_SUPERDOTACAO AS STRING) = '1'
    THEN '3 - Altas habilidades/Superdotação'

    -- 5. Nenhum indicador específico afirmativo
    ELSE '5 - Sem especificação'

  END AS CATEGORIA_EDUCACAO_ESPECIAL,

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

  -- 4. Indicador geral afirmativo
  AND CAST(d.IN_DEFICIENCIA AS STRING) = '1'

GROUP BY
  CATEGORIA_EDUCACAO_ESPECIAL,
  SEXO

ORDER BY
  CATEGORIA_EDUCACAO_ESPECIAL,
  SEXO;
