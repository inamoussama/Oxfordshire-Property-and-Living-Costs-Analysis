# Oxfordshire-Property-and-Living-Costs-Analysis

Data sources
In this project, you will prepare data models and analyse data using data collected from different sources. You will develop a software application (or system) which users can use to find information about house prices, broadband speed and council tax charges in different areas of Oxfordshire.
There are multiple districts (or local authorities) in Oxfordshire which include City of Oxford, Cherwell, South Oxfordshire, Vale of White Horse and West Oxfordshire. Each of the district (local authority) has different areas or wards. For example, City of Oxford has different wards such as Barton and Sandhills, Summertown, Headington, Cowley, etc. Similarly, Vale of White Horse district includes wards such as Abingdon Abbey Northcourt, Cumnor, Faringdon, and so on.

You should use datasets that are published on by the UK government, either centrally or through a public body that would be available to a member of the UK public. You can use data from the data sources which are given below.

1)	House prices data

Data from Office of National Statistics (ONS):

“Median price paid by ward, England and Wales, year ending Dec 1995 to year ending Mar 2023” (Excel Sheet 1a – Table 1a) https://www.ons.gov.uk/peoplepopulationandcommunity/housing/datasets/medianpricepaidbywardhpssadataset37

2)	Broadband coverage and speeds data
Data in Excel file is available for download under “Download all data in Excel”. Data about some of the towns/areas of Oxfordshire can be found at the website as well as spreadsheet under ‘Sub-constituency data’ tab (published in July 2024). 
https://commonslibrary.parliament.uk/constituency-data-broadband-coverage-and-speeds/
3)	Council Tax data
As described above, there are multiple districts (or local authorities) in Oxfordshire. But for this coursework you should use data about any ten areas/wards/parish of the Cherwell district council, for example, Bicester, Burford, Adderbury and so on. The data can be found at the Cherwell district council website:
https://www.cherwell.gov.uk/directory/149/council-tax-charges-2025-2026

Tasks
Using the data (collected from data sources), you should produce an appropriate data set and data models that could be used to develop the application. Your data set should include data about house prices, broadband speed and council tax. There is no fix number of records that need to be stored in a SQL database or XML document. But you should store an appropriate number of data records that are sufficient for answering the questions (see below).

In order to implement the application, the following tasks are to be completed.

SQL database:

1.	Once data (about house prices, broadband speed and council tax) is collected and cleaned, it should be normalised to 3NF (3rd Normal Form) and stored in a relational SQL database (e.g., SQLite or MySQL). Explain the steps involved in data normalization. 
2.	Define appropriate keys, data types and relationships between the tables, where needed.


XML data:

3.	Represent the council tax data of ten different towns/areas of the Cherwell district (as described above) in a XML document. The XML document should be well- formed.
(Note: You’re not required to define XML schema for the XML document. Also, you are not required to represent house price data and broadband speed data in XML).

Python program: 
Write a Python program in order to implement the following SQL queries:
4.	For a given area or ward in a particular district (e.g., City of Oxford, Cherwell, etc.) calculate the average price of houses in two years, e.g., average of prices for 2022 and 2023.
Note that each year prices are given as (or divided into) quarters such as Mar 2022, Jun 2022, Sep 2022, Dec 2022. These need to be taken into account when calculating average price for two years.
5.	For a given area of ward in a particular district find an average increase (or decrease) in prices (in percent) between two years, for example, 2020 and 2021.
6.	Considering a particular district in Oxfordshire, find an area or ward which has the lowest house price in a particular (quarter of a) year, for example, Mar 2021 or Dec 2022.
7.	Based on the data source (you use), find a broadband speed (average downland), or (superfast) broadband availability (%), in a particular ward (or a postcode) of a district in Oxfordshire.
8.	Write a query of your choice using the broadband data. The query should retrieve certain data from the database, which you think, can be useful to a user.
9.	Different towns may have different council charges for a particular band of properties. For instance, Barford and Bicester (of Cherwell district) have respectively £1451.42 and £1517.34 council tax charges for Band A properties. Write a query that calculates the difference between council tax charges of same bands but of two different towns of the Cherwell district.
10.	Find a town (in Cherwell district) which has the lowest council tax charges for Band B properties.

Write a Python program in order to read (access) data stored in XML document (as in Task 3 above). The program should perform the following functions.

11.	Calculate an average council tax charge for any of the three bands of properties (A,B,C, etc) of different towns of the Cherwell district. For example, council tax for Band A properties in Banbury is £1,510.57, Bicester is £1,517.34 and Barford is £1,451.42. The program should read data from XML document and then calculate the average council tax.
12.	Find a town (in Cherwell district) which has the highest council tax charges for Band C properties.

Data Visualisation:

Write a Python code for data visualization and carry out a data analysis of the dataset as described below.

13.	From house prices dataset (as described above), choose any of the five areas (or wards) of City of Oxford district (e.g., Cowley, Headington, Summertown, etc.) and five areas (or wards) of Cherwell district (e.g., Barford, Banbury, Bicester, 
etc.) and select house prices data from the past 10 years, for example, Mar 2013 – Mar 2023.
o	Using Python libraries, you should represent the data using two suitable data charts/graphs. Justify the use of such charts/graphs.
o	Carry out data analysis of the charts/graphs by explaining the facts such as price increase/decrease over the years, expensive areas/wards in a district, comparison of prices between towns/wards of two districts.

Report

Report should include the following aspects:
-	Data selection and cleaning
-	The stages (steps) you took to identify (or search), obtain, clean, and use the data sets related to house prices, broadband and council tax charges
-	A justification of the approaches (or methods) used in identifying, obtaining, cleaning, and using the datasets. Data selection and cleaning processes should follow appropriate quality criteria.
-	Security, Legal or ethical issues: A discussion of related security, legal or ethical issues with the proposed application and the data being collected and used.
-	Explanation of SQL database design and normalization of data to 3NF
-	Explanation of XML data representation
-	Data visualization charts/graphs and explanation of data analysis
-	Explanation of steps involved in execution of Python code. 
Marking Scheme
●	Data selection and cleaning 
●	Justification of approaches/methods 
●	Security, Legal or ethical issues 
●	SQL data:
-	Normalisation of data to 3NF 
-	Definition of keys, relationships, and data types 
●	XML data:
-	Data representation in well-formed XML document 
●	Python Program
-	Processing of SQL queries (tasks 4-10) using Python 
-	Processing of XML functions (tasks 11-12) using Python 
-	Data visualization (task 13)  and data analysis 
-	Good design, structure, use of comments, etc. of Python code 
●

