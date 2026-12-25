# Draws images/ed-visits.svg from the workshop data and the 2025 forecast printed in the
# exponential smoothing hands-on (session 4). Simulated data.
import csv, sys
phone=len(sys.argv)>3  # a narrower picture, 2019 onwards, for small screens
rows=[r for r in csv.DictReader(open(sys.argv[1])) if r['hospital']=='Hospital A']
first=48 if phone else 0
obs=[(i,int(r['visits'])) for i,r in enumerate(rows) if i>=first]
fc=[(5899,5381,6417),(5753,5194,6311),(5480,4883,6077),(5160,4527,5792),(5080,4414,5747),(5112,4413,5811),
    (5075,4345,5805),(5443,4683,6202),(5572,4784,6360),(5949,5133,6764),(5994,5152,6837),(6147,5279,7015)]
W,H,L,R,T,B=(400,330,52,10,14,34) if phone else (880,430,58,14,18,40); n=132; lo,hi=2000,7200
x=lambda i:L+(W-L-R)*(i-first)/(n-1-first); y=lambda v:T+(H-T-B)*(hi-v)/(hi-lo)
P=lambda pts:' '.join(f'{x(i):.1f},{y(v):.1f}' for i,v in pts)
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" font-family="Source Sans Pro,Segoe UI,Arial,sans-serif" font-size="17">']
o.append(f'<title>Monthly emergency visits at Hospital A, {2015+first//12} to 2024, with a forecast for 2025 (simulated data)</title>')
o.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
for v in range(2000,7001,1000):
    o.append(f'<line x1="{L}" x2="{W-R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#e3e7ea"/><text x="{L-8}" y="{y(v)+6:.1f}" text-anchor="end" fill="#5c656c">{v:,}</text>')
for k in range(first//12,11):
    o.append(f'<text x="{x(12*k+5.5):.1f}" y="{H-12}" text-anchor="middle" fill="#5c656c">{2015+k}</text>')
band=[(120+i,f[2]) for i,f in enumerate(fc)]+[(120+i,fc[i][1]) for i in range(11,-1,-1)]
o.append(f'<polygon points="{P(band)}" fill="#ff7518" opacity=".22"/>')
o.append(f'<polyline points="{P(obs)}" fill="none" stroke="#2780e3" stroke-width="2.6" stroke-linejoin="round"/>')
o.append(f'<polyline points="{P([obs[-1]]+[(120+i,f[0]) for i,f in enumerate(fc)])}" fill="none" stroke="#d65400" stroke-width="3.4" stroke-linejoin="round"/>')
low=min([p for p in obs if 60<=p[0]<72],key=lambda t:t[1])
lab=lambda X,Y,t,c,a='middle':o.append(f'<text x="{X:.1f}" y="{Y:.1f}" text-anchor="{a}" fill="{c}" font-weight="700" font-size="19">{t}</text>')
if phone:
    lab(x(low[0])+12,y(low[1])+5,'April to June 2020','#373a3c','start')
    lab(x(49),y(6350),'A yearly wave','#1a62b5','start')
    lab(W-R,y(3800),'Forecast','#b84700','end')
else:
    lab(x(low[0])+16,y(low[1])+4,'A shock: April to June 2020','#373a3c','start')
    lab(x(26),y(6150),'A yearly wave and a slow rise','#1a62b5')
    lab(W-R,y(3900),'Forecast, with its range','#b84700','end')
o.append('</svg>'); open(sys.argv[2],'w').write('\n'.join(o))
