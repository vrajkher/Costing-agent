import openpyxl, datetime
A='/home/box/agent-data/agents/177c3828-34e4-49e4-a59b-87589c0ce139/attachments/'
files={'godhra_casting':A+'b0bb751969619097f54f022f7e4c0e24f2f675d4a3033353313fa022d4fc6dc8.xlsx',
'godhra':A+'fe3b31cfc5f6cd3ae6b652e711ee4681b48574f3e76deed7dd6413e3d2eef5aa.xlsx',
'awakhal':A+'1775de8aa2da7104444cf58fce8db03ed2e5e6cf540f6e202de93db5eb6dceea.xlsx',
'noname':A+'105fb468a367aa6640ba33b6c69cfe05d650d507272e342e19c0259180f997be.xlsx',
'combined':A+'e5c70d7574ec05a218bfc4b716ec0cb56f3f3597ca955f40f751704af58daaf6.xlsx',
'tmt':A+'fb4423dfc44804d8ff1eb2b3c6dc740ac1368920b08079198ca24bd1a4439bd4.xlsx'}
for k,p in files.items():
  wb=openpyxl.load_workbook(p,data_only=True)
  for ws in wb.worksheets:
    rows=list(ws.iter_rows(values_only=True))
    hdr=None
    for i,r in enumerate(rows):
      if r and 'Date' in [str(x).strip() for x in r if x is not None]: hdr=i;break
    h=[str(x).strip() if x is not None else '' for x in rows[hdr]]
    print('##',k,ws.title,'hdr row',hdr+1,h)
    tx=[r for r in rows[hdr+1:] if isinstance(r[0],datetime.datetime)]
    gt=[(i+1,r) for i,r in enumerate(rows) if r and any(isinstance(x,str) and 'total' in x.lower() for x in r)]
    def s(idx):
      return round(sum((r[idx] or 0) for r in tx if isinstance(r[idx],(int,float))),3)
    print('  tx',len(tx),'qty',s(4),'value',s(7),'gross',s(8),'ledger col',s(9))
    for i,r in gt: print('  total row',i,[x for x in r if x is not None][:12])
    # non-tx rows after header
    other=[(i+1,[x for x in r if x is not None]) for i,r in enumerate(rows[hdr+1:],start=hdr+1) if r and not isinstance(r[0],datetime.datetime) and any(x is not None for x in r)]
    for i,r in other[:12]: print('  other',i,r[:12])
    vt={}
    for r in tx:
      vt.setdefault(r[2],[0,0]); vt[r[2]][0]+=1; vt[r[2]][1]+= (r[4] or 0) if isinstance(r[4],(int,float)) else 0
    print('  voucher types',{a:(b[0],round(b[1],3)) for a,b in vt.items()})
    ds=[r[0] for r in tx]; print('  dates',min(ds).date() if ds else None,max(ds).date() if ds else None)
