# 30k Songs Analysis

CSC17104 - Lập trình cho Khoa học Dữ liệu (Programming for Data Science), đồ án cuối kỳ.

## Thành viên

| Thành viên | MSSV | Câu hỏi phụ trách | Việc khác |
|---|---|---|---|
| Vo Thai Thanh | 24122023 | Q4, Q6 | Thu thập dữ liệu và EDA (`01a`, `01b`), code dùng chung trong `src/` |
| Nguyen Tuan Lam | 24122006 | Q1, Q3 | `01b` mục 2.3–2.6; notebook `02_q1_variants`, `02_q3_genre_longevity` |
| Nguyen Duc Tam | 24122013 | Q2, Q5 | Notebook `02_q2_vocal_instrumental`, `02_q5_major_minor` |

## Dữ liệu

- **Tên:** 30000 Spotify Songs
- **Nguồn:** TidyTuesday 2020-01-21 - https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-01-21 (bản trên Kaggle: https://www.kaggle.com/datasets/joebeachcapital/30000-spotify-songs)
- **Ai thu thập, thu thập thế nào:** Kaylin Pavlik, qua Spotify Web API bằng package R `spotifyr`, từ các playlist công khai; cộng đồng R4DS (TidyTuesday) công bố ngày 2020-01-21. Bản trên Kaggle do Joakim Arvidsson đăng lại năm 2023. Chi tiết ở `01a`.
- **Giấy phép:** repo TidyTuesday: CC0-1.0. Bản Kaggle: Open Database License (ODbL v1.0).
- **Notebook công khai liên quan:**
  - Adam Miller, *Classifying Songs by Genre using its Features* (UC Irvine Math 10, 2024) - https://rayzhangzirui.github.io/math10sp24/final_project_demo/milleradamchristopher.html. Xem tương quan giữa các đặc trưng và dùng k-means để gom bài theo thể loại. Q6 của nhóm là học có giám sát (biết nhãn), chia train/test theo nghệ sĩ để tránh rò rỉ, so mô hình bằng macro-F1 và phân tích lỗi ở bài thuộc nhiều thể loại.
  - Calum Webb, *Tidy Tuesday 21/01/2020: Spotifyr. Hierarchical clusters of popular songs by audio features* - https://cjrwebb.github.io/posts/spotifyr/. Vẽ dendrogram các bài phổ biến bằng phân cụm phân cấp trên đặc trưng âm thanh, mục đích trực quan hóa. Nhóm không phân cụm; các câu hỏi của nhóm kiểm tra xu hướng và chênh lệch độ phổ biến kèm khoảng tin cậy.

## Câu hỏi

| # | Câu hỏi | Phụ trách | Loại | Tiêu chí |
|---|---|---|---|---|
| Q1 | Các bản biến thể (remix, remaster, edit, live, acoustic) và bài có nghệ sĩ góp giọng (feat.) khác bản gốc thế nào về độ phổ biến và đặc trưng âm thanh? | Nguyen Tuan Lam | non-ML | D3, D4, D5, D6 |
| Q2 | Trong cùng thể loại, bài không lời và bài nhiều lời nói có kém phổ biến hơn trên Spotify không? | Nguyen Duc Tam | non-ML | D3, D4, D5, D6 |
| Q3 | Thể loại nào giữ độ phổ biến của bài cũ lâu nhất? | Nguyen Tuan Lam | non-ML | D2, D4, D5, D6 |
| Q4 | Bài hát có ngắn dần trong thời streaming không, và bài ngắn có phổ biến hơn không? | Vo Thai Thanh | non-ML | D2, D4, D6 |
| Q5 | Trong từng tiểu thể loại, bài giọng thứ có buồn hơn (valence thấp hơn), khó nhảy hơn và kém phổ biến hơn bài giọng trưởng không? | Nguyen Duc Tam | non-ML | D4, D5, D6 |
| Q6 | Đặc trưng âm thanh có đoán được thể loại của bài hát không? | Vo Thai Thanh | ML | D6 |

## Tài liệu tham khảo

Các phương pháp dùng trong Q2, Q4, Q5 và Q6 làm theo tài liệu chính thức dưới đây.

- Dữ liệu và định nghĩa cột: README của TidyTuesday (link ở trên); Spotify Web API, audio features - https://developer.spotify.com/documentation/web-api/reference/get-audio-features
- Tương quan Spearman (Q4): `scipy.stats.spearmanr` - https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html
- Khoảng tin cậy bootstrap theo phân vị (Q2, Q4, Q5): B. Efron, R. Tibshirani, *An Introduction to the Bootstrap*, Chapman & Hall, 1993 (chương 13)
- Kiểm định Mann–Whitney U (Q2, Q5): `scipy.stats.mannwhitneyu` - https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.mannwhitneyu.html
- Tương quan rank-biserial làm effect size cho Mann–Whitney (Q2, Q5): D. S. Kerby, "The simple difference formula: an approach to teaching nonparametric correlation", *Comprehensive Psychology* 3, 2014
- Ngưỡng `instrumentalness` (0,5) và `speechiness` (0,33, 0,66) (Q2): Spotify Web API, audio features (link ở trên)
- Cross-validation theo nhóm, `GroupKFold`, `StratifiedGroupKFold` (Q6) - https://scikit-learn.org/stable/modules/cross_validation.html
- `Pipeline`, `ColumnTransformer` (Q6) - https://scikit-learn.org/stable/modules/compose.html
- `HistGradientBoostingClassifier` (Q6) - https://scikit-learn.org/stable/modules/ensemble.html
- Macro-F1 (Q6) - https://scikit-learn.org/stable/modules/model_evaluation.html
- Permutation importance (Q6) - https://scikit-learn.org/stable/modules/permutation_importance.html

## Phát hiện chính

- **Q1:** Bài có nghệ sĩ góp giọng có trung vị popularity cao hơn 12 điểm (53 so với 41), và giữ ở cả 6 thể loại. So với bản gốc của chính bài đó, bản remix thấp hơn 17 điểm, bản live thấp hơn 23 và bản acoustic thấp hơn 22. Bản remaster nhỉnh hơn (+6 trên 178 cặp) nhưng CI 95% [0; 13,5] chạm 0, nên chưa chắc chắn.
- **Q2:** Bài không lời (instrumentalness > 0,5) có trung vị popularity thấp hơn bài có lời 6–12 điểm ở `edm`, `latin`, `pop` và `r&b`, và khoảng cách vẫn giữ khi đổi ngưỡng, khi bỏ bài `popularity == 0` và khi chỉ xét 2016–2020; không phải chỉ vì bài không lời dồn vào `edm`. Ở `rock`, khoảng cách biến mất khi bỏ bài `popularity == 0`, còn `rap` không có khoảng cách. Bài nhiều lời nói gần như không khác biệt trên toàn tập (+1 điểm) vì hai chiều ngược nhau bù trừ: phổ biến hơn ở `pop` (+13, chỉ 79 bài), kém hơn một chút ở `rap` (−4).
- **Q3:** Với bài phát hành trước năm 2000, `rock` (trung vị 52) và `pop` (50,5) phổ biến ngang nhau: chênh −1,5 với CI 95% [−5,5; 3]. `rock` nổi bật về số lượng, với 2.076 bài cũ so với 256 bài của `pop`. `r&b` giảm nhiều nhất. Hố sâu ở thập niên 2000 chủ yếu do các bài có `track_popularity == 0`.
- **Q4:** Trung vị độ dài bài hát giảm từ 4,61 phút (1990) xuống 3,21 phút (2019), và thể loại nào cũng ngắn đi trong 2010–2020. Trong 2016–2020, bài 2,5–3,5 phút phổ biến hơn bài trên 4 phút chỉ ở `pop` (+9), `edm` (+8) và `r&b` (+5); `rock`, `latin` và `rap` không có khoảng cách rõ.
- **Q5:** "Giọng thứ thì buồn" không đúng ở đây: valence chênh −0,001 trên toàn tập, và 18/24 tiểu thể loại không có khác biệt rõ. Chỉ 2 tiểu thể loại `rock` có bài giọng thứ buồn hơn (−0,043), còn ở 4 tiểu thể loại gốc hip-hop (`urban contemporary`, `gangster rap`, `hip pop`, `latin hip hop`) bài giọng thứ lại vui hơn (+0,030 đến +0,053); mọi chênh lệch đều nhỏ (|r| ≤ 0,11). Không thấy bằng chứng giọng ảnh hưởng đến popularity (22/24 tiểu thể loại không có khác biệt rõ), và chênh lệch nhỏ về danceability mờ đi với bài phát hành 2016–2020.
- **Q6:** Mô hình tốt nhất (`HistGradientBoosting` đã tinh chỉnh, chia theo nghệ sĩ) đạt macro-F1 0,5424 trên tập test, so với 0,0529 của baseline đoán bừa. `edm`, `rock` và `rap` dễ đoán; `pop`, `latin` và `r&b` khó. `tempo` và `danceability` quan trọng nhất.

## Cách chạy

```bash
conda env create -f environment.yml
conda activate songs30k
python -m src.download_data      # lưu data/raw/spotify_songs.csv
jupyter lab                      # rồi chạy notebooks/ theo thứ tự: 01 -> 02 -> 03 -> 04
```

## Cấu trúc repo

```
README.md, environment.yml, LLM_USAGE.md
data/raw/, data/processed/   # không commit, tạo bằng src/download_data.py
src/                         # load.py (đọc dữ liệu, luật gán thể loại), preprocess.py (cột dẫn xuất, bộ lọc), download_data.py
notebooks/
  01a_collection_overview_numeric.ipynb        # thu thập dữ liệu, tổng quan, các cột số
  01b_categorical_missing_relationships.ipynb  # các cột phân loại, giá trị thiếu, quan hệ giữa các cột
  02_q<k>_<name>.ipynb                         # mỗi câu non-ML một notebook (Q1-Q5)
  03_q6_genre_classification.ipynb             # câu ML
  04_summary_reflection.ipynb                  # tổng kết và tự đánh giá
slides.pdf
```

## Cách nhóm làm việc với Git

Điểm cá nhân dựa một phần vào lịch sử Git, nên mỗi người commit phần mình làm từ tài khoản GitHub của mình.

### Cài đặt một lần

```bash
git clone https://github.com/tthanh1223/30k_Songs_Analysis.git
cd 30k_Songs_Analysis
git config user.name  "<tên của bạn>"            # trùng với tài khoản GitHub
git config user.email "<email GitHub của bạn>"
conda env create -f environment.yml
python -m src.download_data
```

### Quy trình hằng ngày

1. Không commit thẳng vào `main`. Bắt đầu từ `main` mới nhất và tạo nhánh cho phần của mình:
   ```bash
   git switch main
   git pull
   git switch -c q1-<name>
   ```
2. Commit từng bước nhỏ, có nghĩa. Message nói rõ đã thay đổi gì, ví dụ `Q1: add bootstrap CI for genre trend`, không ghi `update`.
   ```bash
   git add notebooks/02_q1_<name>.ipynb
   git commit -m "Q1: ..."
   git push -u origin q1-<name>
   ```
3. Mở pull request vào `main`. Một thành viên khác đọc rồi mới merge. Giữ pull request nhỏ: một phần của câu hỏi, không phải cả câu.
4. Nếu `main` đã thay đổi trong lúc làm, cập nhật nhánh trước khi mở pull request:
   ```bash
   git fetch
   git rebase origin/main
   git push --force-with-lease      # chỉ trên nhánh của mình, không bao giờ trên main
   ```

### Notebook và dữ liệu

- `data/` bị ignore. Mỗi người tự tạo lại bằng `python -m src.download_data`. Dữ liệu đã xử lý do code tạo ra, không commit.
- Trong lúc làm, xóa output trước khi commit để diff gọn. `nbdime` (`nbdiff`) giúp đọc diff của notebook.
- Trước khi nộp, mỗi người chạy **Restart & Run All** các notebook của mình theo thứ tự (01 → 02 → 03 → 04) và commit kèm output.
