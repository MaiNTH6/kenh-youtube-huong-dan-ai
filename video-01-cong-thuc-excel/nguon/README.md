# Mã nguồn dựng video 01

- `lines.txt`: lời đọc, mỗi dòng gồm mã câu | phụ đề | cách đọc cho giọng máy
- `voice.py`: tạo `voice.wav` và `segs.json` (mốc thời gian) bằng Piper
- `page.html`, `render.js`: vẽ hoạt cảnh, xuất khung hình vào `fr/`
- `thumb.html`: ảnh bìa
- `mk.py`: tạo file Excel mẫu

Chạy trong thư mục này. Cần Python, Node.js, Playwright và ffmpeg.

```sh
pip install piper-tts numpy openpyxl
npm install --prefix fonts @fontsource/be-vietnam-pro @fontsource/jetbrains-mono
mkdir -p seg
python voice.py duong-dan/vi_VN-vais1000-medium.onnx
node render.js all
cd fr && ffmpeg -f concat -i list.txt -i ../voice.wav -vf "fps=25,format=yuv420p" -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" -c:v libx264 -crf 18 -tune animation -c:a aac -b:a 192k -shortest -movflags +faststart ../../video-01.mp4
```

Giọng `vits-piper-vi_VN-vais1000-medium` tải từ trang phát hành `tts-models` của k2-fsa/sherpa-onnx.
Dữ liệu huấn luyện giọng: VAIS-1000, giấy phép CC BY 4.0, cần ghi nguồn khi đăng video.
