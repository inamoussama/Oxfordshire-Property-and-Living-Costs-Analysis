import sqlite3
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np

DB_PATH = 'oxfordshire_project/oxfordshire.db'
conn = sqlite3.connect(DB_PATH)

# Get all quarterly data from Mar 2013 to Mar 2023
query = '''
    SELECT d.district_name, w.ward_name, hp.period, hp.median_price
    FROM HousePrice hp
    JOIN Ward w ON hp.ward_id = w.ward_id
    JOIN District d ON w.district_id = d.district_id
    WHERE hp.period IN (
        'Mar 2013','Jun 2013','Sep 2013','Dec 2013',
        'Mar 2014','Jun 2014','Sep 2014','Dec 2014',
        'Mar 2015','Jun 2015','Sep 2015','Dec 2015',
        'Mar 2016','Jun 2016','Sep 2016','Dec 2016',
        'Mar 2017','Jun 2017','Sep 2017','Dec 2017',
        'Mar 2018','Jun 2018','Sep 2018','Dec 2018',
        'Mar 2019','Jun 2019','Sep 2019','Dec 2019',
        'Mar 2020','Jun 2020','Sep 2020','Dec 2020',
        'Mar 2021','Jun 2021','Sep 2021','Dec 2021',
        'Mar 2022','Jun 2022','Sep 2022','Dec 2022',
        'Mar 2023'
    )
    ORDER BY d.district_name, w.ward_name
'''
df = pd.read_sql_query(query, conn)
conn.close()

# Map period to a sortable date
from datetime import datetime
month_map = {'Mar': 3, 'Jun': 6, 'Sep': 9, 'Dec': 12}
def period_to_date(p):
    parts = p.split()
    return datetime(int(parts[1]), month_map[parts[0]], 1)

df['date'] = df['period'].apply(period_to_date)
df = df.sort_values('date')

oxford_wards = ['Cowley', 'Headington Hill and Northway', 'Summertown', 'Barton and Sandhills', 'Jericho and Osney']
cherwell_wards = ['Bicester East', 'Deddington', 'Kidlington East', 'Banbury Hardwick', 'Adderbury, Bloxham and Bodicote']

oxford_colors = ['#1f77b4','#ff7f0e','#2ca02c','#d62728','#9467bd']
cherwell_colors = ['#8c564b','#e377c2','#7f7f7f','#bcbd22','#17becf']

# ── Chart 1: Line chart – quarterly prices 2013–2023 ─────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(18, 7), sharey=False)
fig.suptitle('Median House Prices in Oxford and Cherwell Wards (Mar 2013 – Mar 2023)',
             fontsize=14, fontweight='bold', y=1.01)

for ax, (district, wards, colors, label) in zip(axes, [
    ('Oxford', oxford_wards, oxford_colors, 'City of Oxford'),
    ('Cherwell', cherwell_wards, cherwell_colors, 'Cherwell District')
]):
    sub = df[df['district_name'] == district]
    for ward, color in zip(wards, colors):
        wdata = sub[sub['ward_name'] == ward].sort_values('date')
        short = ward.split(',')[0].replace(' and ', ' & ')
        ax.plot(wdata['date'], wdata['median_price'] / 1000, label=short, color=color, linewidth=1.8, marker='o', markersize=2)
    ax.set_title(label, fontsize=12, fontweight='bold')
    ax.set_xlabel('Year', fontsize=10)
    ax.set_ylabel('Median Price (£ thousands)', fontsize=10)
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: f'£{x:.0f}k'))
    ax.legend(fontsize=8, loc='upper left')
    ax.grid(True, alpha=0.3)
    ax.tick_params(axis='x', rotation=30)

plt.tight_layout()
plt.savefig('oxfordshire_project/chart1_line.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 1 saved.")

# ── Chart 2: Bar chart – annual avg price per ward (selected years) ───────────
# Calculate annual averages for 2013, 2016, 2019, 2022
selected_years = [2013, 2016, 2019, 2022]
quarters = {yr: [f'{q} {yr}' for q in ['Mar','Jun','Sep','Dec']] for yr in selected_years}

annual_avgs = []
for district, wards in [('Oxford', oxford_wards), ('Cherwell', cherwell_wards)]:
    sub = df[df['district_name'] == district]
    for ward in wards:
        wdata = sub[sub['ward_name'] == ward]
        for yr in selected_years:
            ydata = wdata[wdata['period'].isin(quarters[yr])]
            if len(ydata):
                annual_avgs.append({'district': district, 'ward': ward, 'year': yr,
                                    'avg_price': ydata['median_price'].mean() / 1000})

avg_df = pd.DataFrame(annual_avgs)

fig, axes = plt.subplots(1, 2, figsize=(18, 7))
fig.suptitle('Annual Average Median House Prices: Oxford vs Cherwell Wards\n(Selected Years: 2013, 2016, 2019, 2022)',
             fontsize=13, fontweight='bold')

x = np.arange(len(selected_years))
width = 0.15

for ax, (district, wards, colors, label) in zip(axes, [
    ('Oxford', oxford_wards, oxford_colors, 'City of Oxford'),
    ('Cherwell', cherwell_wards, cherwell_colors, 'Cherwell District')
]):
    sub = avg_df[avg_df['district'] == district]
    for i, (ward, color) in enumerate(zip(wards, colors)):
        wdata = sub[sub['ward'] == ward].set_index('year')
        vals = [wdata.loc[yr, 'avg_price'] if yr in wdata.index else 0 for yr in selected_years]
        short = ward.split(',')[0].replace(' and ', ' & ')
        ax.bar(x + i * width, vals, width, label=short, color=color, alpha=0.85)
    ax.set_title(label, fontsize=12, fontweight='bold')
    ax.set_xlabel('Year', fontsize=10)
    ax.set_ylabel('Average Median Price (£ thousands)', fontsize=10)
    ax.set_xticks(x + width * 2)
    ax.set_xticklabels(selected_years)
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: f'£{x:.0f}k'))
    ax.legend(fontsize=8, loc='upper left')
    ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('oxfordshire_project/chart2_bar.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 2 saved.")
