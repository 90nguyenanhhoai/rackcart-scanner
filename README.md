# ラックカート スキャナー（iPhone版）

Trang web chạy 100% trên Safari của iPhone — dùng camera của chính iPhone để tìm ラックカート theo 製造番号. Không cần camera TP-Link, không cần PC ở kho, không cần mạng sau lần tải đầu (PWA offline).

## Cách dùng tại kho

1. Mở trang web trên Safari (lần đầu cần internet; các lần sau hoạt động offline).
2. Nhập 製造番号 cần tìm (một phần cũng được) → nhấn 開始 → cho phép dùng camera.
3. Giơ iPhone quét quanh kho. Marker cần tìm → khung đỏ + banner 発見 + tiếng bíp. Các marker khác hiện khung xanh mờ kèm tên.
4. Thanh dưới cùng luôn hiện danh sách marker đang thấy trong khung hình.

Dùng chung nhãn A4 với hệ thống camera trần (in từ `ラックカートGPS/ラベル作成.bat`). Nếu tìm bằng tay cầm iPhone là chính, nên dán thêm 1 tờ ở mặt bên cart để nhìn ngang thấy được.

## Cập nhật danh sách cart

Danh sách nằm chung trong `ラックカートGPS/master.xlsx`. Sau khi sửa Excel:

```
マスタ更新.bat
```

→ sinh lại `master.js` cho trang web (rồi đưa lên hosting lại nếu đã deploy).

## Yêu cầu hosting: HTTPS

iPhone chỉ cho trang web dùng camera khi truy cập qua **HTTPS** (bảo mật). Vì vậy cần đưa thư mục này lên một hosting HTTPS — khuyên dùng GitHub Pages (miễn phí):
repo mới → upload toàn bộ thư mục này → Settings → Pages → deploy → nhận URL `https://<user>.github.io/...`. Mở URL đó trên iPhone 1 lần, thêm vào màn hình chính (ホーム画面に追加) là dùng như app, offline được.

## Test trên PC (không cần iPhone)

```
python -m http.server 7794
```

→ mở `http://localhost:7794` bằng Chrome/Edge (localhost được phép dùng webcam).
Test bộ nhận diện không cần camera: mở DevTools console, chạy `__testDetect('test_room.png')` → phải trả về `[1, 2, 3]`.

## Cấu trúc

| File | Vai trò |
|---|---|
| `index.html` | Toàn bộ ứng dụng (UI + camera + nhận diện) |
| `lib/` | Thư viện js-aruco2 (nhận diện ArUco DICT_4X4_1000, tương thích nhãn DICT_4X4_100) |
| `master.js` | Bảng ArUcoID ↔ 製造番号 (sinh tự động, đừng sửa tay) |
| `export_master.py` / `マスタ更新.bat` | Sinh `master.js` từ `../ラックカートGPS/master.xlsx` |
| `sw.js` + `manifest.json` | Chạy offline + thêm vào màn hình chính iPhone |
