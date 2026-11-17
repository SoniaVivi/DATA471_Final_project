# task09_gutenberg

Project Gutenberg authorship: each line of `.txt` is a 500-word passage; predict its author.
Gutenberg headers/license text are stripped, the first two and last passage of every book are
dropped (title pages, contents, end matter), passages containing the author's surname are
dropped, and at most 200 passages are sampled per book.

Split **by book**: every passage of a book is in the same split, so no book appears in two
splits. Books are assigned per author to get as close to 70/20/10 of that author's passages
as possible, which keeps class proportions similar across splits.

| Split | Rows | Share |
| --- | --- | --- |
| train | 13006 | 68.1% |
| dev | 4125 | 21.6% |

| Class | train | dev |
| --- | --- | --- |
| 0 = Austen, Jane | 6.5% | 5.5% |
| 1 = Dickens, Charles | 10.5% | 9.7% |
| 2 = Twain, Mark | 7.8% | 9.7% |
| 3 = Doyle, Arthur Conan | 10.3% | 9.4% |
| 4 = Wells, H. G. (Herbert George) | 11.5% | 12.3% |
| 5 = Hardy, Thomas | 13.8% | 14.5% |
| 6 = London, Jack | 9.7% | 9.7% |
| 7 = Conrad, Joseph | 8.0% | 8.2% |
| 8 = Alcott, Louisa May | 11.4% | 11.6% |
| 9 = Wharton, Edith | 10.4% | 9.4% |

**Files:** `{train,dev}.txt` and `.CT`. `classes.txt` maps label ids to authors.

This package holds the train and dev splits. Test inputs are released separately; see the course schedule.
