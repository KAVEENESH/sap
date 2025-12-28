def a(b,c):
    b=b^c
    c=b^c
    b=b^c
    print(f'swapped b is {b} and swapped c is {c}')
def f(b,c):
    b=(b&c)+(b|c)
    c=b+ (~c)+1
    b=b+ (~c)+1
    print(f'swapped b is {b} and swapped c is {c}')
a(1,2)
f(1,2)