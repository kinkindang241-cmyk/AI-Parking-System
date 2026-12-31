import time
from datetime import datetime

# Initialize 50 parking spaces (Data Structure: Hash Table / Dictionary)
# 自動建立 50 個車位 (資料結構：雜湊表 / 字典)
parking_lot = {f"P{i:02d}": None for i in range(1, 51)}

# Store entry timestamp {plate_number: timestamp}
# 記錄車輛入場時間 {車牌號碼: 時間戳記}
parking_time = {}

total_revenue = 0      # Total revenue / 總營收
history_log = []       # Exit history records / 離場紀錄


# 1. Display Parking Lot Status / 顯示車位狀態
def show_parking():
    print("\n===== AI Smart Parking Lot / AI 智慧停車場 =====")
    for space, car in parking_lot.items():
        if car is None:
            print(f"{space} 🟢 Available / 空車位")
        else:
            print(f"{space} 🔴 Occupied / 已停車 [{car}]")

    empty = list(parking_lot.values()).count(None)
    used = len(parking_lot) - empty
    print("-" * 45)
    print(f"Total (總車位): {len(parking_lot)} | Empty (空車位): {empty} | Used (已使用): {used}")
    
    if empty == 0:
        print("⚠️ WARNING: Parking lot is FULL! / 警告：停車場已滿！")
    elif empty <= 5:
        print("⚠️ NOTICE: Few spaces left! / 提醒：剩餘車位不多！")


# 2. Vehicle Entry / 車輛進入
def car_enter():
    # Strip spaces and convert to uppercase / 自動去除空白並轉大寫
    plate = input("Enter license plate (請輸入入場車牌號碼): ").strip().upper()
    if not plate:
        print("❌ Error: License plate cannot be empty! / 錯誤：車牌不可為空！")
        return

    # Block duplicate entry (O(1) lookup) / 阻擋重複入場
    if plate in parking_time:
        print(f"🚫 Duplicate Entry: Vehicle [{plate}] is already inside! / 阻擋入場：車輛 [{plate}] 已經在停車場內！")
        return

    # Find the first available space / 尋找第一個空車位
    for space, car in parking_lot.items():
        if car is None:
            parking_lot[space] = plate
            parking_time[plate] = time.time()
            enter_str = datetime.now().strftime("%H:%M:%S")
            print(f"✅ Entry Success (停車成功)! Plate (車牌): {plate} | Space (車位): {space} | Time (入場時間): {enter_str}")
            return

    print("🚫 Parking lot is FULL, entry denied! / 停車場已滿，無法入場！")


# 3. Vehicle Exit & Fee Calculation / 車輛離開與結算
def car_exit():
    global total_revenue
    plate = input("Enter exiting license plate (請輸入離場車牌號碼): ").strip().upper()

    # Block exit if vehicle is not in the lot / 阻擋不在場車牌出場
    if plate not in parking_time:
        print(f"🚫 Not Found: Vehicle [{plate}] is not in the parking lot! / 找不到車輛 [{plate}]，無法辦理離場！")
        return

    for space, car in parking_lot.items():
        if car == plate:
            duration = time.time() - parking_time[plate]
            hours = max(1, int(duration // 3600) + 1)
            fee = hours * 30

            print("\n----- Exit Receipt / 離場結算單 -----")
            print(f"License Plate (車牌號碼): {plate}")
            print(f"Parking Space (停放車位): {space}")
            print(f"Duration (停車時間): {round(duration / 60, 2)} mins / 分鐘 ({hours} hr(s) / 小時)")
            print(f"Parking Fee (停車費用): {fee} NTD / 元")
            print("-------------------------------------")

            # Update data structures and revenue / 更新資料結構與營收紀錄
            total_revenue += fee
            history_log.append(f"{plate} - Fee (費用): {fee} NTD (元)")
            parking_lot[space] = None
            del parking_time[plate]

            print("✅ Vehicle exited successfully! / 車輛已成功離場！")
            return


# 4. Search Vehicle Location (Extra Feature 1) / 查詢車輛位置 (新功能 1)
def search_car():
    plate = input("Enter plate to search (請輸入要查詢的車牌號碼): ").strip().upper()
    if plate not in parking_time:
        print(f"🔍 Not Found: [{plate}] is currently not in the lot. / 查無此車：[{plate}] 目前不在場內。")
        return

    for space, car in parking_lot.items():
        if car == plate:
            duration = time.time() - parking_time[plate]
            est_fee = max(1, int(duration // 3600) + 1) * 30
            print(f"📍 Vehicle [{plate}] is parked at space 【{space}】 / 車輛 [{plate}] 目前停在【{space}】號車位。")
            print(f"⏱️ Parked for (已停放): {round(duration / 60, 2)} mins (分鐘) | Est. Fee (預估費用): {est_fee} NTD (元)")
            return


# 5. Revenue & History Statistics (Extra Feature 2) / 營收與離場紀錄統計 (新功能 2)
def show_revenue():
    print("\n===== Revenue & Statistics / 停車場營收統計 =====")
    print(f"💰 Total Revenue (目前累計總營收): {total_revenue} NTD / 元")
    print(f"🚗 Total Exited Vehicles (累計離場車輛數): {len(history_log)} cars / 輛")
    if history_log:
        print("📋 Exit History (離場明細):")
        for record in history_log:
            print("  -", record)


# Main Program Loop / 主程式迴圈
def main():
    while True:
        print("\n===== Parking Management System / 停車場管理系統 =====")
        print("1. View Parking Status / 查看停車場狀態")
        print("2. Vehicle Entry / 車輛進入")
        print("3. Vehicle Exit (Checkout) / 車輛離開 (結算)")
        print("4. Search Vehicle Location / 查詢車輛位置 (New)")
        print("5. Revenue & Statistics / 營收與紀錄統計 (New)")
        print("6. Exit System / 離開系統")

        choice = input("Select an option / 請選擇功能 (1-6): ").strip()

        if choice == "1":
            show_parking()
        elif choice == "2":
            car_enter()
        elif choice == "3":
            car_exit()
        elif choice == "4":
            search_car()
        elif choice == "5":
            show_revenue()
        elif choice == "6":
            print("System closed! / 系統結束！")
            break
        else:
            print("❌ Invalid input, please try again! / 輸入錯誤，請重新輸入！")


if __name__ == "__main__":
    main()
