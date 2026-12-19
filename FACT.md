# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/house-price-earnings-ratio.csv')))
g=lambda c,y,k='median_ratio': next(x[k] for x in r if x['area_code']==c and x['year']==y)
for c in ('E92000001','E12000007','W92000004','E12000001'): print(c, g(c,'2002'), g(c,'2021'), g(c,'2025'))
print(g('E92000001','2025','median_price'), g('E92000001','2025','median_earnings'))
la=sorted((float(x['median_ratio']), x['area_name']) for x in r if x['level']=='local authority' and x['year']=='2025' and x['median_ratio'])
print(la[:2], la[-2:], sum(v>10 for v,_ in la), len({x['area_code'] for x in r if x['level']=='local authority'}), len(r))
PY
```

Expected: England 5.11 (2002), 9.06 (2021, peak), 7.64 (2025), £300,000 / £39,243; London 6.90, 13.58, 11.35; Wales 5.86 (2025); North East 4.94 (2025). LAs 2025: Hyndburn 3.86, Burnley 3.91 lowest; Westminster 16.44, Kensington and Chelsea 21.87 highest; 54 above 10. 318 LAs, 7,920 rows.
