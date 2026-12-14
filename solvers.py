def euler(f,x0,y0,h,x_end):
    if h<=0 or x_end<x0: raise ValueError('invalid grid')
    x,y=x0,y0
    while x<x_end-1e-12:
        step=min(h,x_end-x)
        y += step*f(x,y)  # наклон только в старой левой точке
        x += step
    return y

def euler_heun(f,x0,y0,h,x_end):
    if h<=0 or x_end<x0: raise ValueError('invalid grid')
    x,y=x0,y0
    while x<x_end-1e-12:
        step=min(h,x_end-x)
        left=f(x,y)
        predictor=y+step*left
        y += step*(left+f(x+step,predictor))/2
        x += step
    return y
