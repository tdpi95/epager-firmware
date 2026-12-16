# ePager

[English](README.md) · **Tiếng Việt**

**Hiện thông báo điện thoại trên màn hình ESP32**

[![CI](https://github.com/tdpi95/epager-firmware/actions/workflows/ci.yml/badge.svg)](https://github.com/tdpi95/epager-firmware/actions/workflows/ci.yml) [![Release](https://img.shields.io/github/v/release/tdpi95/epager-firmware)](https://github.com/tdpi95/epager-firmware/releases/latest) [![Contract](https://img.shields.io/badge/contract-0.18.0-blue)](contracts/protocol.md) [![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

ePager là firmware mã nguồn mở cho các màn hình để bàn nhỏ dùng ESP32-S3. Thiết bị nhận thông báo từ điện thoại qua Bluetooth LE, hiện đồng hồ cùng thời tiết, nhiệt độ và độ ẩm trong phòng.

<p align="center">
  <img src="docs/images/paper-1.jpg" alt="ePager trên bo e-paper Waveshare: đồng hồ, thời tiết và khí hậu trong phòng" width="32%">
  <img src="docs/images/paper-2.jpg" alt="Paper: mặt đồng hồ Digital" width="32%">
  <img src="docs/images/paper-3.jpg" alt="Paper: một thẻ thông báo" width="32%">
</p>

<p align="center">
  <img src="docs/images/lcd-1.jpg" alt="ePager trên bo LCD ostb-xiaozhi-3st: đồng hồ và thời tiết" width="32%">
  <img src="docs/images/lcd-2.jpg" alt="LCD: mặt đồng hồ Big" width="32%">
  <img src="docs/images/lcd-3.jpg" alt="LCD: một thẻ thông báo" width="32%">
</p>

<p align="center"><sub>Trên: Waveshare ESP32-S3-ePaper-1.54 V2. Dưới: màn hình LCD màu ostb-xiaozhi-3st.</sub></p>

<details>
<summary>Thêm màn hình do tool mô phỏng vẽ</summary>
<br>

<table>
  <tr>
    <th>E-paper, 200 × 200</th>
    <th>LCD màu, 296 × 240</th>
  </tr>
  <tr>
    <td align="center">
      <img src="docs/images/screens/vi/paper-clock.png" alt="Paper: đồng hồ, thời tiết và khí hậu trong phòng" width="200">
      <img src="docs/images/screens/vi/paper-card.png" alt="Paper: một thẻ thông báo" width="200">
    </td>
    <td align="center">
      <img src="docs/images/screens/vi/lcd-clock.png" alt="LCD: đồng hồ và thời tiết" width="296">
      <img src="docs/images/screens/vi/lcd-card.png" alt="LCD: thẻ thông báo kèm biểu tượng ứng dụng" width="296">
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="docs/images/screens/vi/paper-face-digital.png" alt="Paper: mặt đồng hồ Digital" width="200">
      <img src="docs/images/screens/vi/paper-face-big.png" alt="Paper: mặt đồng hồ Big" width="200">
    </td>
    <td align="center">
      <img src="docs/images/screens/vi/lcd-face-digital.png" alt="LCD: mặt đồng hồ Digital" width="296">
      <img src="docs/images/screens/vi/lcd-face-big.png" alt="LCD: mặt đồng hồ Big" width="296">
    </td>
  </tr>
</table>

<sub>Do tool mô phỏng vẽ ra từ chính code giao diện chạy trên bo mạch; tạo lại bằng <code>tools/.venv/bin/python tools/readme_screens.py</code>.</sub>

</details>

## Tính năng

- **iPhone không cần cài ứng dụng.** Thiết bị đọc thông báo qua Apple Notification Center Service (ANCS): chỉ cần ghép đôi trong phần cài đặt Bluetooth.
- **Android** qua [ứng dụng ePager](https://github.com/tdpi95/epager-app).
- **Thẻ thông báo** có biểu tượng ứng dụng, emoji và tiếng Việt; có tuỳ chọn ẩn nội dung tin nhắn hoặc che các con số.
- **Mặt đồng hồ:** Classic cùng các mặt có sẵn Big và Digital (Minimal trên Paper, Night trên LCD), mỗi mặt có tuỳ chọn riêng; mặt mới được cài qua Bluetooth.
- **Tự động cập nhật thời tiết và thời gian qua wi-fi** (Open-Meteo, định vị theo địa chỉ IP hoặc theo thành phố bạn chọn).
- **Cập nhật qua Wi-Fi.** Mỗi ngày thiết bị kiểm tra [GitHub Releases](https://github.com/tdpi95/epager-firmware/releases) và hỏi trước khi cài; bản cập nhật được ký số, và bản lỗi sẽ tự quay về bản cũ.
- **Giờ yên lặng:** không hiện thông báo mới trong khung giờ đó và tắt Bluetooth để tiết kiệm pin.
- **Tiết kiệm pin:** light sleep, giảm tần suất kết nối BLE, chỉ bật Wi-Fi trong vài phút khi cần thiết.
- Giao diện **tiếng Anh và tiếng Việt**, đồng hồ 12/24 giờ, °C/°F.

> [!NOTE]
> **Đang phát triển.** Cả hai bo mạch chạy bản firmware phát hành hằng ngày. Ứng dụng Android đang trong giai đoạn [thử nghiệm kín](#thử-nghiệm-kín-trên-android). Thư viện mặt đồng hồ sẽ có sau. Xem [các mốc phát triển](docs/MILESTONES.md) để biết kế hoạch.

## Bo mạch được hỗ trợ

| Biến thể | Bo mạch                               | Màn hình                                                                           | Bộ nhớ                  |
| -------- | ------------------------------------- | ---------------------------------------------------------------------------------- | ----------------------- |
| `paper`  | Waveshare ESP32-S3-ePaper-1.54 **V2** | E-paper đen trắng 200 × 200, đồng hồ thời gian thực (RTC), cảm biến nhiệt độ/độ ẩm | 8 MB flash, 8 MB PSRAM  |
| `lcd`    | ostb-xiaozhi-3st                      | LCD màu 296 × 240 (nằm ngang), cảm ứng CST816S                                     | 16 MB flash, 8 MB PSRAM |

**Biến thể** (variant) là sản phẩm (giao diện và tính năng); **bo mạch** (board) cung cấp chân, driver và cấu hình phần cứng. Các bo ESP32-S3 khác có thể dùng chung code qua `board_api`: xem [Thêm bo mạch mới](docs/adding-a-board.md), và [ghi chú bo LCD](docs/ostb-xiaozhi-3st.md) làm ví dụ về việc port sang một bo không có sơ đồ mạch.

## Cài đặt

### Từ trình duyệt

Mở [trang nạp firmware](https://tdpi95.github.io/epager-firmware/) bằng Chrome hoặc Edge trên máy tính, chọn bo mạch và bấm **Install**. Trang sẽ nạp bản phát hành hiện tại qua USB bằng Web Serial; không cần cài gì lên máy.

### Từ bản phát hành

Mỗi [bản phát hành](https://github.com/tdpi95/epager-firmware/releases) có một file ứng dụng đã ký cho từng bo (`epager-<board_id>-<version>.bin`), một `manifest.json` và `SHA256SUMS`. Thiết bị đang chạy ePager sẽ tự cập nhật qua Wi-Fi.

> [!IMPORTANT]
> Sao lưu firmware gốc trước lần nạp đầu tiên: xem [hướng dẫn khôi phục](docs/recovery.md). **Bo ostb-xiaozhi-3st không có phím BOOT**; USB gốc của chip là đường duy nhất để nạp lại, nên hãy đọc [nạp và khôi phục bo LCD](docs/recovery.md#7-lcd-ostb-xiaozhi-3st) trước.

## Bắt đầu sử dụng

### Thử nghiệm kín trên Android

Dùng cùng một tài khoản Google cho cả ba bước.

1. Tham gia [nhóm ePager Testers trên Google Groups](https://groups.google.com/g/epager-testers).
2. [Đăng ký thử nghiệm kín trên web](https://play.google.com/apps/testing/one.tdpi.epager).
3. [Cài ePager từ Google Play](https://play.google.com/store/apps/details?id=one.tdpi.epager) trên điện thoại Android.

### Ghép đôi điện thoại

Khi chưa ghép đôi với điện thoại nào, thiết bị tự mở chế độ ghép đôi. Để mở lại:

| Bo mạch | Chế độ ghép đôi                                                                     |
| ------- | ----------------------------------------------------------------------------------- |
| Paper   | Giữ **BOOT + PWR** 1,5 giây.                                                        |
| LCD     | Đánh thức màn hình bằng một phím âm lượng, rồi giữ **cả hai phím âm lượng** 3 giây. |

Trên iPhone, mở **Cài đặt → Bluetooth**, chọn `ePager-XXXX`, nhập mã sáu số hiện trên thiết bị và cho phép **Chia sẻ thông báo hệ thống** (Share System Notifications). Chế độ ghép đôi tự đóng sau ba phút không thao tác.

### Kết nối Wi-Fi

Từ màn hình ghép đôi, bấm nhanh **BOOT** (Paper) hoặc chạm **Wi-Fi setup** (LCD). Kết nối vào điểm phát Wi-Fi mà thiết bị hiện ra (quét mã QR) rồi chọn mạng của bạn. Thiết bị nhớ tối đa ba mạng.

### Điều khiển

|             | Paper                                                                                     | LCD                                                   |
| ----------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Thông báo   | **BOOT** khi đang ở đồng hồ; sau đó BOOT / PWR = cũ hơn / mới hơn                         | Vuốt xuống ở đồng hồ; phím âm lượng = trước / sau     |
| Cài đặt     | **PWR** khi đang ở đồng hồ; BOOT / PWR = lên / xuống, giữ BOOT = chọn, giữ PWR = quay lại | Vuốt lên; chạm một dòng để chọn, vuốt phải = quay lại |
| Bỏ một thẻ  | —                                                                                         | Vuốt xuống trên thẻ                                   |
| Ngủ / nguồn | Giữ PWR 5 giây = tắt máy                                                                  | Bấm cả hai phím âm lượng = tắt màn hình ngay          |

## Tự build từ mã nguồn

Cần **ESP-IDF 5.5.5**. Với ESP-IDF ở `~/esp/esp-idf`:

```bash
. ~/esp/esp-idf/export.sh
idf.py -C variants/paper -B build/paper build
idf.py -C variants/lcd -B build/lcd build
```

Nạp và xem log (thay cổng bằng cổng của bạn):

```bash
idf.py -C variants/paper -B build/paper -p /dev/ttyACM0 flash monitor
```

Lần build đầu sẽ tải LVGL và LittleFS từ ESP component registry. Dùng `-DEPAGER_BOARD=<thư mục trong boards/>` với một thư mục build mới để build cho bo khác, và `-DEPAGER_SIGN=ON` để có bản đã ký ([ký số](docs/recovery.md#4-signed-images-plan-d12-option-a)).

## Chạy thử không cần phần cứng

Phần lõi và giao diện cũng build được cho máy tính, kèm trình mô phỏng hiện màn hình trong một cửa sổ. Cần **Python 3.12**, trình biên dịch C, **CMake**, **Ninja** và **Tk** (`export.sh` của ESP-IDF có sẵn CMake và Ninja).

```bash
python3 -m venv tools/.venv
tools/.venv/bin/pip install -r tools/requirements.txt

tools/.venv/bin/python tools/fake_board --view               # Paper
tools/.venv/bin/python tools/fake_board --view --board lcd   # LCD
```

Gõ `help` trong console của trình mô phỏng, hoặc `post vi` để hiện một thông báo mẫu; cửa sổ cũng có form để gửi thông báo của bạn. Trình mô phỏng có thể đóng vai một thiết bị BLE thật (`--ble`) để thử ứng dụng điện thoại. Chi tiết trong [hướng dẫn công cụ](tools/README.md).

## Phát triển

Kiểm thử trên máy dùng Unity cùng AddressSanitizer và UndefinedBehaviorSanitizer:

```bash
cmake -S tests/host -B build/host -G Ninja
cmake --build build/host
ctest --test-dir build/host --output-on-failure

tools/.venv/bin/pytest -q tools                   # luồng đầu-cuối và ảnh mẫu
tools/.venv/bin/python tools/contract_check.py    # kiểm tra contract và file sinh tự động
```

Đọc [AGENTS.md](AGENTS.md) trước khi đóng góp, dù tự viết hay dùng coding agent: file này có quy ước viết code, các lệnh đã kiểm chứng và quy tắc về phần cứng.

### Contract giữa ứng dụng và firmware

Repo này là nguồn của [giao thức Bluetooth](contracts/protocol.md) dùng chung với ứng dụng điện thoại. [`contracts/registry.json`](contracts/registry.json) chứa mọi thông số của giao thức; code, schema và bộ test vector đều được sinh ra từ đó, và cả firmware lẫn ứng dụng đều phải vượt qua [bộ vector chung](contracts/test-vectors/). Đặc tả thay đổi trước, code sau; mỗi thay đổi đều tăng [`CONTRACT_VERSION`](contracts/CONTRACT_VERSION) và cập nhật [changelog](contracts/CHANGELOG.md).

### Port bo mạch mới với AI agent

Một coding agent có quyền truy cập repo này và terminal của bạn có thể nhận diện bo mạch, sao lưu firmware gốc và soạn bản port. Hãy cho agent biết chính xác model và phiên bản, cổng USB, đường dẫn sản phẩm hoặc sơ đồ mạch nếu có, và các giới hạn như vỏ máy không được mở. Bắt đầu từ [quy trình khám phá có AI hỗ trợ](docs/adding-a-board.md#ai-assisted-discovery): dò chỉ-đọc trước, lập kế hoạch bring-up có nguồn dẫn, và không nạp gì khi chưa có sự đồng ý của bạn.

## Quyền riêng tư và bảo mật

- Thông báo chỉ nằm trong RAM, không bao giờ ghi vào flash, và nội dung không xuất hiện trong log.
- Ghép đôi dùng LE Secure Connections với mã passkey; mọi thao tác ghi đều cần kết nối đã mã hoá và đã ghép đôi.
- Lần kiểm tra cập nhật hằng ngày gửi cho GitHub địa chỉ IP công khai của thiết bị và một user agent gồm phiên bản firmware và mã bo mạch, không gì khác. Tắt bằng cài đặt `update.auto_check`. Không có gì được cài nếu bạn chưa bấm đồng ý trên thiết bị.
- Tra cứu thời tiết gửi tới Open-Meteo và ipinfo.io.

## Cấu trúc repo

```text
contracts/    Đặc tả giao thức, registry, schema và bộ test vector chung
components/   Lõi C portable, giao diện LVGL dùng chung và phần kết nối ESP-IDF
boards/       Driver bo mạch, sơ đồ chân và bo mô phỏng chạy trên máy tính
variants/     Hai project ESP-IDF paper và lcd
tests/        Kiểm thử đơn vị trên máy và ảnh mẫu màn hình
tools/        Trình mô phỏng, test client, codec tham chiếu, bộ sinh mã, trình biên dịch mặt đồng hồ, công cụ phát hành
web/          Trang nạp firmware trên trình duyệt
docs/         Kiến trúc, các mốc, ghi chú bo mạch, danh sách kiểm tra phần cứng
```

## Tài liệu

Tài liệu chi tiết hiện chỉ có bằng tiếng Anh.

- [Kiến trúc và quyết định](docs/PLAN.md) · [Các mốc](docs/MILESTONES.md) · [Danh sách kiểm tra phần cứng](docs/hw-checklist.md)
- [Thêm bo mạch mới](docs/adding-a-board.md) · [Nạp và khôi phục](docs/recovery.md) · [Trang nạp firmware](docs/flashing-page.md)
- [Định dạng mặt đồng hồ](contracts/asset-formats.md) · [Định dạng bản phát hành](contracts/releases.md)
- [Công cụ Python và trình mô phỏng](tools/README.md)

## Giấy phép

[MIT](LICENSE). Các font và thư viện kiểm thử đi kèm giữ giấy phép riêng: xem `components/ui_common/fonts/LICENSE-*` và `tests/host/third_party/`.
