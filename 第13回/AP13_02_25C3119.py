def bubble_sort(data, command):
    for i in range(len(data) - 1):
        for j in range(len(data) - 1 - i):
            if command == 0:
                swap = data[j][command] > data[j + 1][command]
            else:
                swap = data[j][command] < data[j + 1][command]

            if swap:
                data[j], data[j + 1] = data[j + 1], data[j]

if __name__ == "__main__":
    n = int(input())
    data = [list(map(int, input().split())) for i in range(n)]

    while True:
        command = int(input())

        if command == 99:
            print("終了")
            break

        if command == 0:
            print("学生番号でソート")
        elif command == 1:
            print("英語の成績でソート")
        elif command == 2:
            print("数学の成績でソート")
        elif command == 3:
            print("国語の成績でソート")
        else:
            continue

        bubble_sort(data, command)
        print(*data, sep="\n")
