import json
from apify_client import ApifyClient

# Khởi tạo ApifyClient với API token của bạn
client = ApifyClient("APIFY_API_TOKEN")

# 1. Khai báo danh sách các URL bài viết bạn muốn crawl dự phòng
post_urls = [
    "https://www.threads.com/@hoctaphoctap/post/DYyOIBEkzYN",
    "https://www.threads.com/@di.dihoccode/post/DOkLEN9k4GI",
    "https://www.threads.com/@studywith.quan/post/DW9GJRfEvF4",
    "https://www.threads.com/@luck2fast/post/C49MfJXszyq",
    "https://www.threads.com/@ngaocontent/post/DEAA7nrvXbs",
    "https://www.threads.com/@_tttdwng.6/post/DDKgzxazSZB",
    "https://www.threads.com/@_tttdwng.6/post/DDKgzxazSZB/media",
    "https://www.threads.com/@dong_isworking/post/DDLq0advZhO",
    "https://www.threads.com/@cobemecoding__/post/DV-9BTZgeyJ",
    "https://www.threads.com/@di.dihoccode/post/DQB2CbskV9P",
    "https://www.threads.com/@bachlacduong.tarot/post/DK9nVnITx3U",
    "https://www.threads.com/@mai_dinh_thang/post/C6Jtx6Exbok",
    "https://www.threads.com/@l_thchuc12/post/DN7znA9k6VR",
    "https://www.threads.com/@yeon_hwa1628/post/DUNtEKQj4La",
    "https://www.threads.com/@funny.3700/post/DRPEzBUDvBt",
]

start_urls = [{"url": url} for url in post_urls]

# 2. Xử lý làm sạch URL và cấu trúc lại theo chuẩn Apify
valid_urls_for_apify = []
for link in post_urls:
    # Đổi threads.com thành threads.net
    clean_link = link.replace("threads.com", "threads.net")
    
    # Loại bỏ đuôi /media ở cuối URL (nếu có)
    clean_link = clean_link.split("/media")[0]
    
    # Bọc URL vào trong dictionary
    valid_urls_for_apify.append({"url": clean_link})

# 3. Truyền danh sách đã làm sạch vào run_input
run_input = {
    "post_urls": valid_urls_for_apify, 
    "maxReplies": 30, # (Bạn có thể thử đổi thành "max_comments": 50 nếu Actor này dùng từ khóa đó)
}

print(f"Đang tiến hành crawl dữ liệu từ {len(post_urls)} bài viết...")

# 4. Đổi ID/Tên của Actor chuyên dụng cho Threads
run = client.actor("futurizerush/threads-replies-scraper").call(run_input=run_input)

comments_data = []
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    comments_data.append(item)

# 5. Đổi tên file output cho đúng ngữ cảnh
file_name = "threads_comments.json"
with open(file_name, "w", encoding="utf-8") as f:
    json.dump(comments_data, f, ensure_ascii=False, indent=4)

print(f"Hoàn tất! Đã gom được {len(comments_data)} bình luận và lưu vào '{file_name}'.")