from solvers import euler,euler_heun
from math import exp
print('## y′=y, y(0)=1, x in [0,1]')
print('| h | Euler | error | previous/error | Heun | error | Euler/Heun |')
print('|---|---|---|---|---|---|---|')
prev=None
for h in [.5,.25,.125,.0625,.03125,.01]:
    a=euler(lambda x,y:y,0,1,h,1);b=euler_heun(lambda x,y:y,0,1,h,1)
    ea,eb=abs(a-exp(1)),abs(b-exp(1))
    print(f'|{h}|{a:.9f}|{ea:.9f}|{prev/ea if prev else 0:.5f}|{b:.9f}|{eb:.9f}|{ea/eb:.5f}|')
    prev=ea
assert abs(euler(lambda x,y:y,0,1,.25,1)-2.44140625)<1e-12
assert abs(euler_heun(lambda x,y:y,0,1,.25,1)-2.69485569)<1e-8
print('\n## Шаги контрольного прогона h=0.25')
for i in range(1,5):
    x=i*.25
    print(f'x={x}: Euler={euler(lambda x,y:y,0,1,.25,x):.9f}; Heun={euler_heun(lambda x,y:y,0,1,.25,x):.9f}')
e1=abs(euler(lambda x,y:y,0,1,.1,1)-exp(1));e2=abs(euler(lambda x,y:y,0,1,.01,1)-exp(1))
print(f'Уплотнение 0.1→0.01: ошибка меньше в {e1/e2:.5f} раза. Первый порядок требует примерно 10-кратного числа шагов для 10-кратного снижения ошибки. Heun даёт второй порядок: примерно четверть ошибки при половине шага, ценой двух вычислений f.')
print('\n## Кофе: T′=-0.1(T-20), T(0)=95, h=0.5')
print('| t | exact | Euler | Heun |')
print('|---|---|---|---|')
for t in [2,4,6,8,10]:
    a=euler(lambda t,y:-.1*(y-20),0,95,.5,t);b=euler_heun(lambda t,y:-.1*(y-20),0,95,.5,t)
    print(f'|{t}|{20+75*exp(-.1*t):.9f}|{a:.9f}|{b:.9f}|')
for h in [1,.5,.1]:
    a=euler(lambda t,y:-.1*(y-20),0,95,h,10)
    print(f'h={h}: Euler={a:.9f}; error={abs(a-(20+75*exp(-1))):.9f}')
ea=abs(euler(lambda t,y:-.1*(y-20),0,95,.5,10)-(20+75*exp(-1)))
eb=abs(euler_heun(lambda t,y:-.1*(y-20),0,95,.5,10)-(20+75*exp(-1)))
print(f'Выбор: Heun при h=0.5, ошибка {eb:.9f} против {ea:.9f}: точнее в {ea/eb:.4f} раза. Два вызова правой части вместо одного. Для этой модели Heun остаётся выше точного решения во всех приведённых узлах; противоположная фраза в условии противоречит его же контрольной таблице.')
