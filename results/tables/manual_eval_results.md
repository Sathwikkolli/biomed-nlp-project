# Manual evaluation (12 documents, blind A/B)



| system     |   documents |   faithfulness_mean |   main_finding_mean |   readability_mean |   docs_with_unsupported_claim |   docs_with_omission |
|:-----------|------------:|--------------------:|--------------------:|-------------------:|------------------------------:|---------------------:|
| DistilBART |          12 |                4.58 |                0.25 |               3.67 |                             2 |                   12 |
| TextRank   |          12 |                5    |                1.17 |               3    |                             0 |                   10 |

## Notes

- PMID 39675683 / DistilBART: Only background and study design; no survival result (OS 4 to 10 months) and no quality-of-life finding. Space before full stops.
- PMID 39675683 / TextRank: Background, design and randomisation only; the overall-survival benefit (main result) is missing.
- PMID 39676189 / DistilBART: Background only (COVID-19 distress, well-being priority); no outcome of the mindfulness intervention.
- PMID 39676189 / TextRank: Reports significant decreases in PSS, GAD7 and PHQ9 (stress, anxiety, depression). Misses improved mindfulness and WHO quality of life. Dense with abbreviations and p-values.
- PMID 39680515 / DistilBART: Restates the study aim only; drops the article ("Study explores"). No cost-effectiveness result.
- PMID 39680515 / TextRank: Gives effect (0.47 vs 0.43) and costs (GBP 5,526 vs 5,099) but not the conclusion that ASCOT is not cost-effective.
- PMID 39680823 / DistilBART: Background and hypothesis only; no survival results. Last sentence lacks a full stop.
- PMID 39680823 / TextRank: Reports 2-year MFS in the AS subgroup (76.0%) but not the overall 72.9% or that the primary end point was not met; the selection could mislead a reader into thinking the trial succeeded.
- PMID 39681780 / DistilBART: Background and aim; drops the names of the two treatments ("two 12-week in-person group treatments"). No results.
- PMID 39681780 / TextRank: Pain, depressed mood and verbal learning results with the Tai Chi advantage. Misses feasibility and acceptability. Statistical wording hard for lay readers.
- PMID 39695496 / DistilBART: Correctly states no significant difference in time to antidepressant response (main finding), paraphrased. Misses the baseline predictors of response.
- PMID 39695496 / TextRank: Background questions, method and a secondary null result; the main result (no faster response with aiTBS) is not stated.
- PMID 39695579 / DistilBART: Background on the treatment gap and task-shifting only; no findings.
- PMID 39695579 / TextRank: Aim, method and the facilitator sub-themes; barriers missing. The reference conclusion (pivot to a smartphone app) is not in the input, so no summary could capture it.
- PMID 39699896 / DistilBART: Background and design only; no result on effectiveness or safety.
- PMID 39699896 / TextRank: States the significant SF-36-PFS improvement (effective). Misses safety. The long list of secondary outcomes adds little.
- PMID 39709135 / DistilBART: Background only. "A comprehensive intervention ... is lacking in China": the source says it is lacking in general; "in China" is added by the model (minor unsupported change of scope).
- PMID 39709135 / TextRank: Aim and the significant improvements in CRF, PSEFSM, activity, sleep, anxiety, depression and QoL. Very long sentences.
- PMID 39727036 / DistilBART: Background only. Garbled text: "The presence of the presence requires special attention"; missing punctuation. No result.
- PMID 39727036 / TextRank: Design and the main result (no difference between FFR-guided PCI and CABG with or without bifurcation lesions, no interaction). Heavy with hazard ratios.
- PMID 39740619 / DistilBART: Factual error: "Suicidal attempt was observed in 3 patients in iCbt + TAU group and 30 patients" - source says 2 patients in TAU; 30 is the number who completed follow-up. Summary is also cut off mid-sentence. The automatic number check missed this because 30 occurs in the source.
- PMID 39740619 / TextRank: Gives suicide attempts (3 vs 2) without saying the difference was not significant; misses faster short-term improvements. Fragment "(iCBT + TAU = 97, TAU = 93)." reads badly.
- PMID 39770886 / DistilBART: Design and the renal-function safety result. Misses the BMI increase and preserved bone mineral content.
- PMID 39770886 / TextRank: Aim and list of measured outcomes only; no results.
