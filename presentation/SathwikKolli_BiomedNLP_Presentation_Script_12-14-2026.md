# Presentation script (about 6 minutes)

Biomedical Text Summarization and Medical Entity Extraction Using Pretrained NLP Models. Sathwik Kolli.

About 735 words. Read at a calm pace with short pauses, and it comes to about 6 minutes. The time in brackets is a target for each slide.

---

**Slide 1: Title (0:15)**
Hello, I'm Sathwik Kolli. My project is biomedical text summarization and medical entity extraction using pretrained NLP models. This was an individual project: I did the data preparation, code, experiments, analysis and report myself.

**Slide 2: Objective and pipeline (0:25)**
The project has three parts. First, extracting chemical and disease names, comparing a dictionary baseline with the pretrained SciSpaCy model. Second, summarizing clinical trial abstracts, comparing TextRank with DistilBART. Third, checking whether the summaries stay faithful to the source. No model was trained or fine-tuned.

**Slide 3: Datasets (0:30)**
For entity extraction I used BC5CDR: 100 test abstracts with 2,056 gold entities. The training and development splits were used only to build the dictionary. For summarization I collected 50 structured abstracts of randomized trials from PubMed. The Conclusion section is the reference summary, and it is removed from the model input.

**Slide 4: Four systems (0:30)**
These are the four systems. The dictionary has about 3,700 entries and matches the longest entry first. SciSpaCy is used as it is. I implemented TextRank from scratch: a sentence-similarity graph ranked with PageRank. DistilBART is a pretrained model trained on news. I evaluated with entity F1, ROUGE with a significance test, entity checks, and a blind manual review.

**Slide 5: NER results (0:30)**
Under strict matching the systems are close: F1 0.760 for the dictionary and 0.771 for SciSpaCy. The dictionary is more precise; SciSpaCy has higher recall. With lenient matching SciSpaCy reaches 0.863, so many of its errors are only boundary errors. The dictionary's weakness is coverage: it misses 547 entities, against 302 for SciSpaCy.

**Slide 6: Entity extraction errors (0:25)**
The errors confirm this. The dictionary misses unseen terms like study codes, and it matches common words: "all" is tagged as a disease because ALL is a leukemia abbreviation. SciSpaCy mostly gets boundaries wrong, for example "exercise-isoproterenol" instead of "isoproterenol".

**Slide 7: ROUGE (0:25)**
On ROUGE the two summarizers are tied: ROUGE-L F1 is 0.200 for TextRank and 0.197 for DistilBART, and the Wilcoxon test gives p equals 0.74. If we stopped here, we would call them equal. The next slides show they are not.

**Slide 8: DistilBART copies the background (0:30)**
This is the key finding. Only 15 percent of DistilBART's content comes from the Results section, against 43 percent for TextRank. DistilBART mostly copies the Background. That is the lead bias of a news model: in news the key facts come first, but in a trial abstract the first sentences are background. Also, 7 of the 50 DistilBART summaries were cut off mid-sentence.

**Slide 9: Entity preservation (0:25)**
Neither system invents medical entities; entity support is almost 100 percent. Interestingly, the authors' own conclusions trigger 42 flags, because real conclusions add interpretation. So automatic checks are a screening tool, not a verdict.

**Slide 10: Manual evaluation (0:25)**
I evaluated 12 documents blind, with the two summaries shown as A and B. TextRank conveyed the main finding far more often: 1.17 out of 2, against 0.25 for DistilBART. TextRank was fully faithful; DistilBART had two unsupported claims, but it was more readable.

**Slide 11: Factual errors (0:35)**
These are errors ROUGE cannot see. DistilBART wrote that 30 patients attempted suicide; the source says 2. Thirty is the number who completed follow-up. DistilBART also added a claim about China that the source never makes. And TextRank is not risk-free: it reported the best subgroup's survival but left out that the trial's primary end point was not met.

**Slide 12: Strengths and weaknesses (0:20)**
In summary: the dictionary is precise but cannot generalize; SciSpaCy has the best recall; TextRank is faithful but dense; DistilBART is fluent but can state wrong facts. In this domain the simple extractive baseline was safer.

**Slide 13: Limitations and risks (0:25)**
Limitations: small samples, one annotator, an imperfect reference, and no fine-tuning. The risks are serious: a fluent summary with a wrong number or a missing safety finding can mislead a reader. These summaries should only support reading, with expert review, and never drive clinical decisions.

**Slide 14: Conclusion (0:20)**
To conclude: SciSpaCy beats the dictionary through recall, and ROUGE is not enough to judge biomedical summaries; faithfulness must be checked directly. Future work: fine-tune a summarizer on biomedical text, add an NLI-based fact checker, and combine the two NER systems. Thank you.
