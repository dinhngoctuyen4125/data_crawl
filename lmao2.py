import json

# Đọc file JSON
with open("threads_posts.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Lấy URL và loại bỏ trùng lặp nhưng vẫn giữ thứ tự
seen = set()
post_urls = []

for item in data:
    url = item.get("url")

    if url and url not in seen:
        seen.add(url)
        post_urls.append(url)

# In ra đúng format để dễ copy
print("post_urls = [")
for url in post_urls:
    print(f'    "{url}",')
print("]")