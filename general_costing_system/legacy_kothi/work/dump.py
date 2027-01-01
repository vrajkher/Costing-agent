import openpyxl, sys, os
A='/home/box/agent-data/agents/177c3828-34e4-49e4-a59b-87589c0ce139/attachments/'
files={'workings':A+'d7d8e60c35ab71e672acbd53c664b5ee95568e6682143cfe8e77f9f60cd5802b.xlsx',
'annexure':A+'54d6278a2057ec98d434cb767e257867d4963bc1263bf8dc8363353e18e771bd.xlsx',
'policy':'/tmp/xlsconv/bb7a192c809a35086e4a3e9664f18f19321a1f31cbc22ed26d5549e5d007b98d.xlsx',
'in_tb':A+'6368d40a093846470130adc3a28b42439ba141ad394cca5a97f06c69406ba92f.xlsx',
'in_summary':A+'f8baef97f5f85eacfc406e5e9ad2056ca1d0713d6c4bcd0dae4eb97fbdab4d61.xlsx',
'in_godhra_casting':A+'b0bb751969619097f54f022f7e4c0e24f2f675d4a3033353313fa022d4fc6dc8.xlsx',
'in_godhra':A+'fe3b31cfc5f6cd3ae6b652e711ee4681b48574f3e76deed7dd6413e3d2eef5aa.xlsx',
'in_awakhal':A+'1775de8aa2da7104444cf58fce8db03ed2e5e6cf540f6e202de93db5eb6dceea.xlsx',
'in_noname':A+'105fb468a367aa6640ba33b6c69cfe05d650d507272e342e19c0259180f997be.xlsx',
'in_combined':A+'e5c70d7574ec05a218bfc4b716ec0cb56f3f3597ca955f40f751704af58daaf6.xlsx',
'in_tmt':A+'fb4423dfc44804d8ff1eb2b3c6dc740ac1368920b08079198ca24bd1a4439bd4.xlsx'}
os.makedirs('dumps',exist_ok=True)
for k,p in files.items():
  for mode in ('v','f'):
    wb=openpyxl.load_workbook(p,data_only=(mode=='v'))
    out=[]
    for ws in wb.worksheets:
      out.append(f'===== SHEET {ws.title!r} dims={ws.dimensions} state={ws.sheet_state}')
      for row in ws.iter_rows():
        cells=[f'{c.coordinate}={c.value!r}' for c in row if c.value is not None]
        if cells: out.append(' | '.join(cells))
    open(f'dumps/{k}_{mode}.txt','w').write('\n'.join(out))
  print(k, [(ws.title, ws.max_row, ws.max_column) for ws in wb.worksheets])
