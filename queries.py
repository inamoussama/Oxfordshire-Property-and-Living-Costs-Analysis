"""
Oxfordshire Housing, Broadband & Council Tax Query System
Tasks 4-12: SQL queries and XML processing
"""
import sqlite3
import xml.etree.ElementTree as ET
from collections import defaultdict

DB_PATH = 'oxfordshire_project/oxfordshire.db'
XML_PATH = 'oxfordshire_project/cherwell_council_tax.xml'

def get_conn():
    return sqlite3.connect(DB_PATH)

#  Task 4: Average house price for a ward across two years 
def average_price_two_years(ward_name, district_name, year1, year2):
    """Calculate average median price for a ward over two given years."""
    conn = get_conn()
    query = '''
        SELECT AVG(hp.median_price)
        FROM HousePrice hp
        JOIN Ward w ON hp.ward_id = w.ward_id
        JOIN District d ON w.district_id = d.district_id
        WHERE w.ward_name = ?
          AND d.district_name = ?
          AND (
               hp.period LIKE ? OR hp.period LIKE ?
               OR hp.period LIKE ? OR hp.period LIKE ?
               OR hp.period LIKE ? OR hp.period LIKE ?
               OR hp.period LIKE ? OR hp.period LIKE ?
          )
    '''
    # Build LIKE patterns for all four quarters of each year
    params = [ward_name, district_name]
    for y in [year1, year2]:
        for q in ['Mar', 'Jun', 'Sep', 'Dec']:
            params.append(f'{q} {y}')
    result = conn.execute(query, params).fetchone()[0]
    conn.close()
    return round(result, 2) if result else None

#  Task 5: Average % change in price between two years 
def average_pct_change(ward_name, district_name, year1, year2):
    """Average percentage increase/decrease between year1 and year2."""
    conn = get_conn()
    def year_avg(year):
        quarters = [f'{q} {year}' for q in ['Mar','Jun','Sep','Dec']]
        placeholders = ','.join('?' * 4)
        q = f'''SELECT AVG(hp.median_price)
                FROM HousePrice hp
                JOIN Ward w ON hp.ward_id = w.ward_id
                JOIN District d ON w.district_id = d.district_id
                WHERE w.ward_name = ? AND d.district_name = ?
                  AND hp.period IN ({placeholders})'''
        return conn.execute(q, [ward_name, district_name] + quarters).fetchone()[0]
    
    avg1 = year_avg(year1)
    avg2 = year_avg(year2)
    conn.close()
    if avg1 and avg2:
        return round((avg2 - avg1) / avg1 * 100, 2)
    return None

#  Task 6: Ward with lowest house price in a given quarter 
def lowest_price_ward(district_name, period):
    """Find the ward with the lowest median price in a given district and quarter."""
    conn = get_conn()
    query = '''
        SELECT w.ward_name, hp.median_price
        FROM HousePrice hp
        JOIN Ward w ON hp.ward_id = w.ward_id
        JOIN District d ON w.district_id = d.district_id
        WHERE d.district_name = ? AND hp.period = ?
        ORDER BY hp.median_price ASC
        LIMIT 1
    '''
    result = conn.execute(query, [district_name, period]).fetchone()
    conn.close()
    return result

#  Task 7: Broadband speed for a given area
def broadband_info(area_name):
    """Get broadband speeds and availability for a given area."""
    conn = get_conn()
    result = conn.execute('''
        SELECT area_name, district_name, avg_download_mbps,
               superfast_availability_pct, full_fibre_availability_pct
        FROM BroadbandSpeed WHERE area_name = ?
    ''', [area_name]).fetchone()
    conn.close()
    return result

# ── Task 8: Top areas by full fibre availability (user-chosen query) 
def top_areas_full_fibre():
    """Find areas ranked by full fibre broadband availability (useful for buyers)."""
    conn = get_conn()
    results = conn.execute('''
        SELECT area_name, district_name, full_fibre_availability_pct, avg_download_mbps
        FROM BroadbandSpeed
        ORDER BY full_fibre_availability_pct DESC
    ''').fetchall()
    conn.close()
    return results

