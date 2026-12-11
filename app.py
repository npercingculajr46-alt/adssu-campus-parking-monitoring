import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from uuid import uuid4
st.set_page_config(page_title='ADSSU Campus Parking',page_icon='🚗',layout='wide')
base=Path(__file__).parent/'data'
slots=pd.read_csv(base/'slots.csv')
if 'logs' not in st.session_state:
 st.session_state.logs=pd.read_csv(base/'parking.csv',parse_dates=['entry_time','exit_time'])
df=st.session_state.logs
now=pd.Timestamp(datetime.now(ZoneInfo('Asia/Manila')).replace(tzinfo=None))
st.title('ADSSU Campus Parking & Vehicle Monitoring')
st.caption('Bunawan Campus | Prototype • Synthetic data only • Philippine time')
st.warning('Changes are session-only. This prototype is not connected to campus sensors or a persistent database.')
page=st.sidebar.radio('Navigation',['Dashboard','Parking slots','Vehicle entry / exit','Historical records'])
active=df[(df.entry_time<=now)&(df.exit_time.isna() | (df.exit_time>now))]
occupied=set(active.slot_id)
if page=='Dashboard':
 a,b,c,d=st.columns(4);a.metric('Total slots',len(slots));b.metric('Occupied',len(occupied));c.metric('Available',len(slots)-len(occupied));d.metric('Occupancy',f'{len(occupied)/len(slots):.1%}')
 st.subheader('Historical analytics'); dates=df.entry_time.dt.date
 lo,hi=dates.min(),dates.max(); period=st.date_input('Entry date range',(lo,hi),min_value=lo,max_value=hi)
 hist=df[dates.between(*period)] if len(period)==2 else df
 st.bar_chart(hist.vehicle_type.value_counts());st.line_chart(hist.groupby(hist.entry_time.dt.date).size().rename('Daily arrivals'))
 st.bar_chart(hist.groupby(hist.entry_time.dt.hour).size().rename('Arrivals by hour'))
 st.caption('Arrival charts are historical counts, not simultaneous occupancy.')
 st.metric('Average completed parking duration (minutes)',f'{(hist.exit_time-hist.entry_time).dt.total_seconds().div(60).mean():.1f}')
elif page=='Parking slots':
 zone=st.selectbox('Zone',['All']+sorted(slots.zone.unique().tolist())); view=slots if zone=='All' else slots[slots.zone==zone]
 for i in range(0,len(view),5):
  cols=st.columns(5)
  for col,(_,s) in zip(cols,view.iloc[i:i+5].iterrows()):
   col.markdown(f"{'🔴' if s.slot_id in occupied else '🟢'} **{s.slot_id}**  \n{s.slot_type}")
 st.caption('Red = occupied; green = available.')
elif page=='Vehicle entry / exit':
 st.subheader('Record vehicle entry')
 t=st.selectbox('Vehicle type',['Motorcycle','Car','Other']); available=slots[(slots.slot_type==t)&~slots.slot_id.isin(occupied)]
 with st.form('entry'):
  v=st.text_input('Anonymized vehicle ID'); cat=st.selectbox('Owner category',['Student','Faculty','Staff','Visitor']); slot=st.selectbox('Available slot',available.slot_id.tolist()); submit=st.form_submit_button('Record entry',disabled=available.empty)
 if submit:
  if not v.strip() or v.strip() in active.vehicle_id.values: st.error('Enter a nonempty vehicle ID that is not already parked.')
  else:
   row=dict(record_id='LOG-'+uuid4().hex[:12],vehicle_id=v.strip(),vehicle_type=t,owner_category=cat,slot_id=slot,zone=available.set_index('slot_id').loc[slot,'zone'],entry_time=now,exit_time=pd.NaT)
   st.session_state.logs=pd.concat([df,pd.DataFrame([row])],ignore_index=True);st.rerun()
 st.subheader('Record vehicle exit')
 openlogs=active[active.exit_time.isna()]; rid=st.selectbox('Active session',openlogs.record_id.tolist(),format_func=lambda x: x+' — '+str(openlogs.set_index('record_id').loc[x,'vehicle_id']))
 if st.button('Record exit',disabled=openlogs.empty):
  st.session_state.logs.loc[df.record_id==rid,'exit_time']=now;st.rerun()
 st.dataframe(active,hide_index=True)
else:
 zone=st.selectbox('Zone filter',['All']+sorted(slots.zone.unique().tolist())); view=df.copy() if zone=='All' else df[df.zone==zone].copy();view['duration_minutes']=(view.exit_time-view.entry_time).dt.total_seconds()/60
 st.dataframe(view,hide_index=True);st.download_button('Export CSV',view.to_csv(index=False),'parking_export.csv','text/csv')
