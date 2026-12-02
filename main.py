@D1546657_古珈宇

from people import build_numbers
from tally import count_numbers


def main():
    count_str = input("請輸入人數：")
    n = int(count_str)
    names = []
    birthdays = []

    for _ in range(n):
        name = input("請輸入姓名：").strip()
        birthday_str = input("請輸入 8 位數生日(YYYYMMDD):").strip()
        names.append(name)
        birthdays.append(int(birthday_str))
    person_numbers = build_numbers(names, birthdays)
    for name in names:
        print(f"{name}: {person_numbers[name]}")
    number_list = []
    for name in names:
        number_list.append(person_numbers[name])
    summary = count_numbers(number_list)
    for num in summary:
        print(f"靈數 {num}: {summary[num]} 人")

if __name__ == "__main__":
    main()



    
    
