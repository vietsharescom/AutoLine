Đánh giá phản biện kế hoạch Leak Guard (biến luật thành code từ chối chạy)Kế hoạch này đúng hướng và khá chín: chuyển từ “DECIDED” sang “ENFORCED” bằng code cứng (ném lỗi, không cảnh báo rồi chạy tiếp) là cách duy nhất có hiệu lực thực sự. Việc gom 16 mục thành 7 bộ chặn + một cửa preflight + canary bắt buộc đỏ là thiết kế tốt.Tuy nhiên, với khối lượng rủi ro lớn và nguồn lực có hạn, kế hoạch hiện tại vẫn hơi rộng và có vài điểm dễ trở thành gánh nặng hoặc tạo cảm giác an toàn giả. Dưới đây là phản biện thẳng theo mức độ quan trọng.1. Điểm mạnh (giữ nguyên)
Một cửa kiểm + không có cờ bỏ qua (§3.1, §3.9): Đây là quyết định đúng nhất. Có --skip-guard là tự hủy.
Canary bắt buộc đỏ (T1–T15): Thiết kế test rất tốt. Đặc biệt T14 (wiring) và T15 (INCONCLUSIVE = dừng) là then chốt.
Tái sử dụng cơ chế LVL thay vì viết lại: đúng nguyên tắc.
Chặn theo video, không theo ảnh (LG-2): đúng với bản chất dữ liệu.
Staged rollout A→B→C→D: hợp lý, tránh “có hàm mà không ai gọi”.
2. Phản biện chính – những chỗ cần điều chỉnhA. Phạm vi vẫn hơi lớn cho một FID

16 mục → 7 bộ là đã gom tốt, nhưng vẫn nhiều. Một số mục có ROI thấp hơn hoặc phụ thuộc dữ liệu chưa sẵn.Khuyến nghị ưu tiên theo rủi ro thực × độ dễ enforce:
























Ưu tiênBộ chặnLý doP0 (làm trước, blocking)LG-2 (sổ video gold) + LG-3 (cổng dữ liệu) + LG-5 (sổ đọc gold)Rò trực tiếp vào train/gold, dễ kiểm bằng metadata, hậu quả cực lớnP1LG-1 (đầu vào sạch) + LG-4 (chọn + so)R16/R17 và R26 là rủi ro thực thi cao, chi phí code vừa phảiP2LG-6 (anchor) + LG-7 (fit + gold trắng)Quan trọng nhưng phụ thuộc nhiều hơn vào FID khác và dễ false positive→ Nên hoàn thành P0 + canary tương ứng trước, rồi mới mở rộng.B. LG-1 (opaque_image_id + bất biến prompt) – tốt nhưng dễ quá phức tạp

Ý tưởng mã mờ + bất biến prompt là đúng. Tuy nhiên:
Việc “mã hóa lại ảnh cùng định dạng” trước khi gửi API hơi nặng và dễ lỗi.
Quét regex đường dẫn trong prompt/log dễ bị bypass (path được encode, hoặc nằm trong base64).
Bất biến prompt rất mạnh về mặt lý thuyết, nhưng chi phí bảo trì cao khi class card / prompt template thay đổi.
Khuyến nghị thực dụng hơn:
Bắt buộc dùng opaque_image_id.
Cấm tuyệt đối đưa Path / string đường dẫn vào bất kỳ chỗ nào gần model (prompt, log, cache key).
Kiểm tra bằng canary mạnh (T1, T2, T4) là đủ trong giai đầu. Không cần perfect perceptual invariance ngay.
C. LG-6 (anchor) đang hơi tham vọng

Kiểm phash trong vùng crop + ngăn fold đang chấm là đúng hướng, nhưng:
phash trên vùng nhỏ dễ nhiễu.
Dòng dõi đầy đủ (source_group, transformation…) tốn công và dễ thiếu dữ liệu → dẫn đến INCONCLUSIVE thường xuyên.
Nên làm phiên bản mỏng trước: chỉ chặn anchor đến từ video gold + thiếu provenance. Phần phash và fold-level để giai sau (khi đã có EXP-012 và FID-007 ổn định).D. Rủi ro “có hàm mà không được gọi” vẫn là rủi ro lớn nhất

T14 (AST + guard_points.yaml) là cần thiết, nhưng AST check dễ gãy khi refactor.

Cần thêm cơ chế runtime: mọi điểm vào chính phải để lại dấu vết trong guard_report.json. Nếu một run không có report → coi như fail.E. Coi ni_09 + ni_14 như gold ngay

Đồng ý mạnh với đề xuất này. An toàn hơn là chờ FID-002. Chỉ cần quy trình rõ: khi FID-002 chốt khác đi thì cập nhật registry + re-run canary.F. Không có cờ bỏ qua

Đúng. Giữ vững.3. Đánh giá mức độ khả thi & rủi ro thực thi


































Khía cạnhĐánh giáGhi chúĐộ khó kỹ thuậtTrung bình–caoLG-1 và LG-6 là phần khó nhấtNguy cơ chặn nhầm (false positive)Trung bìnhCao nhất ở LG-1 (prompt) và LG-6 (phash)Nguy cơ tạo cảm giác an toàn giảCao“Qua bộ chặn” ≠ hết rò (R24, trí nhớ người, R28)Chi phí bảo trì lâu dàiTrung bình–caoMọi thay đổi prompt / anchor / data loader đều phải đụng guardGiá trị giảm rủi roCaoĐặc biệt LG-2, LG-3, LG-5, LG-44. Khuyến nghị điều chỉnh cụ thể
Thu hẹp đợt A
Chỉ làm chắc: leak_guard.py + LG-2 + LG-3 + LG-5 + toàn bộ canary tương ứng + T14/T15.
LG-1 làm phiên bản tối giản (opaque id + cấm path).
LG-6 và LG-7 để đợt sau.
Thêm yêu cầu SRS-CS-011
Đồng ý. Cần có dòng SRS để việc này không bị xem là “nice-to-have”.
Runtime evidence mạnh hơn wiring test
Mọi run thành công phải để lại guard_report.json với status: PASS và input_manifest_sha256. Thiếu report = fail.
Ghi rõ limitation
Trong mọi guard_report và RPT-007 phải có câu:“Leak Guard chỉ enforce các luật đã code. Không cover R24 (pretrain), R28 (meta-overfitting qua nhiều thí nghiệm), và rò từ trí nhớ con người.”
Thứ tự
Làm đợt A ngay sau khi duyệt là đúng. Không chờ EXP-012.
5. Kết luậnKế hoạch đủ tốt để triển khai, nhưng cần cắt scope đợt đầu nếu không muốn bị kéo dài và tạo ra nhiều điểm false positive.Ưu tiên tuyệt đối:
Chặn được video gold lọt vào train / pseudo-label / checkpoint (LG-2)
Chặn được nhãn v1.5 và dữ liệu bẩn (LG-3)
Ghi nhận + giới hạn số lần đọc gold (LG-5)
Có canary đỏ thật + wiring test
Những thứ còn lại (prompt hoàn hảo, phash anchor, fit scope tinh vi) nên làm mỏng trước, hoàn thiện sau.Nếu chỉ làm được một phần bằng code, thì phần đáng làm nhất chính là LG-2 + LG-3 + LG-5. Đó là những chỗ rò có hậu quả lớn nhất và enforce được chắc chắn nhất.