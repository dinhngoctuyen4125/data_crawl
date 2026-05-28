import json
import csv

# Đọc file JSON (Lưu ý: Đảm bảo tên file khớp với file bạn đã lưu)
input_file = "threads_comments.json" # Hoặc "threads_comments.json" nếu bạn đã đổi tên
with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)

# Ghi ra CSV
with open("output.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)

    # Header
    writer.writerow(["text", "topic", "hastag"])

    # Tạo một set để lưu các câu đã gặp (dùng để lọc trùng lặp)
    seen_texts = set()

    # Dữ liệu
    for item in data:
        # Sử dụng đúng key "text_content" từ cấu trúc JSON
        raw_text = item.get("text_content")
        text = (raw_text or "").strip()

        # Điều kiện lọc:
        # 1. text phải có nội dung (không rỗng)
        # 2. Chiều dài text phải từ 20 kí tự trở lên
        # 3. text chưa từng xuất hiện trong seen_texts (chưa bị trùng)
        if text and len(text) >= 20 and text not in seen_texts:
            
            # Thêm text này vào set để đánh dấu là đã ghi, 
            # nếu vòng lặp sau gặp lại câu này sẽ tự động bỏ qua
            seen_texts.add(text)
            
            # Ghi dữ liệu ra CSV, bạn có thể đổi "makeup" hoặc "lamdep" tùy ý
            writer.writerow([text, "giao_duc", "sachhay"])

print("Hoàn tất! Đã lưu dữ liệu vào output.csv. (Đã lọc trùng lặp và các câu ngắn hơn 20 kí tự)")