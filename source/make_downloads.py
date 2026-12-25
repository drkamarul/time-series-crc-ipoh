# Makes the ZIP files in downloads/ from materials/, so they always match the session files.
import os, shutil, zipfile
M, D = 'materials', 'downloads'
shutil.rmtree(D, ignore_errors=True); os.makedirs(D)
folders = sorted(d for d in os.listdir(M) if os.path.isdir(f'{M}/{d}/data'))
def add(z, folder, prefix=''):
    for root, _, files in os.walk(f'{M}/{folder}'):
        for f in sorted(files):
            if f == 'slides.html':
                continue  # large; opened from the site instead
            p = os.path.join(root, f)
            z.write(p, prefix + os.path.relpath(p, M))
for d in folders:
    with zipfile.ZipFile(f'{D}/{d}.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        add(z, d)
with zipfile.ZipFile(f'{D}/ipoh-time-series.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    z.write(f'{M}/check-setup.R', 'time-series/check-setup.R')
    for d in folders:
        add(z, d, 'time-series/')
shutil.copy(f'{M}/check-setup.R', D)
shutil.copy(f'{M}/06-Exponential-Smoothing/data/ed_visits_monthly.csv', D)
shutil.copy(f'{M}/08-time-series-regression/data/respiratory_daily.csv', D)
