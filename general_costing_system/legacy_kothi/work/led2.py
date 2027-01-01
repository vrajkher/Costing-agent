import openpyxl, datetime
from collections import Counter
A='/home/box/agent-data/agents/177c3828-34e4-49e4-a59b-87589c0ce139/attachments/'
files={'godhra_casting':A+'b0bb751969619097f54f022f7e4c0e24f2f675d4a3033353313fa022d4fc6dc8.xlsx',
'godhra':A+'fe3b31cfc5f6cd3ae6b652e711ee4681b48574f3e76deed7dd6413e3d2eef5aa.xlsx',
'awakhal':A+'1775de8aa2da7104444cf58fce8db03ed2e5e6cf540f6e202de93db5eb6dceea.xlsx',
'noname':A+'105fb468a367aa6640ba33b6c69cfe05d650d507272e342e19c0259180f997be.xlsx',
'combined':A+'e5c70d7574ec05a218bfc4b716ec0cb56f3f3597ca955f40f751704af58daaf6.xlsx'}
T={}
for k,p in files.items():
  wb=openpyxl.load_workbook(p,data_only=True)
  ws=wb.worksheets[0]
  rows=list(ws.iter_rows(values_only=True))
  tx=[r for r in rows[10:] if isinstance(r[0],datetime.datetime)]
  T[k]=tx
  print('##',k)
  for r in tx:
    if r[2]=='Journal' or not r[4] or (isinstance(r[7],(int,float)) and r[7]<0) or (isinstance(r[9],(int,float)) and r[9]!=r[7]):
      print('   ',r[0].date(),r[1],r[2],r[3],'qty',r[4],'val',r[7],'gross',r[8],'salescol',r[9])
def key(r): return (r[0],str(r[3]),r[4],r[7],r[1])
C=Counter(key(r) for r in T['combined'])
for k in ['godhra','awakhal','noname','godhra_casting']:
  K=Counter(key(r) for r in T[k])
  inC=sum((K&C).values()); print(k,'rows',sum(K.values()),'found in combined',inC)
G=Counter(key(r) for r in T['godhra']); G2=Counter(key(r) for r in T['godhra_casting'])
print('godhra vs godhra_casting identical rows', sum((G&G2).values()), len(G), len(G2))
U=Counter(key(r) for r in T['godhra'])+Counter(key(r) for r in T['awakhal'])+Counter(key(r) for r in T['noname'])
print('union rows',sum(U.values()))
extra=C-U; missing=U-C
print('in combined not in union', sum(extra.values())); 
for e in list(extra)[:10]: print('   ',e)
print('in union not in combined', sum(missing.values()))
for e in list(missing)[:15]: print('   ',e)
# voucher numbers overlap between awakhal and noname
va=set((r[2],str(r[3])) for r in T['awakhal']); vn=set((r[2],str(r[3])) for r in T['noname']); vg=set((r[2],str(r[3])) for r in T['godhra'])
print('vch overlap awakhal-noname',len(va&vn),'godhra-noname',len(vg&vn),'godhra-awakhal',len(vg&va))
# parties
for k in ['awakhal','noname']:
  print(k,'parties',Counter(r[1] for r in T[k]).most_common(8))
