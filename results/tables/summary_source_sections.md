# Which abstract section does the summary content come from?

Values = average share of summary bigrams found in each input section.

| system     |   BACKGROUND |   OBJECTIVE |   METHODS |   RESULTS |   OTHER | cut_off_summaries   | starts_with_first_input_sentence   |
|:-----------|-------------:|------------:|----------:|----------:|--------:|:--------------------|:-----------------------------------|
| TextRank   |        0.149 |       0.113 |     0.311 |     0.427 |   0.001 | 0/50                | 7/50                               |
| DistilBART |        0.375 |       0.169 |     0.303 |     0.147 |   0.005 | 7/50                | 13/50                              |
