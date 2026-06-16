class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available

    def __str__(self):
        status = "Đang bán" if self.is_available else "Ngừng bán"
        return f"{self.code:<6} | {self.name:<15} | {self.price:<7} | {status}"


# Khởi tạo dữ liệu mẫu
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        print("===============================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == '1':
            print("\n--- DANH SÁCH ĐỒ UỐNG ---")
            print(
                f"{'Mã món':<6} | {'Tên món':<15} | {'Giá bán':<7} | {'Trạng thái'}")
            print("-" * 50)
            for drink in menu:
                print(drink)

        elif choice == '2':
            code = input("Nhập mã món: ")
            if any(d.code == code for d in menu):
                print("Mã món đã tồn tại trong hệ thống!")
                continue

            name = input("Nhập tên món: ")
            try:
                price = int(input("Nhập giá bán: "))
                if price <= 0:
                    print("Giá bán không hợp lệ!")
                else:
                    new_drink = Drink(code, name, price)
                    menu.append(new_drink)
                    print("Thành công: Đã thêm món vào thực đơn!")
            except ValueError:
                print("Giá bán không hợp lệ!")

        elif choice == '3':
            code = input("Nhập mã món cần cập nhật: ")
            found = False
            for drink in menu:
                if drink.code == code:
                    drink.toggle_available()
                    print(f"Đã cập nhật trạng thái món {code}.")
                    print(
                        f"Trạng thái hiện tại: {'Đang bán' if drink.is_available else 'Ngừng bán'}")
                    found = True
                    break
            if not found:
                print("Không tìm thấy món có mã này!")

        elif choice == '4':
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại.")


if __name__ == "__main__":
    main()
