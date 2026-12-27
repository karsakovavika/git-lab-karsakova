f = open ('matr.txt', 'w')
m = [[2, 5, 1], [7, 3, 4], [6, 9, 2]]
for line in m:
    s = ' '.join(map(str,line))
    f.write(s+'\n')
f.close()

try:
    f = open ('matr.txt', 'r')
    a = f.readlines()
    f.close()
    b =[]
    for line in a:
        c = list(map(int, line.split()))
        b.append(max(c))
    f = open ('resul.txt', 'w')
    f.write(str(b))
    f.close()
except FileNotFoundError:
    print('Не удается найти файл')
except PermissionError:
    print('Нет разрешения доступа')
except:
    print('Произошла какая-то ошибка')