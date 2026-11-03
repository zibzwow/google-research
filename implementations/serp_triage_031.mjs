// R031. Deterministic, evidence-limited triage; NOT Google scoring software.
export function diagnoseR031(input) {
  const c=input?.context ?? {};
  const f=input?.facts ?? {};
  const guards=[];
  if (f.gscQueryRowMissing === true) guards.push("gsc_missing_query_not_zero");
  if (f.competitorCanonicalClaim === true && f.ownerVerified !== true) guards.push("owner_only_canonical_unverified");
  if (f.rankTrend === "not_found") guards.push("censored_rank_not_101");
  if (f.coreUpdateOverlap === true) guards.push("update_overlap_not_causality");
  if (f.sameHostResults > 2) guards.push("site_diversity_not_hard_cap");
  if (f.ctrTrend !== undefined) guards.push("ctr_not_navboost");
  const result=(rule,status,hypotheses,checks)=>{
    return {rule,status,hiddenStage:"unknown",hiddenGoogleScore:null,causalClaim:false,hypotheses,checks,guards:[...new Set(guards)]};
  };
  const required=["query","country","device","language","mode","capturedAt","provider","rankDepth","targetUrl"];
  if (required.some(k=>typeof c[k]!=="string" && (k!=="rankDepth" || typeof c[k]!=="number") || c[k] === "" || c[k] == null)) {
    return result("D00","measurement_incomplete",["instrument_data_missing"],["verify_exact_query_geo_device_timestamp_url_and_depth"]);
  }
  if (c.provider === "vendor" && !c.vendorMeasuredAt) return result("D00","measurement_incomplete",["vendor_export_not_measurement"],["recover_vendor_last_measured_timestamp"]);
  if (c.comparable === false) return result("D07","measurement_noncomparable",["geo_device_language_or_mode_changed"],["resample_same_search_context"]);
  if (f.ownerVerified === true && f.indexState === "not_indexed") return result("D03","index_state_observed",["url_not_indexed_as_inspected"],["check_http_robots_noindex_content_canonical_and_inspection_date"]);
  if (f.ownerVerified === true && f.selectedCanonical === "different") return result("D04","identity_state_observed",["selected_canonical_differs"],["compare_declared_and_selected_urls_and_redirect_chain"]);
  if (f.migrationEvent === true) return result("D05","migration_confounded",["url_identity_transfer_in_progress"],["track_both_urls_crawl_and_canonical_before_after"]);
  if (f.multipleSimultaneousChanges === true) return result("D14","causality_unidentified",["simultaneous_interventions_confound"],["separate_changes_and_choose_controls"]);
  if (f.rankTrend === "not_found" && f.ownerVerified === true && f.indexState === "indexed") return result("D06","hidden_stage_ambiguous",["retrieval_or_rank_or_serving_or_measurement"],["check_intent_source_types_rank_depth_and_exact_url"]);
  if (f.clicksTrend === "down" && f.rankTrend === "stable" && f.impressionsTrend === "stable") return result("D01","traffic_presentation_observed",["ctr_or_serp_presentation_change"],["compare_snippet_ctr_serp_features_and_query_mix"]);
  if (f.impressionsTrend === "down" && f.rankTrend === "stable") return result("D02","demand_mix_ambiguous",["demand_or_query_mix_or_impression_eligibility"],["check_fixed_query_demand_and_source_mix"]);
  if (f.sitewideDown === true) return result("D11","sitewide_observation",["sitewide_technical_quality_or_update"],["check_security_server_indexing_update_window_and_controls"]);
  if (f.rankTrend === "down") return result("D10","ranking_observation",["relative_relevance_quality_competition_or_serving"],["compare_fixed_query_serp_content_links_and_site_changes"]);
  if (f.referringDomainsTrend === "up" && ["stable","not_found"].includes(f.rankTrend)) return result("D12","links_effect_undetermined",["links_unseen_ineligible_irrelevant_or_other_bottleneck"],["verify_link_source_quality_and_discovery_without_claiming_saturation"]);
  if (f.ctrTrend === "up" && f.rankTrend === "up") return result("D13","behavior_causality_undetermined",["rank_exposure_and_clicks_confounded"],["compare_position_normalized_click_and_snippet_history"]);
  if (typeof f.sameHostResults === "number" && f.sameHostResults > 2) return result("D08","serving_observation",["site_diversity_exception_possible"],["capture_exact_ranked_urls_and_context"]);
  if (f.sourceMixChanged === true) return result("D09","intent_observation",["source_type_mix_changed"],["classify_top_results_by_intent_at_matched_times"]);
  if (f.stableOwnedControls === true) return result("D15","design_only",["controlled_test_feasible_not_yet_causal"],["preregister_outcome_treatment_control_and_processing_check"]);
  return result("UNKNOWN","insufficient_evidence",["several_unresolved_causes"],["collect_index_identity_serp_and_query_context"]);
}
