#1
def gaz(p = None, v = None, n = None, t =  None, r = 8.31):
    if p is None:
        return n * r * t / v
    elif v is None:
        return n * r * t / p
    elif n is None:
        return p * v / (r * t)
    elif t is None:
        return p * v / (n * r)
p = gaz(None, 2, 1, 300)
v = gaz(1000, None, 1, 300)
n = gaz(1000, 2, None, 300)
t = gaz(1000, 2, 1, None)
print(p)
print(v)
print(n)
print(t)

#2
def words(text, **kwards):
    stop_words = kwards.get('stop_words',[])
    words = text.split()
    result =[]
    for word in words:
        if word not in stop_words:
            result.append(word)
    return ' '.join(result)
text = 'Я учусь в ЧГУ'
f = words(text, stop_words = ['в'])
print(f)

#3
def f(text):
    result = [word for word in text.split() if len(word) > 4]
    return result
text = 'Я учусь в ЧГУ'
a = f(text)
print(a)