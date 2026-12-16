def bubble_sort(array):
    for i in range(len(array) - 1):
        for j in range(len(array) - 1 - i):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
        print(array)
if __name__ == "__main__":
    n = int(input())
    data = [list(map(int, input().split())) for i in range(n)]

    print('ソート前')
    print(*data, sep='\n')

    array = []
    for row in data:
        array.extend(row)

    print('ソートの途中経過')
    bubble_sort(array)

    index = 0
    for i in range(n):
        for j in range(len(data[i])):
            data[i][j] = array[index]
            index += 1

    print('ソート後')
    print(*data, sep='\n')
