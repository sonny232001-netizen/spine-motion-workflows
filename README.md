# Spine Motion Workflows

**Bốn skill cho Claude Code và Codex, từ PSD, rig, keyframe đến After Effects, tối ưu ảnh và bàn giao Spine.**

[Hướng dẫn tiếng Việt](#cài-đặt) · [English guide](docs/english.md) · [Quy trình thực hành](docs/workflows.md) · [Bài tập Graph](examples/graph.html)

Bộ này dành cho animator muốn agent hiểu ý đồ diễn, giữ Graph dễ sửa và kiểm chứng bản xuất bằng dữ liệu. Các ví dụ dùng tình huống và dữ liệu tự tạo. Bạn có thể chạy thử ngay cả khi chưa cài Spine hay After Effects.

| Skill | Công việc | Đầu ra cần kiểm tra |
| --- | --- | --- |
| [spine-motion](skills/spine-motion/SKILL.md) | Diễn nhân vật, nhịp, follow through, locomotion, chuyển pose, diễn bảng | Playback, Graph, Dopesheet |
| [spine-rig](skills/spine-rig/SKILL.md) | Tổ chức PSD, xương, skin, mesh, trim, padding | Pose gốc, đường bao, UV, biến dạng |
| [ae-spine-fx](skills/ae-spine-fx/SKILL.md) | Mực, ánh sáng, chất lỏng sệt, CC Smear, trail, FBF | Alpha, điểm ghép, nhịp và registration |
| [spine-delivery](skills/spine-delivery/SKILL.md) | Đo độ phân giải, đóng gói, cắt theo mask, review | Ảnh tham chiếu, ZIP, so sánh render |

## Cài đặt

Cần Python 3.10 trở lên. Mở terminal ở thư mục repo. Thay đường dẫn trong ví dụ bằng thư mục dự án có sẵn. Dòng đầu chỉ liệt kê vị trí sẽ cài.

```sh
python install.py --project "../MyGame" --dry-run
python install.py --project "../MyGame"
```

Dùng thêm `--agent codex` hoặc `--agent claude` để cài riêng. Mặc định lệnh sao chép bốn thư mục skill vào cả `.agents/skills/` và `.claude/skills/` của dự án. Nếu có skill cùng tên, lệnh dừng trước khi ghi. Khi cập nhật, kiểm tra bản đang có rồi thử bản mới trong một thư mục sạch. Có thể chép tay từng thư mục trong `skills/` vào vị trí tương ứng.

Mở phiên làm việc mới ở dự án đích. Trong Codex gọi `$spine-motion`. Trong Claude Code gọi `/spine-motion`. Cấu trúc theo [Codex Skills](https://developers.openai.com/codex/skills/) và [Claude Code Skills](https://code.claude.com/docs/en/skills). Hướng dẫn kỹ thuật dùng tiếng Anh. Agent có thể nhận brief và trình bày kết quả bằng tiếng Việt.

## Thử ngay

Mở [graph.html](examples/graph.html) bằng trình duyệt trên máy sau khi tải repo. Chuyển giữa ba cách diễn, kéo thanh frame và quan sát Y, nhịp và vị trí trên quỹ đạo.

```sh
python skills/spine-motion/scripts/review_keys.py examples/flight.json --fps 30
python skills/spine-delivery/scripts/texture_plan.py examples/coverage.json
python -m unittest discover -s tests -v
```

Ví dụ thứ nhất có hai đoạn đi lên. Trong `one_beat_candidate`, B chỉ xác định vị trí tại F06. Trong `two_pushes`, B đánh dấu lần lấy lực thứ hai. Công cụ hỏi lại ý đồ khi gặp cả hai. Bạn có thể kiểm tra X đổi chiều trong `shared_turn` và Y giữ độ cao trong `level_flight`. Bộ dữ liệu này chỉ có xương để phân tích, không chứa hình nhân vật.

## Năm nguyên tắc keyframe

1. **Key theo nhịp.** Cùng một nhịp thì dùng handle để chỉnh quãng đường và tốc độ. Có hai nhịp rõ thì giữ key phân cách dù cùng chiều.
2. **Translate mặc định đi chung.** Chỉ bật Separate khi quỹ đạo phức tạp cần điều khiển hai trục độc lập.
3. **Mềm ở đỉnh và đáy.** Bắt đầu bằng tangent ngang. Chỉ bẻ gắt khi cần lực va chạm.
4. **Follow through theo từng phần.** Cân độ trễ, biên độ và độ cong theo trọng lượng và độ cứng.
5. **Đúng động tác và dễ sửa.** Xem Playback, Graph, Dopesheet cùng nhau. Mỗi key cần có nhiệm vụ.

## Brief mẫu

> $spine-motion Phân tích động tác bay lên, lướt ngang rồi vút lên. Đề xuất key cần giữ và mô tả Graph từng trục. Đợi duyệt trước khi sửa.

> /ae-spine-fx Làm mật đặc chảy ở chóp và mép dưới bảng. Giữ chữ đứng vững. Giọt rơi lệch pha, không để lộ đường ghép. Bàn giao bản AE chỉnh được và chuỗi PNG.

> $spine-delivery Tối ưu ảnh theo khung 1080p. Đo trên tất cả skin và nhịp phóng lớn, chừa đủ nét cho chữ. Xuất ZIP chỉ gồm Spine và images. Cho biết thay đổi và phần chưa kiểm tra.

## Phạm vi

Các script Python chỉ dùng thư viện chuẩn. Bộ kiểm tra JSON và quy trình native nhắm vào Spine 4.2. Những công việc cần mở, nhập, render hoặc điều khiển ứng dụng vẫn cần phần mềm tương ứng và quyền truy cập trên máy. File JSX chỉ đọc thông tin comp. Bộ công cụ không kèm plugin, runtime, khóa đăng nhập hay tài sản sản xuất.

Xem [quy trình](docs/workflows.md) để biết khi nào chạy từng công cụ, giới hạn của kiểm tra và cách bàn giao. Có sẵn [phiếu duyệt animation](docs/review-template.md) và [bài kiểm tra cho agent](docs/evaluation.md).
