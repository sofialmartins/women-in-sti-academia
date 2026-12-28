-- Query 01 | Count distinct masked professor identifiers
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.

SELECT
    COUNT(DISTINCT CPF_MASC) AS QTD_TOTAL_CPFS
FROM
`raw.SUP_DOCENTE_2023`;
