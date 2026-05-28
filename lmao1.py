from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
import os
import json 

# ==========================================
# CẤU HÌNH CƠ BẢN
# ==========================================
PROFILE_PATH = r"D:\threads-comment\BotProfile" 
HASHTAG = "sachhay"
TARGET_COUNT = 20

def setup_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-notifications")
    options.add_argument("--start-maximized")
    options.add_argument(f"--user-data-dir={PROFILE_PATH}")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver

def crawl_threads_hashtag(driver, hashtag, target_count):
    print(f"\n--- BẮT ĐẦU TÌM KIẾM HASHTAG #{hashtag.upper()} TRÊN THREADS ---")
    
    # URL tìm kiếm hashtag của Threads (encode '#' thành '%23')
    url = f"https://www.threads.net/search?q=%23{hashtag}&serp_type=default"
    driver.get(url)
    time.sleep(8)
    
    posts_data = {} 
    last_height = driver.execute_script("return document.body.scrollHeight")
    
    while len(posts_data) < target_count:
        # TÌM LINK TRƯỚC: Threads luôn có định dạng /@username/post/ID
        post_links = driver.find_elements(By.XPATH, "//a[contains(@href, '/post/')]")
        
        for link in post_links:
            try:
                href = link.get_attribute("href")
                
                # Bỏ qua nếu link không hợp lệ
                if not href or "/post/" not in href:
                    continue
                    
                # Làm sạch link (bỏ các tham số theo dõi phía sau dấu '?')
                clean_url = href.split('?')[0]
                
                # LẤY TEXT: Đi ngược lên thẻ cha chứa nội dung. 
                # (Với DOM của Meta, thẻ cha thứ 4 đến 6 thường là container bao quanh toàn bộ bài viết)
                container = link.find_element(By.XPATH, "./ancestor::div[5]")
                text = container.text.strip()
                
                # --- ĐIỀU KIỆN LƯU VÀO JSON MỚI ---
                # Đã bỏ điều kiện len(text) > 30.
                # Sử dụng clean_url làm key để tránh lỗi ghi đè khi bài viết không có chữ.
                if clean_url:
                    if clean_url not in posts_data:
                        posts_data[clean_url] = {
                            "url": clean_url,
                            "content": text if text else "Không có nội dung chữ (Chỉ có ảnh/video)"
                        }
                    
                    if len(posts_data) >= target_count:
                        break
            except Exception:
                # Bỏ qua nếu thẻ DOM bị lỗi hoặc Stale Element
                continue
                
        print(f"Đã thu thập: {len(posts_data)}/{target_count} bài viết...")
        
        if len(posts_data) >= target_count:
            break
            
        # Cuộn trang
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(4) 
        
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            print("Đã chạm đáy hoặc bị Threads tạm ngắt tải.")
            break
        last_height = new_height
        
    return list(posts_data.values())[:target_count]

if __name__ == "__main__":
    # Đổi tên thư mục profile để tránh xung đột với phiên bản Facebook
    if not os.path.exists(PROFILE_PATH):
        os.makedirs(PROFILE_PATH)
        
    driver = setup_driver()
    
    try:
        driver.get("https://www.threads.net/")
        
        input("BẤM ENTER VÀO ĐÂY NẾU TRÌNH DUYỆT ĐÃ Ở TRANG CHỦ THREADS VÀ ĐĂNG NHẬP THÀNH CÔNG... ")
        
        results = crawl_threads_hashtag(driver, HASHTAG, TARGET_COUNT)
        
        output_filename = f"threads_posts.json"
        
        with open(output_filename, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=4)
            
        print("\n" + "="*50)
        print(f"THÀNH CÔNG! Đã lưu {len(results)} bài viết ra file: {output_filename}")
        print("="*50)
        
    except Exception as e:
        print(f"Lỗi không mong muốn: {e}")
        
    finally:
        driver.quit()