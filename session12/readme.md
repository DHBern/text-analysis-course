# Session 12. 


## Example of classification with traditional ML and LLMs

- M. M.  Hicke, Rebecca, Yuri Bizzoni, Pascale Feldkamp, and Ross Deans Kristensen-McLachlan. “Says Who? Effective Zero-Shot Annotation of Focalization.” In Computational Humanities Research 2025, edited by Taylor Arnold, Margherita Fantoli, and Ruben Ros. Anthology of Computers and the Humanities, 2025. https://doi.org/10.63744/xxqzxENxsh3b.


## More on validation

- **Precision** = *When the model says internal, how often is it right?*
- **Recall** = *Of the real internal cases, how many does it find?*
- **F1** = the harmonic mean of the two. It is only high if **both** are high.

**Which one matters depends on the question**:
- I want to quote examples → precision: what I quote must be correct.
- I want to find all the cases → recall: missing cases are the problem.
- I want to count and compare (e.g. "women make more requests than men") → both.

### Validating without a ground truth: topics and maps

There is no accuracy for BERTopic or PCA. What we can do:
- **Read**: name each topic from its paragraphs, not only from its top words (exercise 1 of session 8).
- **Stability**: other settings. A topic that disappears with another setting is less strong.
- **Crosstab** with what we know: the novels, or our annotated sample.
- **Word intrusion** (Chang et al. 2009): add a word from another topic to the top words. Can a reader spot it? If not, the topic is not coherent.
- PCA: **explained variance** (how much the map shows) and **loadings** (what the axes mean).




---

## BERTopic, step by step

**The pipeline: everything is something we have seen**

| Step | Tool in BERTopic | Where we saw it, or something like it |
|---|---|---|
| 1. Embed | sentence-transformer | Transformers and contextual embeddings (session 7) |
| 2. Reduce | **UMAP** | **PCA** (session 11): another way to reduce dimensions |
| 3. Cluster | HDBSCAN | New, but the idea is the map of session 11: close dots form groups |
| 4. Count words | CountVectorizer | Bag of Words (session 5) |
| 5. Describe | c-TF-IDF | TF-IDF (session 5), with one document per topic |

- Steps 1-3 build the groups from meaning
- Steps 4-5 describe them with words

**PCA and UMAP: same goal, different method**

Both turn many dimensions into a few. Compare them on the board:

| | PCA (session 11) | UMAP (BERTopic) |
|---|---|---|
| Input in our sessions | TF-IDF of the chunks: ~7,000 dimensions, one per word | Embeddings of the paragraphs: 384 dimensions, which we cannot name |
| What it tries to keep | The largest differences between all the documents (global) | Who is a neighbour of whom (local) |
| Kind of method | Linear: each axis is a weighted sum of words | Non-linear: it can bend the space |
| Can we read the axes? | Yes, with the loadings (*forrester*, *brett*, *bull*...) | No: the axes have no meaning |
| How much does it keep? | Explained variance (about 20% for PC1 + PC2) | No equivalent number |
| Same result every time? | Yes | No: it depends on the seed (`random_state`) |
| Distances between groups | Mean something | Not reliable: only the neighbours count |
| Number of dimensions | 2, to draw the map | 5, to help the clustering (2 only to draw a map) |

Why BERTopic uses UMAP: topics are groups of neighbours, which is what UMAP keeps. PCA keeps the large differences, and the large difference in our corpus is the novel.

BERTopic accepts PCA instead of UMAP.


## https://dokumentation.stadtgeschichtebasel.ch/frag-mich-was/
