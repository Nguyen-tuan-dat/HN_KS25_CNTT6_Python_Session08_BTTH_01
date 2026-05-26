# 1. Phân tích Input / Output
# Input:
# - Lựa chọn menu
# - Tên tài khoản TikTok
# - Tiêu đề video
# - Mô tả video
# - Danh sách hashtag
# - Hashtag cần kiểm tra
# - Từ khóa cần tìm và thay thế
# Output:
# - Báo cáo thống kê video
# - Tài khoản TikTok đã chuẩn hóa
# - Kết quả kiểm tra hashtag
# - Mô tả sau khi thay thế từ khóa
# - Thông báo lỗi nếu dữ liệu không hợp lệ
# 2. Đề xuất giải pháp
# - Dùng strip() để xóa khoảng trắng
# - Dùng title() để chuẩn hóa tiêu đề
# - Dùng lower() và upper() để chuyển chữ
# - Dùng split() để tách hashtag và từ
# - Dùng replace() để thay thế từ khóa
# - Dùng count() để đếm số lần xuất hiện
# - Dùng while True để tạo menu lặp
# - Dùng match-case để xử lý menu
# - Dùng isdigit() để kiểm tra menu hợp lệ
# 3. Thiết kế thuật toán (Pseudocode)
# B1: Hiển thị menu
# B2: Người dùng nhập lựa chọn
# Nếu chọn 1:
#   -> Nhập dữ liệu video
#   -> Chuẩn hóa dữ liệu
#   -> Thống kê mô tả và hashtag
# Nếu chọn 2:
#   -> Chuẩn hóa tài khoản TikTok
# Nếu chọn 3:
#   -> Kiểm tra hashtag hợp lệ
# Nếu chọn 4:
#   -> Tìm kiếm và thay thế từ khóa
# Nếu chọn 5:
#   -> Thoát chương trình
# Nếu nhập sai:
#   -> Báo lỗi và yêu cầu nhập lại

# 4. TRIỂN KHAI SOURCE CODE
video_description = ""
hashtags = []
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK =====")
    print("1. Nhập và phân tích thông tin video")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra tính hợp lệ của hashtag")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")
    choice = input("\n> Mời bạn chọn chức năng (1-5): ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue
    match int(choice):
        case 1:
            username = input("Nhập tên tài khoản: ")
            video_title = input("Nhập tiêu đề video: ")
            video_description = input("Nhập mô tả video: ")
            hashtag_input = input("Nhập hashtag (cách nhau bằng dấu phẩy): ")
            if username.strip() == "":
                print("Tên tài khoản không được rỗng")
                continue
            if video_description.strip() == "":
                print("Mô tả video không được rỗng")
                continue
            username = username.strip()
            video_title = video_title.strip().title()
            video_description = video_description.strip()
            hashtags = []
            hashtag_list = hashtag_input.split(",")
            for tag in hashtag_list:
                hashtags.append(tag.strip())
            description_length = len(video_description)
            word_count = len(video_description.split())
            hashtag_count = len(hashtags)

            print("\n===== BÁO CÁO VIDEO =====")
            print("Tên tài khoản:", username)
            print("Tiêu đề video:", video_title)
            print("Mô tả video:", video_description)
            print("Độ dài mô tả:", description_length)
            print("Số lượng từ:", word_count)
            print("Danh sách hashtag:", hashtags)
            print("Số lượng hashtag:", hashtag_count)
            print("Mô tả chữ thường:", video_description.lower())
            print("Mô tả chữ hoa:", video_description.upper())
        case 2:
            username = input("Nhập tên tài khoản TikTok: ")
            if username.strip() == "":
                print("Tên tài khoản không được rỗng")
                continue
            original_username = username
            normalized_username = "@" + username.strip().lower()
            print("Tên tài khoản ban đầu:", original_username)
            print("Tên tài khoản chuẩn hóa:", normalized_username)
        case 3:
            hashtag = input("Nhập hashtag cần kiểm tra: ").strip()
            if hashtag == "":
                print("Hashtag không được rỗng")
            elif not hashtag.startswith("#"):
                print("Hashtag phải bắt đầu bằng ký tự #")
            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")
            elif len(hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")
            else:
                is_valid = True
                for char in hashtag[1:]:
                    if not (char.isalnum() or char == "_"):
                        is_valid = False
                        break
                if is_valid:
                    print("Hashtag hợp lệ")
                    hashtags.append(hashtag)
                    print("Đã thêm hashtag vào danh sách")
                else:
                    print("Hashtag chứa ký tự không hợp lệ")
        case 4:
            if video_description == "":
                print("Chưa có mô tả video")
                continue
            find_keyword = input("Nhập từ khóa cần tìm: ")
            replace_keyword = input("Nhập từ khóa thay thế: ")
            if find_keyword in video_description:
                count_keyword = video_description.count(find_keyword)
                new_description = video_description.replace(
                    find_keyword,
                    replace_keyword
                )

                print("\n===== KẾT QUẢ THAY THẾ =====")
                print("Mô tả mới:", new_description)
                print("Số lần xuất hiện:", count_keyword)
            else:
                print("Không tìm thấy từ khóa cần tìm")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")
