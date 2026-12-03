import pandas as pd
from pathlib import Path
import sys
out=Path(__file__).parent
raw=pd.read_excel(sys.argv[1] if len(sys.argv)>1 else 'Consumer_Complaints.xlsx',sheet_name='Data')
assert raw['Complaint ID'].is_unique and not raw.duplicated().any()
raw.isna().sum().rename('Missing_Count').to_csv(out/'missing_values.csv')
d=raw.copy(); d.columns=['Complaint_ID','Submitted_Via','Date_Submitted','Date_Received','State','Product','Sub_Product','Issue','Sub_Issue','Public_Response','Company_Response','Timely_Response']
for c in d.select_dtypes('object'): d[c]=d[c].str.strip()
for c in ['Sub_Product','Sub_Issue','Public_Response']: d[c]=d[c].fillna('Not recorded')
d['Timely_Response']=d['Timely_Response'].fillna('Not recorded')
d['Year']=d.Date_Submitted.dt.year; d['Month']=d.Date_Submitted.dt.to_period('M').dt.to_timestamp(); d['Quarter']=d.Date_Submitted.dt.quarter
d['Forwarding_Days']=(d.Date_Received-d.Date_Submitted).dt.days
assert d.Forwarding_Days.notna().all() and (d.Forwarding_Days>=0).all()
d['Forwarding_Band']=pd.cut(d.Forwarding_Days,[-1,0,1,7,30,float('inf')],labels=['0 days','1 day','2–7 days','8–30 days','31+ days'])
d['Long_Forwarding']=d.Forwarding_Days>30
assert (d.Timely_Response.eq('Not recorded')==d.Company_Response.eq('In progress')).all()
d.to_csv(out/'tableau_complaints.csv',index=False,date_format='%Y-%m-%d')
for c in ['Year','Month','Product','Issue','Sub_Product','Sub_Issue','Company_Response','Public_Response','Timely_Response','Forwarding_Band']:
 d.groupby(c,observed=True).size().rename('Complaints').to_csv(out/f'validation_{c.lower()}.csv')
d.groupby(['Product','Issue']).size().rename('Complaints').to_csv(out/'validation_product_issue.csv')
d.groupby('Product').Forwarding_Days.agg(['count','mean','median','max']).to_csv(out/'validation_forwarding_by_product.csv')
y=d.groupby('Year').size().rename('Complaints').to_frame(); y['YoY_pct']=y.Complaints.pct_change()*100; y.loc[[2018,2023],'YoY_pct']=float('nan'); y.to_csv(out/'validation_yoy.csv')
print(len(d),d.Timely_Response.eq('Yes').sum()/d.Timely_Response.isin(['Yes','No']).sum())
