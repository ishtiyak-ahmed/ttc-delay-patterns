import evidence from './data/evidence.json'
import publication from './data/publication-evidence.json'
import { fmt } from './format'

import type { FigureId } from './figure-catalog'
const assets = import.meta.glob('/public/figures/*.svg', { query: '?raw', import: 'default', eager: true }) as Record<string,string>
export function FigureGraphic({ id, compact = false }: { id: FigureId; compact?: boolean }) {
  return <div className={`figure-graphic ${compact && id==='concentration' ? 'has-compact' : ''}`}><div className="svg-graphic" dangerouslySetInnerHTML={{ __html: assets[`/public/figures/${id}.svg`] }} />{compact && id==='concentration' && <ConcentrationCompact />}</div>
}
function ConcentrationCompact(){
 const bus=evidence.modes.find(r=>r.source_mode==='bus')!
 const groups=[['MFDV · diversion-coded',evidence.bus.codes.find(r=>r.raw_code==='MFDV')!],['Records exceeding 60 minutes',evidence.bus.long]] as const
 return <div className="concentration-compact"><p>Bus · January 2025–August 2026</p>{groups.map(([title,row])=><div key={title}><h4>{title}</h4>{([['Record share',row.recorded_incidents,bus.recorded_incidents,false],['Minute share',row.recorded_delay_minutes,bus.recorded_delay_minutes,true]] as const).map(([label,n,total,minutes])=><div className="compact-share-row" key={label}><span className="compact-share-label">{label}</span><span className="compact-track" aria-hidden="true"><span className={`compact-bar ${minutes?'minutes':''}`} style={{width:`${100*(n/total)/.5}%`}}/></span><span className="compact-share-value">{pct(n,total)}</span></div>)}<div className="compact-scale" aria-hidden="true"><span>0%</span><span>25%</span><span>50%</span></div></div>)}<p>Common 0–50% scale. The two groups overlap; their totals must not be added.</p></div>
}
const pct = (n: number,d: number) => `${(100*n/d).toFixed(2)}%`
export function FigureValues({ id }: { id: FigureId }) {
  if (id === 'concentration') {
    const bus=evidence.modes.find(r=>r.source_mode==='bus')!
    const rows=[['MFDV', evidence.bus.codes.find(r=>r.raw_code==='MFDV')!],['Over 60 minutes',evidence.bus.long],['Intersection',evidence.bus.overlap],['Union',evidence.bus.union]] as const
    return <table><caption>Bus recorded population and shares; groups overlap</caption><thead><tr><th>Group</th><th>Records</th><th>Record share</th><th>Minutes</th><th>Minute share</th></tr></thead><tbody>{rows.map(([name,r])=><tr key={name}><th scope="row">{name}</th><td>{fmt(r.recorded_incidents)}</td><td>{pct(r.recorded_incidents,bus.recorded_incidents)}</td><td>{fmt(r.recorded_delay_minutes)}</td><td>{pct(r.recorded_delay_minutes,bus.recorded_delay_minutes)}</td></tr>)}</tbody></table>
  }
  if (id==='subway') return <table><caption>Actual monthly Subway zero-minute shares</caption><thead><tr><th>Month</th><th>Zero records</th><th>All records</th><th>Zero share</th></tr></thead><tbody>{evidence.monthly.map(r=><tr key={r.month_start}><th scope="row">{r.month_start.slice(0,7)}</th><td>{fmt(r.subway.zero_minute_incidents)}</td><td>{fmt(r.subway.recorded_incidents)}</td><td>{pct(r.subway.zero_minute_incidents,r.subway.recorded_incidents)}</td></tr>)}</tbody></table>
  if(id==='persistence')return <table><caption>Monthly Bus MFDV ranks and Subway line leaders; ties retained</caption><thead><tr><th>Month</th><th>MFDV count rank</th><th>MFDV minute rank</th><th>Subway count leader</th><th>Subway minute leader</th></tr></thead><tbody>{evidence.monthly.map((r,i)=><tr key={r.month_start}><th scope="row">{r.month_start.slice(0,7)}</th><td>{publication.monthly_codes[i].MFDV.count_rank}</td><td>{publication.monthly_codes[i].MFDV.minute_rank}</td><td>{r.count_leaders.join(' / ')}</td><td>{r.minute_leaders.join(' / ')}</td></tr>)}</tbody></table>
  if(id==='enrichment')return <table><caption>Accepted-description coverage of the unchanged incident population</caption><thead><tr><th>Stage</th><th>Records covered</th><th>Share of 176,004</th></tr></thead><tbody><tr><th>Before recovery</th><td>{fmt(evidence.enrichment.before_records)}</td><td>{pct(evidence.enrichment.before_records,evidence.totals.recorded_incidents)}</td></tr><tr><th>After recovery</th><td>{fmt(evidence.enrichment.after_records)}</td><td>{pct(evidence.enrichment.after_records,evidence.totals.recorded_incidents)}</td></tr></tbody></table>
  return null
}
export function ScopeTable(){return <div className="table-scroll" role="region" aria-label="Selected dataset scope" tabIndex={0}><table><caption>Selected reporting windows and source records</caption><thead><tr><th>Mode</th><th>Observed dates</th><th>Records</th><th>Recorded minutes</th></tr></thead><tbody>{evidence.modes.map(r=><tr key={r.source_mode}><th scope="row">{r.source_mode==='lrt'?'LRT':r.source_mode[0].toUpperCase()+r.source_mode.slice(1)}</th><td>{r.first_observed_date}–{r.last_observed_date}</td><td>{fmt(r.recorded_incidents)}</td><td>{fmt(r.recorded_delay_minutes)}</td></tr>)}</tbody></table></div>}
export function SourceLinks(){return <ul className="source-links">{evidence.modes.map(r=><li key={r.source_mode}><strong>{r.source_mode==='lrt'?'LRT':r.source_mode}</strong>: <a href={r.portal_url}>official dataset</a> · <a href={r.source_url}>selected resource URL</a> · <code>{r.resource_id}</code></li>)}</ul>}
export function Provenance(){return <details><summary>Inspect selected resource IDs and exact source checksums</summary><p>The website bundle manifest SHA-256 is <code>{evidence.provenance.bundle_manifest_sha256}</code>. Source versions are selected explicitly; observed dates do not prove complete reporting.</p>{evidence.provenance.selection.snapshots.map(s=><p key={s.mode}><strong>{s.mode}</strong><br />Resource <code>{s.resource_id}</code><br />Raw SHA-256 <code>{s.sha256}</code></p>)}</details>}
