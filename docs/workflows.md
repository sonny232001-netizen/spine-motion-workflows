# Workflow cho một job animation

## 1. Tiếp nhận

Ghi nhận tên file đang mở, bản lưu, phiên bản phần mềm, skeleton, skin, danh sách clip, fps, tỷ lệ và vùng hiển thị. Đối chiếu tên trên cửa sổ với đường dẫn. Nếu có thay đổi chưa lưu, nêu rõ bản đang dùng. Khi brief chỉ yêu cầu nhận xét, dừng ở phân tích. Khi được giao sửa, làm trên bản mới và giữ nguồn.

Lập bảng ngắn gồm phần giữ nguyên, phần sẽ đổi, điểm cần kiểm chứng. Khi client sửa một chi tiết, kiểm tra lại các ràng buộc cũ vẫn còn hiệu lực. Nếu cần ý kiến, đưa ra lựa chọn làm thay đổi kết quả cùng một ví dụ cụ thể.

## 2. PSD → rig → diễn

1. Dùng [spine-rig](../skills/spine-rig/SKILL.md) rà layer, tag và path xuất. Chốt ảnh composite trước khi chia. Thử một pose khó, kiểm tra khe ở khớp và vùng bị che.
2. Chốt pose setup, quy tắc đặt pivot, xương điều khiển và slot dùng chung. Giữ một bản trước anim nếu cần bàn giao lại rig.
3. Dùng [spine-motion](../skills/spine-motion/SKILL.md) vẽ đường hành động và mốc nhịp. Với đồ thị trạng thái, ghi rõ mỗi cạnh cần chuyển và chân đang trụ. Với bộ bảng nhiều cấp, duyệt một bản mẫu rồi tăng cấp bằng hành động, chiều sâu và độ trễ.
4. Khi dọn key, xuất JSON và kiểm tra từng xương có vấn đề. Chạy từ repo.

```sh
python skills/spine-motion/scripts/review_keys.py rig.json --fps 30 --clip idle --bone chest --limit 20
```

Mỗi dòng là một bộ ba cần xét theo ý đồ. Script chỉ nhìn giá trị key tĩnh. Nó không phát hiện đầy đủ overshoot giữa các key, trọng lực, IK, constraint, world transform hay ý đồ đạo diễn. Không tự xóa danh sách đó.

## 3. AE → Spine

Dùng [ae-spine-fx](../skills/ae-spine-fx/SKILL.md) chọn vật liệu và bám landmark. Thử trên nền thật, xem alpha riêng, thử đúng blend mode, đặt điểm nhập và điểm rút sâu vào vùng che. Chạy qua cả entry, hai vòng idle và exit. Kiểm tra chỗ nối ở tốc độ thật và từng frame. Với hiệu ứng viền, xem cả lúc lớp gameplay đã phủ giữa màn hình.

## 4. Giảm dung lượng

Chốt kích thước hiển thị trước. Dùng runtime tương ứng để đo hình chiếu khi pose vận động và khi zoom. Gom theo texture và toàn bộ nguồn dùng chung. Tạo dữ liệu theo [coverage.json](../examples/coverage.json). Công cụ này cần số đo đầu vào.

```sh
python skills/spine-delivery/scripts/texture_plan.py examples/coverage.json --margin 1.3
```

Dùng số đo làm mức thử. Nhân lại scale của region theo từng chiều sau khi làm tròn. Giữ UV chuẩn hóa của mesh nếu chỉ resample. Xem lại chữ, da, iris, alpha mỏng, banding, viền rung và chuỗi mật. Đối chiếu mesh sau khi mở lại. Ghi riêng byte trên đĩa và ước tính bộ nhớ giải nén.

## 5. Kiểm tra và bàn giao

Xuất lại JSON 4.2 với nonessential data từ chính bản native sẽ giao. Root ảnh phải là `./images/` hoặc tương đương. Thử trong thư mục staging trước.

```sh
python skills/spine-delivery/scripts/audit.py rig.json images
python skills/spine-delivery/scripts/audit.py rig.json images --project Demo.spine --zip Demo.zip
```

Script không chỉnh source. ZIP mới chỉ chứa binary đã chọn và các PNG được JSON tham chiếu. Các ảnh tải động, âm thanh, atlas, PSD, file AE và video phải được xử lý riêng khi brief yêu cầu. Mở bản giải nén ở đường dẫn khác. Xem video sau encode. Ghi nhận clip, skin, số frame, fps, vùng cắt, kích thước và sai khác tại điểm nhấn.

## 6. Tổng kết sau mỗi lần sửa

Ghi lại tình huống cụ thể, lỗi nhìn thấy, nguyên nhân đã xác minh, cách giải quyết, bước kiểm lại và giới hạn còn lại. Rà xem đã có bài tương tự trong đúng skill chưa. Giữ ví dụ tổng quát và tách mẹo dùng khi preview khỏi bản giao thật.
