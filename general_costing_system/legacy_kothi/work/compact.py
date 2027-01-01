import openpyxl, os
A='/home/box/agent-data/agents/177c3828-34e4-49e4-a59b-87589c0ce139/attachments/'
files={'workings':A+'d7d8e60c35ab71e672acbd53c664b5ee95568e6682143cfe8e77f9f60cd5802b.xlsx',
'annexure':A+'54d6278a2057ec98d434cb767e257867d4963bc1263bf8dc8363353e18e771bd.xlsx',
'policy':'/tmp/xlsconv/bb7a192c809a35086e4a3e9664f18f19321a1f31cbc22ed26d5549e5d007b98d.xlsx',
'in_tb':A+'6368d40a093846470130adc3a28b42439ba141ad394cca5a97f06c69406ba92f.xlsx',
'in_summary':A+'f8baef97f5f85eacfc406e5e9ad2056ca1d0713d6c4bcd0dae4eb97fbdab4d61.xlsx'}
os.makedirs('compact',exist_ok=True)
def fmt(v):
  if isinstance(v,float): return f'{v:.4f}'.rstrip('0').rstrip('.')
  return str(v).replace('\n',' ')
for k,p in files.items():
  wv=openpyxl.load_workbook(p,data_only=True); wf=openpyxl.load_workbook(p)
  for i,(sv,sf) in enumerate(zip(wv.worksheets,wf.worksheets)):
    out=[f'===== {k} / {sv.title} state={sv.sheet_state}']
    for row in sv.iter_rows():
      cells=[]
      for c in row:
        if c.value is None: continue
        f=sf[c.coordinate].value
        s=f'{c.coordinate}={fmt(c.value)}'
        if isinstance(f,str) and f.startswith('='): s+=f' [{f}]'
        cells.append(s)
      if cells: out.append(' | '.join(cells))
    name=f'compact/{k}_{i:02d}_'+''.join(ch if ch.isalnum() else '_' for ch in sv.title)+'.txt'
    open(name,'w').write('\n'.join(out))
