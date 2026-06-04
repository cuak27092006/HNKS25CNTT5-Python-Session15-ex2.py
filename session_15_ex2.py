atm_vault_balance = 50000000
user_account_balance = 10000000 
def menu():
    print("\n============= SMART ATM =============")
    print("1. Xem số dư")
    print("2. Nạp tiền")
    print("3. Rút tiền")
    print("4. Kết thúc giao dịch")
    print("=====================================")

def display_balances():
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

def handle_deposit():
    global user_account_balance
    global atm_vault_balance

    print("\n--- NẠP TIỀN ---")

    while True:
        so_tien_muon_nap = input("Nhập số tiền muốn nạp: ")

        if not so_tien_muon_nap.isdigit():
            print("Dữ liệu không hợp lệ!")
            continue

        so_tien_muon_nap = int(so_tien_muon_nap)

        if so_tien_muon_nap <= 0:
            print("Số tiền không hợp lệ!")
            continue

        break

    user_account_balance += so_tien_muon_nap
    atm_vault_balance += so_tien_muon_nap

    print(f"Giao dịch thành công! Số dư: {user_account_balance:,} VND")

def handle_withdraw():
    global user_account_balance
    global atm_vault_balance

    print("\n--- RÚT TIỀN ---")

    fee = 1100

    while True:
        amount = input("Nhập số tiền cần rút: ")

        if not amount.isdigit():
            print("Dữ liệu không hợp lệ!")
            continue

        amount = int(amount)

        if amount <= 0:
            print("Số tiền không hợp lệ")
            continue

        if amount % 50000 != 0:
            print("Số tiền rút phải là bội số của 50,000")
            continue

        total_deduction = amount + fee  

        if total_deduction > user_account_balance:
            print("Giao dịch thất bại: Tài khoản không đủ tiền.")
            continue

        if amount > atm_vault_balance:
            print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
            continue

        break

    user_account_balance -= total_deduction
    atm_vault_balance -= amount

    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: {fee:,} VND")
    print(f"Bạn đã rút thành công {amount:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

while True:

    menu()

    choice = input("Chọn chức năng (1-4): ")

    match choice:
        case "1":
            display_balances()

        case "2":
            handle_deposit()

        case "3":
            handle_withdraw()

        case "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")