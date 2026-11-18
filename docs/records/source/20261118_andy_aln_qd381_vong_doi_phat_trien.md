# QĐ 381 — Vòng đời phát triển AutoLine: PILOT → BUILD → OPERATE → IMPROVE → RELEASE (Andy Tin #2388, 2026-11-18, phiên 62)

Bối cảnh: phiên 62 — sau EXP-141 (pilot Stage 0, ALN-RPT-054) Claude đề xuất thêm thử nghiệm kiểm chứng 4 lần dù Andy bảo đi tiếp (CA-056: thiên về kiểm chứng). Andy Tin #2386 "tại sao cứ test hoài mà không đi tiếp" · #2387 "kiểm tra lại có bị bias … validation-first".

Nguyên văn Andy (Tin #2388):
> *"Hãy triển khai DEVELOPMENT LIFECYCLE cho AutoLine theo mô hình: PILOT → BUILD → OPERATE → IMPROVE → RELEASE.*
> *Yêu cầu: Kiểm tra repository và các tài liệu quản trị hiện tại. Không tạo tài liệu trùng lặp. Tạo hoặc cập nhật 5 tài liệu quản trị nêu trên. Xác định trạng thái thực tế của AutoLine. Đưa Stage 1 vào OPERATE. Chuyển các hoạt động đo lường cần thiết vào quy trình vận hành. Thiết lập điều kiện chuyển giai đoạn và quyền quyết định. Không thay đổi thuật toán, dữ liệu hoặc pipeline trong nhiệm vụ thiết lập quản trị này. Chạy kiểm tra tính nhất quán của tài liệu. Báo cáo các tệp đã thay đổi và đề xuất commit. Không tự commit nếu chưa được cho phép.*
> *Mục tiêu là biến quy trình này thành quy tắc hoạt động lâu dài, không phải một lời nhắc chỉ có hiệu lực trong phiên hiện tại."*

## Quyết định
1. AutoLine quản lý mỗi **thành phần** theo vòng đời **PILOT → BUILD → OPERATE → IMPROVE → RELEASE**; định nghĩa, điều kiện chuyển và quyền quyết định = **AIMS_MANUAL §15**; trạng thái máy đọc = **`configs/lifecycle.yaml`** (một nguồn; máy kiểm `tests/test_lifecycle.py`).
2. "5 tài liệu quản trị" = bộ tài liệu nền AIMS §1: **SRS · SOFTWARE_ARCHITECTURE · AIMS_MANUAL · PROJECT_STATUS · CHANGELOG** — cập nhật, không tạo tài liệu quản trị mới.
3. **Stage 1 vào OPERATE** từ 2026-11-18 (lô 1 = Y143, `scripts/stage1_trang.py`): lô vận hành theo quy trình AIMS §15.4, **không cần README EXP** (QĐ 109 áp cho thử nghiệm ở PILOT); đo lường cần thiết chạy kèm mỗi lô (AIMS §15.4b).
4. Thay đổi trong OPERATE (ngưỡng YAML, luật lọc) đi qua **IMPROVE** (§15.5): đề xuất có số từ chỉ số vận hành → Andy "ok" → QĐ ngắn → bản YAML mới → lô kế. Không mở thử nghiệm riêng khi dữ liệu vận hành trả lời được (CA-056).
5. Phạm vi nhiệm vụ này: chỉ quản trị — không đổi thuật toán, dữ liệu, pipeline.
