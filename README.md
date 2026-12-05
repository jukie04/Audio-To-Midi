# Audio To Midi

![Python](https://img.shields.io/badge/Python-3.10%20--%203.12-3776AB?logo=python&logoColor=white)
![PySide6](https://img.shields.io/badge/UI-PySide6%20(Qt6)-41CD52?logo=qt&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-1E1E1E)
![License](https://img.shields.io/badge/License-MIT-F59E0B)

**Audio To Midi (SONIC//MIDI)** là ứng dụng Desktop chuyển đổi file âm thanh (`.wav`, `.mp3`, `.flac`, `.ogg`, `.m4a`, `.aiff`) sang file MIDI (`.mid`) với giao diện Dark Mode tối giản lấy cảm hứng từ các plugin âm thanh chuyên nghiệp, hỗ trợ **kéo thả trực tiếp vào DAW** như FL Studio, Ableton Live, Logic Pro và Reaper.

---

## Tính năng nổi bật

- **Giao diện Dark Studio tối giản:** Tông màu đen/xám đậm (`#121212` – `#1E1E1E`) kết hợp điểm nhấn cam/vàng (`#F59E0B`), hiển thị rõ trạng thái `NO AUDIO` → `ANALYZING...` → `MIDI READY`.
- **Kéo thả 2 chiều chuẩn DAW (Drag & Drop):**
  - **Kéo vào (Drag In):** Kéo trực tiếp file audio từ Windows Explorer, macOS Finder hoặc Browser của FL Studio thả vào cửa sổ ứng dụng.
  - **Kéo ra (Drag Out — `DRAG MIDI`):** Nhấn giữ nút `DRAG MIDI` và kéo thả trực tiếp file `.mid` vào Piano Roll của DAW mà không cần lưu trung gian.
- **2 Engine tách nốt linh hoạt:**
  - **Spotify Basic Pitch (AI):** Tự động kích hoạt nếu được cài đặt — nhận diện đa âm (polyphonic) độ chính xác cao kể cả với âm thanh phức tạp có reverb.
  - **Librosa DSP + PrettyMIDI (Tích hợp sẵn):** Chạy nhanh, hoạt động hoàn toàn offline trên mọi máy; hỗ trợ tách nguồn Harmonic/Percussive (`HPSS`), khử đuôi reverb (`decay gate`), lọc bồi âm giả (`harmonic ghost suppression`), chọn được cả **Polyphonic (hợp âm)** và **Monophonic (melody pYIN)**.
- **Mini Piano Roll trực quan:**
  - Dải phím piano dọc bên trái (tự highlight phím đang kêu theo playhead).
  - Lưới nhịp theo BPM ước lượng, thanh nốt hiển thị cường độ velocity, tooltip chi tiết khi rê chuột và bộ đếm tổng số nốt góc trên bên phải.
- **Nghe thử tức thì (`Play / Preview`):** Tích hợp sẵn bộ tổng hợp tiếng Piano stereo bằng NumPy thuần — nghe thử ngay mà không cần cài SoundFont rời.
- **Xử lý bất đồng bộ (`QThread`):** Tách nốt chạy trên luồng nền, giao diện luôn mượt mà và không bị đơ.

---

## Cài đặt & Chạy ứng dụng

### Yêu cầu hệ thống
- **Python 3.10 – 3.12** *(khuyên dùng Python 3.10 hoặc 3.11 nếu muốn cài thêm `basic-pitch`)*.
- Hệ điều hành: Windows 10/11, macOS 12+ hoặc Linux.

### 1. Clone dự án
```bash
git clone https://github.com/<your-username>/audio-to-midi.git
cd audio-to-midi
```

### 2. Tạo và kích hoạt môi trường ảo (`venv`)

**Windows (PowerShell / CMD):**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Cài đặt thư viện
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

> **Mẹo cài nhẹ hơn (~400 MB):** Nếu muốn tiết kiệm dung lượng ổ đĩa (bỏ qua `PySide6-WebEngine`), bạn có thể thay `PySide6>=6.6.0` trong `requirements.txt` bằng `PySide6-Essentials>=6.6.0` và `PySide6-Addons>=6.6.0`.

*(Tùy chọn — Cài thêm **Spotify Basic Pitch AI** để tăng độ chính xác cho âm thanh phức tạp/nhiều reverb):*
```bash
pip install "basic-pitch[onnx]"
```

> **Lưu ý về định dạng MP3 / M4A:** File `.wav`, `.flac`, `.ogg` hoạt động trực tiếp. Với `.mp3` hoặc `.m4a`, nên cài sẵn `ffmpeg` (`winget install Gyan.FFmpeg` trên Windows hoặc `brew install ffmpeg` trên macOS).

### 4. Khởi chạy
```bash
python main.py
```

Hoặc mở kèm sẵn một file audio từ dòng lệnh:
```bash
python main.py path/to/your_audio.wav
```

---

## Hướng dẫn tinh chỉnh Engine Settings

Nhấn vào biểu tượng **cờ lê** ở góc trên bên phải để mở cài đặt (bấm **`APPLY`** để tự động phân tích lại):

| Tùy chọn | Tác dụng |
| :--- | :--- |
| **Backend** | Chọn `Auto (Basic Pitch AI → Librosa DSP)`, `Basic Pitch AI`, hoặc `Librosa DSP` |
| **Polyphonic mode** | Bật cho Piano/Guitar/Hợp âm; tắt (Monophonic pYIN) cho Vocal/Bass/Lead đơn âm |
| **Reverb & drum suppression** | Khử đuôi vang reverb và tách trống/nhiễu gõ giúp nốt MIDI gọn sạch |
| **Note Onset / Sustain** | Giảm nếu bị thiếu nốt nhỏ; tăng nếu có nhiều nốt rác |
| **Min Note Length (ms)** | Bỏ qua các nốt ngắn hơn ngưỡng này (lọc tiếng click/nhiễu) |
| **Pitch Range (Hz)** | Giới hạn dải tần số nhận diện (ví dụ chỉ tách Bass hoặc chỉ tách Melody) |
| **MIDI Tempo (BPM)** | Để `Auto-detect` hoặc nhập chính xác BPM project DAW để khớp lưới nhịp |

---

## Phím tắt

| Phím tắt | Chức năng |
| :--- | :--- |
| `Space` | Phát / Dừng nghe thử Piano Preview |
| `Ctrl + O` (`Cmd + O`) | Chọn file audio (`BROWSE`) |
| `Ctrl + R` (`Cmd + R`) | Phân tích lại (`RE-ANALYZE`) |
| `Ctrl + S` (`Cmd + S`) | Lưu file `.mid` (`SAVE MIDI`) |

---

## Cấu trúc thư mục

```text
audio-to-midi/
├── main.py                      # Điểm khởi chạy ứng dụng
├── requirements.txt             # Danh sách thư viện Python
├── README.md                    # Tài liệu hướng dẫn
├── app/
│   ├── __init__.py
│   ├── models.py                # Data models (NoteEvent, AudioInfo, Settings, Result)
│   ├── audio_engine.py          # Engine Audio -> MIDI (Basic Pitch AI + Librosa DSP)
│   ├── synth_preview.py         # Bộ tổng hợp tiếng Piano nghe thử (NumPy -> WAV)
│   ├── worker.py                # QThread xử lý bất đồng bộ
│   ├── theme.py                 # Dark Mode QSS & Vector Icons
│   └── ui/
│       ├── main_window.py       # Cửa sổ chính (Header, Control Bar, Piano Roll, Footer)
│       ├── piano_roll.py        # Widget Piano Roll vẽ bằng QPainter
│       ├── drag_button.py       # Nút DRAG MIDI kéo thả trực tiếp vào DAW
│       └── settings_dialog.py   # Hộp thoại Engine Settings
└── tests/
    └── test_engine.py           # Kiểm thử tự động engine & giao diện
```

---

## Chạy kiểm thử (Tests)

```bash
python -m unittest discover -s tests -v
```

## License

Phát hành theo giấy phép **MIT License**. Bạn tự do sử dụng, chỉnh sửa và đóng góp cho dự án.
