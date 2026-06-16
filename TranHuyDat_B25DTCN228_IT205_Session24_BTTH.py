from tabulate import tabulate


class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    @property
    def status(self):
        return "Đang bán" if self.is_available else "Ngừng bán"

    def toggle_available(self):
        self.is_available = not self.is_available


def display_menu(menu):
    print("\n--- DANH SÁCH ĐỒ UỐNG ---")

    drinks = [
        [drink.code, drink.name, f"{drink.price:,.0f}", drink.status] for drink in menu
    ]

    table = tabulate(
        drinks, headers=["Mã món", "Tên món", "Giá bán", "Trạng thái"], tablefmt="grid"
    )

    print(table)


def check_exists(menu, drink_id):
    for drink in menu:
        if drink.code == drink_id:
            return drink
    return None


def add_drink(menu):
    drink_id = input("Nhập mã món: ").strip().upper()

    if check_exists(menu, drink_id):
        print("Mã món đã tồn tại trong hệ thống!")
        return

    drink_name = input("Nhập tên đồ uống: ").strip().title()

    try:
        drink_price = float(input("Nhập giá món: "))

        if drink_price <= 0:
            print("Giá món phải lớn hơn 0!")
            return

    except ValueError:
        print("Giá món không hợp lệ!")
        return

    menu.append(Drink(drink_id, drink_name, drink_price))

    print(f"Thành công: Đã thêm món '{drink_name}' vào thực đơn!")


def change_status_drink(menu):
    drink_id = input("Nhập mã món cần cập nhật: ").strip().upper()

    drink = check_exists(menu, drink_id)

    if not drink:
        print("Không tìm thấy món này!")
        return

    drink.toggle_available()

    print(f"Đã cập nhật trạng thái của món {drink_id}.")
    print(f"Trạng thái hiện tại: {drink.status}")


def main():
    menu = [
        Drink("CF01", "Cà phê sữa", 35000),
        Drink("TS01", "Trà sữa matcha", 45000),
        Drink("TD01", "Trà đào cam sả", 40000),
    ]

    while True:
        print("""
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===
1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình
=================================================
""")

        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                display_menu(menu)

            case "2":
                add_drink(menu)

            case "3":
                change_status_drink(menu)

            case "4":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
