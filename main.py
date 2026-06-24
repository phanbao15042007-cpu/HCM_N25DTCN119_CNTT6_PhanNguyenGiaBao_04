import sys

class order:
    def __init__(self, id, customer_name, product_name, unit_price, quantity, shipping_fee, voucher):
        self.id = id
        self.name = customer_name
        self.product_name = product_name
        self.price = unit_price
        self.quantity = quantity
        self.fee = shipping_fee
        self.voucher = voucher
        self.total_amount = 0
        self.order_type = ""


    def calculate_total_amount(self):
        self.total_amount = self.price * self.quantity + self.fee - self.voucher

    def classify_order(self):
        if self.total_amount < 500000:
            self.order_type = "Nhỏ"
        elif self.total_amount < 2000000:
            self.order_type = "Trung bình"
        elif self.total_amount < 10000000:
            self.order_type = "Lớn"
        else:
             self.order_type = "VIP"

class OrderManager:
    def __init__(self):
        self.orders = []

    def add_order(self):
        pass

    def show_all(self):
        if not self.orders:
            print("Hệ thống chưa có mã đơn nào")
            return
        print(f"{'Mã Đơn Hàng':<15} | {'Tên khách hàng':<15} | {'Tên sản phẩm':<15} | {'Đơn giá':<15} | {'Số lượng':<15} | {'Phí vận chuyển':<15} | {'Voucher':<15} | {'Tổng tiền':<15} | {'Phân loại đơn hàng':<15}")
        for order in self.orders:
            print(
                f"{order.id:<10}"
                f"{order.name:<25}"
                f"{order.product_name:<15}"
                f"{order.unit_price:<15}"
                f"{order.quantity:<15}"
                f"{order.fee:<20}"
                f"{order.voucher:<20}"
                f"{order.total_amount:<20}"
                f"{order_type:<20}"
            )
    def update_order():
        pass

    def delete_order(self):
        if not self.orders:
            print("Hệ thống chưa có mã đơn nào")
            return

        order_id = input("Nhập mã đơn cần xóa: ")

        for order in self.orders:
            if order.id == order_id:

                confirm = input(
                    "Bạn có chắc muốn xóa đơn hàng này khỏi hệ thống không? (Y/N): "
                ).lower()

                if confirm == "y":
                    self.orders.remove(order)
                    print("Xóa thành công!")
                else:
                    print("Đã hủy thao tác")

                return

        print("Không tìm thấy mã đơn")

    def search_order(self):
        if not self.orders:
            print("Hệ thống chưa có mã đơn nào")
            return

        keyword = input("Nhập tên khách hàng cần tìm: ").lower()

        found = False

        for order in self.orders:
            if keyword in order.name.lower():
                found = True

                print(
                f"{order.id} |"
                f"{order.name} |"
                f"{order.product_name} |"
                f"{order.unit_price} |"
                f"{order.quantity} |"
                f"{order.fee} |"
                f"{order.voucher} |"
                f"{order.total_amount} |"
                f"{order_type} |"
                )

        if not found:
            print("Không tìm thấy vận đơn phù hợp")

def main():
    manager = OrderManager()

    while True:
        print("""
================ MENU ================
1. Hiển thị danh sách vận đơn trong hệ thống
2. Thêm đơn hàng mới 
3. Cập nhật đơn hàng
4. Xóa vận đơn hàng
5. Tìm kiếm đơn hàng
6. Thoát
=====================================
""")

        choice = input("Nhập lựa chọn của bạn: ")

        match choice:
            case "1":
                manager.show_all()

            case "2":
                pass

            case "3":
                pass

            case "4":
                manager.delete_order()

            case "5":
                manager.search_order()

            case "6":
                print("Thoát chương trình")
                break

            case _:
                print("Lựa chọn không hợp lệ. Vui lòng thử lại.")


if __name__ == "__main__":
    main()
