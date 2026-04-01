import os

FILE_NAME = "tasks.txt"

# Đọc dữ liệu từ file
def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return [line.strip() for line in f.readlines()]

# Lưu dữ liệu vào file
def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(task + "\n")

# Hiển thị danh sách
def show_tasks(tasks):
    if not tasks:
        print("📭 Chưa có công việc nào.")
    else:
        print("\n📋 Danh sách công việc:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

# Thêm công việc
def add_task(tasks):
    task = input("➕ Nhập công việc: ")
    tasks.append(task)
    save_tasks(tasks)
    print("✅ Đã thêm!")

# Xoá công việc
def delete_task(tasks):
    show_tasks(tasks)
    try:
        index = int(input("❌ Nhập số để xoá: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            save_tasks(tasks)
            print(f"🗑️ Đã xoá: {removed}")
        else:
            print("⚠️ Không hợp lệ!")
    except:
        print("⚠️ Lỗi nhập!")

# Main chương trình
def main():
    tasks = load_tasks()

    while True:
        print("\n====== TASK MANAGER ======")
        print("1. Xem danh sách")
        print("2. Thêm công việc")
        print("3. Xoá công việc")
        print("4. Thoát")

        choice = input("👉 Chọn: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            print("👋 Tạm biệt!")
            break
        else:
            print("⚠️ Chọn sai!")

if __name__ == "__main__":
    main()