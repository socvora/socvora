# Hướng dẫn tùy chỉnh GitHub Profile `SOCVORA`

Bộ profile này được thiết kế theo dạng **data-driven** — bạn chỉ cần sửa 1 file cấu hình duy nhất rồi chạy script để tự động tạo lại toàn bộ SVG sắc nét, chuẩn dark-mode cyber-ops.

## Cấu trúc thư mục

```text
socvora/
├── README.md                  # File hiển thị chính trên GitHub Profile
├── profile.config.json        # Nguồn dữ liệu trung tâm (mọi text, màu sắc, CVE, CTF, kỹ năng)
├── assets/
│   └── socvora-dossier.jpg    # Ảnh hồ sơ gốc (được nhúng vào Hero Banner)
├── svg/                       # Các SVG tự động sinh từ script (KHÔNG cần sửa tay)
│   ├── hero-banner.svg        # Banner chính có ảnh + KPI + hiệu ứng scan/cursor
│   ├── divider.svg            # Đường phân cách cyber
│   ├── terminal-whoami.svg    # Terminal dossier JSON
│   ├── cve-spotlight.svg      # Card CVE-2026-147144 nổi bật
│   ├── skills-matrix.svg      # Bảng 20 kỹ năng theo 4 nhóm
│   ├── ctf-scoreboard.svg     # Bảng thành tích 7 giải CTF
│   └── quote-footer.svg       # Banner trích dẫn cuối trang
├── scripts/
│   └── generate_assets.py     # Script Python tạo lại toàn bộ SVG
└── preview.html               # Trang xem trước nhanh trên trình duyệt
```

## Cách chỉnh sửa nội dung / màu sắc / kỹ năng

1. Mở [profile.config.json](profile.config.json) và sửa bất kỳ mục nào:
   - `identity`: tên, vai trò, tagline, trường học, team, trạng thái
   - `theme`: bảng màu (`accent_cyan`, `accent_red`, `accent_green`, ...)
   - `hero_kpis`: 4 chỉ số nổi bật ngay trong Hero Banner
   - `cve_spotlight`: cập nhật CVE mới hoặc thêm thông tin advisory
   - `skills_groups`: chỉnh % hoặc thêm/bớt kỹ năng
   - `ctf_records`: thêm giải CTF mới, điểm số, thứ hạng
   - `quote_footer`: đổi câu quote cuối trang
2. Nếu muốn thay **ảnh khác**, chỉ cần ghi đè file `assets/socvora-dossier.jpg` (hoặc đổi đường dẫn `dossier_image` trong `profile.config.json`).
3. Chạy lệnh tạo lại toàn bộ SVG:
   ```powershell
   python scripts/generate_assets.py
   ```
4. Mở `preview.html` bằng trình duyệt để kiểm tra lại giao diện trước khi push.
5. Nếu bạn muốn thêm bảng chứng chỉ mới hoặc dự án mới, chỉnh trực tiếp trong `README.md`.

## Lưu ý về quyền riêng tư

- Số điện thoại (`+84 898 903 038`) đã được **ẩn mặc định** khỏi README công khai để tránh lộ thông tin cá nhân / spam. Nếu bạn thực sự muốn hiển thị, có thể tự thêm vào mục `Connect & Channels` trong `README.md`.

## Cách đưa lên GitHub Profile (`github.com/socvora`)

1. Tạo một repository **Public** mới trên GitHub với tên **chính xác là `socvora`** (trùng với username của bạn: `socvora/socvora`).
2. Trong thư mục `d:\ME\Github\socvora`, chạy:
   ```powershell
   git init
   git add .
   git commit -m "feat: SOCVORA cybersecurity GitHub profile"
   git branch -M main
   git remote add origin https://github.com/socvora/socvora.git
   git push -u origin main
   ```
3. Mở `https://github.com/socvora` để xem profile mới của bạn!

> **Gợi ý:** Nhớ ghim (Pin) repository `mini-soc-platform` và `socvora` lên trang đầu profile GitHub để nhà tuyển dụng / đội CTF thấy ngay.
