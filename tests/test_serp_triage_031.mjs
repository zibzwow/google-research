import test from "node:test";
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {diagnoseR031} from "../implementations/serp_triage_031.mjs";

const cases=JSON.parse(readFileSync(new URL("../fixtures/triage_scenarios_031.json",import.meta.url),"utf8"));
for(const item of cases){
  test(item.id,()=>{
    const result=diagnoseR031(item.input);
    assert.equal(result.rule,item.expect.rule);
    assert.equal(result.status,item.expect.status);
    if(item.expect.guard)assert.ok(result.guards.includes(item.expect.guard));
    assert.equal(result.hiddenStage,"unknown");
    assert.equal(result.hiddenGoogleScore,null);
    assert.equal(result.causalClaim,false);
    assert.ok(!JSON.stringify(result).includes("Navboost_score"));
  });
}
test("case corpus has unique identifiers",()=>{
  assert.equal(new Set(cases.map(c=>c.id)).size,cases.length);
});
test("unknown selected canonical on competitor cannot force D04",()=>{
  const c=structuredClone(cases.find(c=>c.id==="s31_wrong_gsc_selected_canonical_competitor").input);
  assert.notEqual(diagnoseR031(c).rule,"D04");
});
test("vendor export date cannot replace measured rank date",()=>{
  const c=structuredClone(cases.find(c=>c.id==="s22_vendor_valid_dated_rank").input);
  delete c.context.vendorMeasuredAt;
  c.context.exportedAt="2026-11-03T15:00:00Z";
  assert.equal(diagnoseR031(c).rule,"D00");
});
test("CTR mutation never produces an inferred Navboost score",()=>{
  const c=structuredClone(cases.find(c=>c.id==="s10_clicks_down_ranks_and_impressions_stable").input);
  c.facts.ctrTrend="up";
  const r=diagnoseR031(c);
  assert.equal(r.hiddenGoogleScore,null);
  assert.equal(r.causalClaim,false);
  assert.ok(r.guards.includes("ctr_not_navboost"));
});
test("URL indexed and absent never yields a candidate-stage assignment",()=>{
  const c=structuredClone(cases.find(c=>c.id==="s09_indexed_but_absent_top100").input);
  c.facts.sameHostResults=4;
  const r=diagnoseR031(c);
  assert.equal(r.hiddenStage,"unknown");
  assert.equal(r.rule,"D06");
});
test("GSC query omission must not become zero demand",()=>{
  const c=structuredClone(cases.find(c=>c.id==="s21_missing_anonymous_GSC_row").input);
  const r=diagnoseR031(c);
  assert.ok(r.guards.includes("gsc_missing_query_not_zero"));
  assert.equal(r.hiddenStage,"unknown");
});
