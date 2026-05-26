while True:
    print("""
    HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK
1. Nhập và phân tích thông tin video
2. Chuẩn hóa tên tài khoản
3. Kiểm tra tính hợp lệ của hashtag
4. Tìm kiếm và thay thẻ từ khóa trong mô tả
5. Thoát chương trình
""")
    
    choice = int(input(">>> Mời bạn chọn chức năng (1-5):"))

    match choice :
        case 1 :
            name = input("Tên tài khoản người đăng video: ")
            title_video = input("Tiêu đề video: ")
            describe = input("Mô tả video: ")
            hastag = input("Danh sách hastag, cách nhau bởi dấu phẩy: ")

            name = name.strip()
            title_video = title_video.strip().title()
            describe = describe.strip()
            lens_describe = len(describe)
            number_word = len(describe.split(" "))
            hastag = hastag.strip().replace(" ", "")
            number_hastag = len(hastag.split(","))
            des_lower = describe.lower()
            des_upper = describe.upper()

            print(f"""            
            Tên tài khoản: {name}
            Tiêu đề video: {title_video}
            Mô tả video: {describe}
            Độ dài mô tả: {lens_describe}
            Số từ trong mô tả: {number_word}
            Hashtag: {hastag} 2

            Số lượng hashtag: {number_hastag}
            Mô tả in thường: {des_lower}
            Mô tả in hoa: {des_upper}
""")
        case 2 :
            name_after = name.strip().lower()

            print(f"""
                  Tên tài khoản ban đầu: {name}
                  Tên tài khoản sau khi chuẩn hóa: @{name_after}""")

        case 3 :
            hashtag = input("Nhập hashtag cần kiểm tra: ")
            hashtag = hashtag.strip()

            if hashtag == "":
                print("Hashtag không được rỗng")

            elif hashtag[0] != "#":
                print("Hashtag phải bắt đầu bằng ký tự #")
            elif len(hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")
            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")
            else:
                correct = True

                for char in hashtag[1:]:
                    if not (char.isalnum() or char == "_"):
                        correct = False
                        break

                if correct:
                    print("Hashtag hợp lệ")
                else:
                    print("Hashtag chỉ được chứa chữ cái, chữ số hoặc dấu gạch dưới")

        case 4 :
            keyword = input("Ttừ khóa cần tìm: ")
            new_keyword = input("Từ khóa thay thế: ")

            describe = describe.strip()
            keyword = keyword.strip()
            new_keyword = new_keyword.strip()

            if keyword in describe:
                count = describe.count(keyword)
                describe = describe.replace(keyword, new_keyword)
                print(f"Mô tả sau khi thay thế: {describe}")
                print(f"Từ khóa '{keyword}' xuất hiện {count} lần trong mô tả")
            else:
                print("Từ khóa không tồn tại trong mô tả")

        case 5 :
            print("Thoát chương trình")
            break

        case _ :
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")