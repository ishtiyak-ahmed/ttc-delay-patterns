export const figureInfo = {
  pipeline: ['Source-to-report architecture', 'The local batch workflow separates preserved bytes, staging, curated values, SQL, dictionary enrichment, the Power BI bundle and the independent static website projection.'],
  concentration: ['Bus frequency and recorded-minute concentration', 'MFDV and records over 60 minutes are overlapping populations. Both use a common percentage scale; count and minute shares have different denominators.'],
  subway: ['Subway zero-minute composition', '29,669 of 45,475 Subway records report zero minutes. The monthly line uses all twenty observed months on a zero-to-100% scale.'],
  persistence: ['Monthly leadership depends on the measure', 'Rank-one months for Bus MFDV and exact raw-line leadership for Subway. These descriptive patterns do not establish cause.'],
  enrichment: ['Incident-weighted description coverage', 'The same 176,004-record denominator before and after reviewed encoding recovery. Code-entry coverage uses a different denominator.'],
  grains: ['Alternative analytical grains', 'Each fact partitions the same selected records. Facts cannot be summed together or joined to invent unsupported intersections.'],
  semantic: ['Implemented Power BI relationship contract', 'All thirteen active single-direction paths are represented: ten shared Mode/Month paths and three category-specific paths. ReportingGaps is a date-detail table, not another incident population.'],
} as const
export type FigureId = keyof typeof figureInfo
