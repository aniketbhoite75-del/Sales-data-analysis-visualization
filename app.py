import streamlit as st
import pandas as pd
import plotly.express as px
from analysis import load_data, summary
st.set_page_config(page_title="Sales Analytics",page_icon="📊",layout="wide")
st.title("📊 Sales Data Analysis & Visualization")
st.caption("Interactive sales performance dashboard · Sample dataset included")
up=st.sidebar.file_uploader("Upload your sales CSV (optional)",type=["csv"])
df=load_data(up) if up else load_data()
regions=st.sidebar.multiselect("Region",sorted(df.region.unique()),default=sorted(df.region.unique()))
cats=st.sidebar.multiselect("Category",sorted(df.category.unique()),default=sorted(df.category.unique()))
df=df[df.region.isin(regions)&df.category.isin(cats)]
s=summary(df); a,b,c,d=st.columns(4); a.metric("Revenue",f"₹{s['revenue']:,.0f}"); b.metric("Orders",f"{s['orders']:,}"); c.metric("Units sold",f"{s['units']:,}"); d.metric("Average order value",f"₹{s['avg_order_value']:,.0f}")
left,right=st.columns(2)
with left: st.subheader("Monthly revenue"); m=df.groupby("month",as_index=False).sales.sum(); st.plotly_chart(px.line(m,x="month",y="sales",markers=True,title="Revenue trend"),use_container_width=True)
with right: st.subheader("Revenue by category"); cat=df.groupby("category",as_index=False).sales.sum(); st.plotly_chart(px.pie(cat,names="category",values="sales",hole=.45),use_container_width=True)
st.subheader("Top products"); top=df.groupby("product",as_index=False).sales.sum().sort_values("sales",ascending=False); st.plotly_chart(px.bar(top,x="product",y="sales",color="sales"),use_container_width=True)
st.subheader("Regional performance"); reg=df.groupby("region",as_index=False).sales.sum().sort_values("sales",ascending=False); st.dataframe(reg,use_container_width=True,hide_index=True)
st.download_button("Download filtered data",df.to_csv(index=False).encode(),"sales_analysis_export.csv","text/csv")
st.caption("Dataset is synthetic demo data. Replace it with an authorized business dataset for real findings.")
