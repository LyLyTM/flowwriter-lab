# flowwriter-lab

Kiểm toán exact-Fraction abstract arXiv:2612.45811 — *FlowWriter: Online
Handwritten Text Line Generation by Integrating Glyphs into Flow*
(Min-Si Ren, Yan-Ming Zhang, Yi Chen, Jing-Yu Liu, P. Shivakumara,
Cheng-Lin Liu, nộp 29/12/2026). Chỉ đọc abstract chính thức trên arXiv,
không tái lập thí nghiệm gốc.

FlowWriter là khung conditional flow matching sinh cả dòng chữ viết tay
online từ văn bản và một mẫu tham chiếu: biểu diễn gắn thẻ mạnh gán mỗi
điểm quỹ đạo với instance ký tự của nó, boundary token và tiến trình cục
bộ phân biệt các lần xuất hiện kề nhau của cùng một ký tự, một predictor
điều kiện theo người viết phân bổ số điểm cho từng ký tự, curriculum đi
từ ký tự rời tới dòng thật, và hậu huấn luyện kết hợp reward phong cách
với reward nhận dạng ký tự. Trên 4.000 dòng tiếng Trung từ 200 người
viết held-out: độ chính xác nhận diện người viết 64,3%, accurate rate
93,6%, correct rate 94,0%. Một mô hình tiếng Anh riêng đạt độ chính xác
ký tự 94,1% và style score 42,2% trên 1.087 dòng IAM-OnDB từ 36 người
viết held-out. Cho nhận dạng tiếng Trung, 100K dòng sinh ra cho độ chính
xác "gần" với 800K dòng ghép từ ký tự rời dùng layout thật. Abstract
không nêu bất kỳ số baseline nào, định nghĩa accurate/correct rate, mẫu
số của từng tỉ lệ (dòng hay ký tự), độ chính xác tuyệt đối của so sánh
100K/800K, cỡ từ vựng ký tự, hay khoảng tin cậy.

## Phát hiện

- **Đọc được nhưng không nhận ra người viết là phần lớn khoảng trống**:
  từ hai tỉ lệ biên 93,6% accurate và 64,3% nhận diện người viết, cận
  Fréchet cho thấy cả hai cùng đạt chỉ nằm trong [57,9%; 64,3%], và ít
  nhất 29,3 điểm phần trăm số dòng đọc được mà người viết không được
  nhận diện đúng. Chữ sinh ra dễ đọc hơn nhiều so với giống người viết
  gốc — hai mục tiêu của bài toán cách nhau gần 30 điểm.
- **64,3% là 128,6 lần mức đoán mò 200 người** (1/200 = 0,5%), nhưng
  vẫn hỏng 35,7%. Nếu tỉ lệ tính theo dòng thì đúng 2.572/4.000 dòng;
  accurate 3.744/4.000 và correct 3.760/4.000 cũng nguyên — abstract
  không nói mẫu số nên tính nhất quán này không chứng minh được đơn vị
  đo, và accurate/correct rate trong nhận dạng chữ thường tính theo ký
  tự chứ không theo dòng.
- **Khoảng correct − accurate chỉ 0,4 điểm** (16 dòng nếu tính theo
  dòng): gần như mọi ký tự "đúng" đều "chính xác" theo định nghĩa chặt
  hơn, nên phần nới lỏng định nghĩa đóng góp rất ít; lỗi còn lại 6,4%
  (accurate) và 6,0% (correct) là lỗi thật chứ không phải lỗi biên.
  Abstract không định nghĩa hai tỉ lệ nên không kiểm chứng được cách
  đọc này.
- **Hai ngôn ngữ không so trực tiếp được**: mô hình tiếng Anh là mô
  hình riêng, đánh giá trên 36 người viết (ít hơn 50/9 ≈ 5,56 lần) và
  1.087 dòng (ít hơn ~3,68 lần, nhưng ~30,19 dòng/người so với đúng
  20). Style score 42,2% không phải độ chính xác nhận diện — mức đoán
  mò 36 người là 2,78% — nên khoảng 22,1 điểm so với 64,3% của tiếng
  Trung trộn hai metric, hai mô hình và hai quy mô; độ chính xác ký tự
  94,1% (lỗi 5,9%) mới là số gần so được với accurate rate 93,6%.
- **100K "gần" 800K là tỉ lệ 1/8, tiết kiệm 7/8 = 87,5% dữ liệu**,
  nhưng abstract không cho độ chính xác tuyệt đối của cả hai phía nên
  "close" không định lượng được: chênh 0,1 điểm và chênh 2 điểm đều
  khớp câu chữ. So sánh còn trộn ba biến cùng lúc — số lượng (1/8),
  cách tạo (sinh chung cả dòng vs ghép ký tự rời) và layout (sinh vs
  layout thật) — nên không tách được đóng góp của quỹ đạo sinh chung.
  Quy mô cũng lớn hơn tập đánh giá nhiều: 100K là 25 lần, 800K là 200
  lần 4.000 dòng đánh giá.
- **Held-out là người viết, không phải ký tự**: abstract nhấn mạnh hàng
  nghìn ký tự phức tạp nhưng không nêu cỡ từ vựng, tỉ lệ ký tự trong
  tập đánh giá đã thấy khi huấn luyện, hay kết quả trên ký tự chưa
  thấy — khả năng tổng quát theo người viết được đo, theo ký tự thì
  không.
- **Reward và metric đánh giá cùng họ**: hậu huấn luyện dùng reward
  phong cách + nhận dạng ký tự, rồi đánh giá bằng nhận diện người viết
  + tỉ lệ nhận dạng. Abstract không nói bộ đánh giá có độc lập với mô
  hình reward hay không, nên mức độ tối ưu trực tiếp lên metric (và
  nguy cơ reward hacking) không loại trừ được từ abstract. Cũng không
  có ablation số cho gắn thẻ mạnh, boundary token, predictor phân bổ
  điểm hay curriculum.
- **Không baseline, không khoảng tin cậy**: abstract không in một con
  số phương pháp trước nào, nên không biết 64,3/93,6/94,0% hơn trạng
  thái trước bao nhiêu. Sai số chuẩn đồ chơi của 64,3% là ~0,76 điểm
  nếu 4.000 dòng độc lập, nhưng dòng cụm theo 200 người viết (20
  dòng/người) nên n hiệu dụng gần 200 cho sai số ~3,39 điểm — gấp hơn
  4 lần; độ chính xác in một thập phân vượt độ phân giải thật.

## Chạy

```bash
python3 -m unittest -q   # 11 test exact-Fraction
python3 benchmark.py     # in các bảng census
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Exact-Fraction audit of the FlowWriter abstract (arXiv:2612.45811),
using only numbers printed in the official abstract. On 4,000 Chinese
lines from 200 held-out writers, writer identification is 64.3%
(128.6x the 200-way chance level) while the accurate rate is 93.6%:
Fréchet bounds put lines that are both readable and writer-identified
in [57.9%, 64.3%], so at least 29.3 points of output is readable but
not attributed to the right writer. The correct–accurate gap is only
0.4 points. The English numbers come from a separate model on 36
writers and mix metrics (94.1% character accuracy, 42.2% style score —
not an identification accuracy), so they do not compare directly with
the Chinese ones. The 100K-generated vs 800K-assembled recognition
claim is a 1/8 data ratio (87.5% saving) but "close" is unquantified
and confounds quantity, joint generation, and layout realism. The
abstract reports no baselines, no definitions or denominators for the
rates, no held-out-character results, and no confidence intervals;
lines cluster within 200 writers, so the toy standard error on 64.3%
is ~3.39 points, not ~0.76.
