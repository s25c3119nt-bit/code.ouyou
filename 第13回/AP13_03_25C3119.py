import sys

for line in sys.stdin:
    if not line.strip():
        continue
    i = int(line)
    if i % 3 == 0 and i % 5 == 0:
        result = 'FizzBuzz'
    elif i == 999:
        break
    elif i % 3 == 0:
        result = 'Fizz'
    elif i % 5 == 0:
        result = 'Buzz'
    
    else:
        result = i
    print(f'入力数字 {i:3d} ⇒ {result}')