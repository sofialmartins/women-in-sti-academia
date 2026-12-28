-- Query 23 | Check recorded race/color categories
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
  CAST(TP_COR_RACA AS STRING) AS TP_COR_RACA,
  COUNT(DISTINCT CPF_MASC) AS QT_DOCENTES
FROM
  `raw.SUP_DOCENTE_2023`
GROUP BY
  TP_COR_RACA
ORDER BY
  TP_COR_RACA;
