-- Query 02 | Count non-null professor codes (not distinct)
-- Source: Brazilian Higher Education Census 2023, Inep / SEDAP+.
-- Original notebook order; query logic retained.
-- The original notebook also records an unsuccessful DISTINCT professor-code check.
-- This file retains the primary query only; the unsuccessful attempt remains in the original notebook.

SELECT
    COUNT(CO_DOCENTE) AS QTD_TOTAL_DOCENTES
FROM
`raw.SUP_DOCENTE_2023`;