#  Task 9: Council tax difference between two towns for a band 
def council_tax_difference(town1, town2, band):
    """Calculate difference in council tax between two towns for a given band."""
    conn = get_conn()
    def get_charge(town):
        return conn.execute(
            'SELECT annual_charge FROM CouncilTax WHERE town=? AND band=?', [town, band]
        ).fetchone()
    r1 = get_charge(town1)
    r2 = get_charge(town2)
    conn.close()
    if r1 and r2:
        return round(abs(r1[0] - r2[0]), 2)
    return None

#  Task 10: Town with lowest Band B council tax 
def lowest_band_b():
    """Find Cherwell town with lowest Band B council tax."""
    conn = get_conn()
    result = conn.execute('''
        SELECT town, annual_charge FROM CouncilTax
        WHERE district='Cherwell' AND band='B'
        ORDER BY annual_charge ASC LIMIT 1
    ''').fetchone()
    conn.close()
    return result

#  Task 11: XML — Average council tax for a band across towns 
def xml_average_council_tax(band):
    """Read XML and calculate average council tax for a given band."""
    tree = ET.parse(XML_PATH)
    root = tree.getroot()
    charges = []
    towns_used = []
    for town in root.findall('Town'):
        town_name = town.get('name')
        for b in town.find('CouncilTaxCharges').findall('Band'):
            if b.get('letter') == band:
                charges.append(float(b.text))
                towns_used.append(town_name)
    avg = round(sum(charges) / len(charges), 2) if charges else None
    return avg, towns_used

# Task 12: XML — Town with highest Band C council tax 
def xml_highest_band_c():
    """Read XML and find town with highest Band C council tax."""
    tree = ET.parse(XML_PATH)
    root = tree.getroot()
    best_town, best_charge = None, 0
    for town in root.findall('Town'):
        name = town.get('name')
        for b in town.find('CouncilTaxCharges').findall('Band'):
            if b.get('letter') == 'C':
                charge = float(b.text)
                if charge > best_charge:
                    best_charge = charge
                    best_town = name
    return best_town, best_charge


#  Run all queries and print results
if __name__ == '__main__':
    print("=" * 60)
    print("OXFORDSHIRE HOUSE PRICE, BROADBAND & COUNCIL TAX SYSTEM")
    print("=" * 60)

    print("\n[Task 4] Average house price for Cowley (Oxford), 2022 & 2023:")
    avg = average_price_two_years('Cowley', 'Oxford', 2022, 2023)
    print(f"  Average: £{avg:,.2f}")

    print("\n[Task 5] Avg % price change in Summertown (Oxford) 2020→2021:")
    pct = average_pct_change('Summertown', 'Oxford', 2020, 2021)
    print(f"  Change: {pct}%")

    print("\n[Task 6] Lowest priced ward in Cherwell, Mar 2021:")
    result = lowest_price_ward('Cherwell', 'Mar 2021')
    if result:
        print(f"  {result[0]}: £{result[1]:,}")

    print("\n[Task 7] Broadband info for Oxford East:")
    info = broadband_info('Oxford East')
    if info:
        print(f"  Area: {info[0]}, District: {info[1]}")
        print(f"  Avg download: {info[2]} Mbps")
        print(f"  Superfast availability: {info[3]}%")
        print(f"  Full fibre availability: {info[4]}%")

    print("\n[Task 8] Areas ranked by full fibre broadband availability:")
    for row in top_areas_full_fibre():
        print(f"  {row[0]} ({row[1]}): {row[2]}% full fibre, {row[3]} Mbps avg")

    print("\n[Task 9] Council tax diff between Bicester and Banbury, Band A:")
    diff = council_tax_difference('Bicester', 'Banbury', 'A')
    print(f"  Difference: £{diff:.2f}")

    print("\n[Task 10] Cherwell town with lowest Band B council tax:")
    result = lowest_band_b()
    print(f"  {result[0]}: £{result[1]:,.2f}")

    print("\n[Task 11] XML - Average council tax for Band A across Cherwell towns:")
    avg, towns = xml_average_council_tax('A')
    print(f"  Towns: {', '.join(towns)}")
    print(f"  Average Band A: £{avg:,.2f}")

    print("\n[Task 12] XML - Cherwell town with highest Band C council tax:")
    town, charge = xml_highest_band_c()
    print(f"  {town}: £{charge:,.2f}")
