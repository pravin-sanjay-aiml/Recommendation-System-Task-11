# Recommendation System

An end-to-end, multi-phase content-based recommendation system built from scratch using the **MovieLens `ml-latest-small`** dataset. The project covers data exploration, item feature engineering, user profile modeling, filter-bubble analysis, and time-based offline evaluation[cite: 1, 2, 3, 4, 6, 7, 8].

---

##  Dataset Summary
* **Users:** 610[cite: 1]
* **Movies:** 9,742 total (9,724 with ratings)[cite: 1, 2]
* **Ratings:** 100,836 explicit feedback events (0.5–5.0 scale)[cite: 1, 2]
* **Tags:** 3,683 free-text tags across 1,572 movies[cite: 1, 4]

---

##  Project Structure

```text
.
├── 01_phase1_recsys_basics.ipynb        # Phase 1: Problem formulation & zero-query framing
├── 02_phase2_feedback_matrix.ipynb      # Phase 2: User-item feedback matrix & sparsity analysis
├── 03_phase3_item_profiles.ipynb        # Phase 3: Multi-hot genre encoding & release year scaling
├── 04_phase4_tfidf.ipynb                # Phase 4: TF-IDF vectorization over genres and user tags
├── 05_phase5_cosine_similarity.ipynb    # Phase 5: Cosine similarity matrix & item-item ranking
├── 06_phase6_user_profiles.ipynb        # Phase 6: User profile modeling & personalized top-N ranking
├── 07_phase7_strengths_weaknesses.ipynb # Phase 7: Cold-start trade-offs, filter bubble & MMR
├── 08_phase8_capstone.ipynb             # Phase 8: Reusable pipeline, grid search & offline evaluation
├── recsys_utils.py                      # Utilities for data loading, evaluation, and scoring
└── scores/                              # Automated rubric scores (phase01.json - phase08.json)
