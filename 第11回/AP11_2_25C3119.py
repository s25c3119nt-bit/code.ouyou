from pathlib import Path

def search_replace(buff, pattern, new_pattern):
    lbuff = list(buff)
    result = []
    i = 0
    m = len(pattern)
    while i < len(lbuff):
        j = 0
        while j < m and i + j < len(lbuff):
            if lbuff[i + j].lower() != pattern[j].lower():
                break
            j += 1
        if j == m:
            before = i == 0 or not lbuff[i - 1].isalnum()
            after = i + m == len(lbuff) or not lbuff[i + m].isalnum()
            if before and after:
                for ch in new_pattern:
                    result.append(ch)
                i += m
                continue
        result.append(lbuff[i])
        i += 1
    return "".join(result)


if __name__ == "__main__":
    with open('/Users/yokoyamatoshiki/Downloads/AP11演習用コード/English.txt', "r", encoding="utf-8") as f:
            buff = f.read()
    while True:
        pattern = input("検索する英単語を入力してください（終了：QUIT）：")
        if pattern == "QUIT":
                break
        new_pattern = input("置換する英単語を入力してください：")
        if pattern == "":
            print("検索文字列は空にできません")
        else:
            print(search_replace(buff, pattern, new_pattern))