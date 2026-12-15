"""Generate ENTROPY's animated Lorenz attractor using RK4."""
from pathlib import Path
import math

def f(p):
    x,y,z=p
    return (10*(y-x), x*(28-z)-y, x*y-8*z/3)

def step(p,h=.008):
    a=f(p)
    b=f(tuple(v+h*k/2 for v,k in zip(p,a)))
    c=f(tuple(v+h*k/2 for v,k in zip(p,b)))
    d=f(tuple(v+h*k for v,k in zip(p,c)))
    return tuple(v+h*(i+2*j+2*k+l)/6 for v,i,j,k,l in zip(p,a,b,c,d))

p=(1.,1.,1.)
points=[]
for i in range(12000):
    p=step(p)
    if i>1000 and i%5==0:
        x,y,z=p
        points.append((680+x*9+y*2, 280-z*4.5))
path="M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in points)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="320" viewBox="0 0 1000 320">
<title>ENTROPY — Lorenz attractor</title>
<rect width="1000" height="320" rx="12" fill="#080808"/>
<path d="{path}" fill="none" stroke="#a78bfa" stroke-width=".65" opacity=".35"/>
<path d="{path}" pathLength="1000" fill="none" stroke="#e9ddff" stroke-width="1.5" stroke-dasharray="35 965">
<animate attributeName="stroke-dashoffset" from="1000" to="0" dur="24s" repeatCount="indefinite"/>
</path>
<g font-family="monospace">
<text x="45" y="55" fill="#a78bfa" font-size="12" letter-spacing="3">ENTROPY / EXPERIMENT 001</text>
<text x="45" y="145" fill="#ffffff" font-size="48" font-weight="bold">AVENASH</text>
<text x="45" y="178" fill="#bcbcbc" font-size="14">Intelligence. Mathematics. Computation.</text>
<text x="45" y="270" fill="#888888" font-size="11">LORENZ SYSTEM / RK4 INTEGRATION</text>
<text x="45" y="290" fill="#888888" font-size="11">sigma = 10 / rho = 28 / beta = 8/3</text>
</g></svg>'''
out=Path(__file__).resolve().parents[1]/"assets"/"entropy.svg"
out.parent.mkdir(exist_ok=True)
out.write_text(svg,encoding="utf-8")
