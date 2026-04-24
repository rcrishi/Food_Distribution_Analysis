#!/usr/bin/env python
# coding: utf-8

# In[16]:


import pandas as pd
fruit_prices = pd.read_csv('Fruit-Prices-2022.csv')
veg_prices = pd.read_csv('Vegetable-Prices-2022.csv')
ppi_hist_cast = pd.read_csv('PPIHistoricalForecast.csv')
ppi_cast = pd.read_csv('PPIForecast.csv')
cpi_hist = pd.read_csv('historicalcpi.csv')
ppi_hist = pd.read_csv('historicalppi.csv')
ppi_hist.head()


# In[22]:


cpi_hist.head()
cpi_hist['Consumer Price Index item'].unique()


# In[29]:


import matplotlib.pyplot as plt
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Define categories
selected_items = ['Meats, poultry, and fish', 'Fresh fruits and vegetables', 'Dairy products']

# Common color
line_color = '#DD6031'

# 1–3: Individual categories
for item in selected_items:
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item]

    plt.figure(figsize=(9, 6))
    plt.plot(data['Year'], data['Percent change'], color=line_color, linewidth=2)

    plt.title(f'CPI Percent Change Over Time: {item}', fontsize=14)
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Percent Change (%)', fontsize=12)
    plt.grid(alpha=0.3, linestyle='--')
    plt.tight_layout()

    # Save to Desktop with transparent background
    filename = f"{item.replace(',', '').replace(' ', '_').lower()}_line.png"
    plt.savefig(os.path.join(desktop_path, filename), transparent=True, dpi=300)
    plt.close()

# 4: Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]

plt.figure(figsize=(9, 6))
for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    plt.plot(data['Year'], data['Percent change'], label=item, color=line_color, linewidth=2)

plt.title('CPI Percent Change Over Time: Processed Food Categories', fontsize=14)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Percent Change (%)', fontsize=12)
plt.grid(alpha=0.3, linestyle='--')
plt.legend(title='Category')
plt.tight_layout()

plt.savefig(os.path.join(desktop_path, "processed_food_line.png"), transparent=True, dpi=300)
plt.close()

print("✅ 4 transparent line charts saved to Desktop:")
print("   1. meats_poultry_and_fish_line.png")
print("   2. fresh_fruits_and_vegetables_line.png")
print("   3. dairy_products_line.png")
print("   4. processed_food_line.png")


# In[31]:


cpi_hist['Consumer Price Index item'].unique()


# In[32]:


import matplotlib.pyplot as plt
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Define categories
selected_items = ['Meats, poultry, and fish', 'Fresh fruits and vegetables', 'Dairy products']

# Colors
line_color = '#DD6031'   # orange line
text_color = '#311E10'   # dark brown text

# Apply consistent style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),   # fully transparent figure background
    'axes.facecolor': (1, 1, 1, 0)      # fully transparent plot area
})

# 1–3: Individual categories
for item in selected_items:
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item]

    plt.figure(figsize=(9, 6))
    plt.plot(data['Year'], data['Percent change'], color=line_color, linewidth=2)

    plt.title(f'CPI Percent Change Over Time: {item}', fontsize=14, color=text_color)
    plt.xlabel('Year', fontsize=12, color=text_color)
    plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
    plt.grid(alpha=0.3, linestyle='--', color=text_color)
    plt.tight_layout()

    # Save to Desktop
    filename = f"{item.replace(',', '').replace(' ', '_').lower()}_line.png"
    plt.savefig(os.path.join(desktop_path, filename), transparent=True, dpi=300)
    plt.close()

# 4: Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]

plt.figure(figsize=(9, 6))
for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    plt.plot(data['Year'], data['Percent change'], label=item, color=line_color, linewidth=2)

plt.title('CPI Percent Change Over Time: Processed Food Categories', fontsize=14, color=text_color)
plt.xlabel('Year', fontsize=12, color=text_color)
plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.legend(title='Category', facecolor='none', edgecolor=text_color, labelcolor=text_color)
plt.tight_layout()

plt.savefig(os.path.join(desktop_path, "processed_food_line.png"), transparent=True, dpi=300)
plt.close()

print("✅ 4 fully transparent line charts saved to Desktop with custom colors:")
print("   1. meats_poultry_and_fish_line.png")
print("   2. fresh_fruits_and_vegetables_line.png")
print("   3. dairy_products_line.png")
print("   4. processed_food_line.png")


# In[34]:


import matplotlib.pyplot as plt
import numpy as np
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Categories
selected_items = ['Meats, poultry, and fish', 'Fresh fruits and vegetables', 'Dairy products']

# Colors
line_color = '#311E10'  # dark brown line
text_color = '#DD6031'  # orange for text, axes, grid

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),   # fully transparent figure
    'axes.facecolor': (1, 1, 1, 0)      # transparent plot area
})

# Function to add trend line using NumPy
def add_trend_line(x, y):
    coef = np.polyfit(x, y, 1)  # degree 1 = linear
    trend = np.polyval(coef, x)
    plt.plot(x, trend, '--', color=text_color, alpha=0.6)

# Function to add event lines
def add_events():
    events = {2008: 'Financial Crisis', 2020: 'COVID-19'}
    for year, label in events.items():
        plt.axvline(year, color=text_color, linestyle=':', alpha=0.7)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=text_color, fontsize=10, verticalalignment='top')

# 1–3: Individual categories
for item in selected_items:
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values

    plt.figure(figsize=(9, 6))
    plt.plot(x, y, color=line_color, linewidth=2, label=item)
    add_trend_line(x, y)
    add_events()

    plt.title(f'CPI Percent Change Over Time: {item}', fontsize=14, color=text_color)
    plt.xlabel('Year', fontsize=12, color=text_color)
    plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
    plt.grid(alpha=0.3, linestyle='--', color=text_color)
    plt.tight_layout()

    filename = f"{item.replace(',', '').replace(' ', '_').lower()}_line_events.png"
    plt.savefig(os.path.join(desktop_path, filename), transparent=True, dpi=300)
    plt.close()

# 4: Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]
plt.figure(figsize=(9, 6))
for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values
    plt.plot(x, y, color=line_color, linewidth=2, label=item)
    add_trend_line(x, y)

add_events()
plt.title('CPI Percent Change Over Time: Processed Food Categories', fontsize=14, color=text_color)
plt.xlabel('Year', fontsize=12, color=text_color)
plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.legend(title='Category', facecolor='none', edgecolor=text_color, labelcolor=text_color)
plt.tight_layout()

plt.savefig(os.path.join(desktop_path, "processed_food_line_events.png"), transparent=True, dpi=300)
plt.close()

print("✅ 4 line charts with trend lines and event labels saved to Desktop (using NumPy for trend lines).")


# In[35]:


import matplotlib.pyplot as plt
import numpy as np
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Categories
selected_items = ['Meats, poultry, and fish', 'Fresh fruits and vegetables', 'Dairy products']

# Colors
line_color = '#D9DD92'     # soft yellow-green for main line
trend_color = '#DD6031'    # orange for trend line
text_color = '#ECE4B7'     # light cream for labels, ticks, titles, axes

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),   # fully transparent figure
    'axes.facecolor': (1, 1, 1, 0)      # transparent plot area
})

# Function to add trend line using NumPy
def add_trend_line(x, y):
    coef = np.polyfit(x, y, 1)
    trend = np.polyval(coef, x)
    plt.plot(x, trend, '--', color=trend_color, alpha=0.8)

# Function to add event lines
def add_events():
    events = {2008: 'Financial Crisis', 2020: 'COVID-19'}
    for year, label in events.items():
        plt.axvline(year, color=text_color, linestyle=':', alpha=0.7)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=text_color, fontsize=10, verticalalignment='top')

# 1–3: Individual categories
for item in selected_items:
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values

    plt.figure(figsize=(9, 6))
    plt.plot(x, y, color=line_color, linewidth=2, label=item)
    add_trend_line(x, y)
    add_events()

    plt.title(f'CPI Percent Change Over Time: {item}', fontsize=14, color=text_color)
    plt.xlabel('Year', fontsize=12, color=text_color)
    plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
    plt.grid(alpha=0.3, linestyle='--', color=text_color)
    plt.tight_layout()

    filename = f"{item.replace(',', '').replace(' ', '_').lower()}_line_final.png"
    plt.savefig(os.path.join(desktop_path, filename), transparent=True, dpi=300)
    plt.close()

# 4: Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]
plt.figure(figsize=(9, 6))
for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values
    plt.plot(x, y, color=line_color, linewidth=2, label=item)
    add_trend_line(x, y)

add_events()
plt.title('CPI Percent Change Over Time: Processed Food Categories', fontsize=14, color=text_color)
plt.xlabel('Year', fontsize=12, color=text_color)
plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.legend(title='Category', facecolor='none', edgecolor=text_color, labelcolor=text_color)
plt.tight_layout()

plt.savefig(os.path.join(desktop_path, "processed_food_line_final.png"), transparent=True, dpi=300)
plt.close()

print("✅ 4 final line charts saved to Desktop with trend lines and event markers.")


# In[36]:


import matplotlib.pyplot as plt
import numpy as np
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Categories
selected_items = ['Meats, poultry, and fish', 'Fresh fruits and vegetables', 'Dairy products']

# Colors
data_line_color = '#DD6031'   # Actual data line
trend_line_color = '#D9DD92'  # Linear trend line
event_color = '#DD6031'       # Financial crisis / COVID event lines
text_color = '#ECE4B7'        # Labels, axes, ticks, legend, title

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),  # fully transparent figure
    'axes.facecolor': (1, 1, 1, 0)     # transparent plot area
})

# Function to add linear trend line for data
def add_data_trend(x, y):
    coef = np.polyfit(x, y, 1)
    trend = np.polyval(coef, x)
    plt.plot(x, trend, '--', color=trend_line_color, alpha=0.8, linewidth=2)

# Function to add financial crisis / COVID events
def add_events():
    events = {2008: 'Financial Crisis', 2020: 'COVID-19'}
    for year, label in events.items():
        plt.axvline(year, color=event_color, linestyle=':', alpha=0.8, linewidth=2)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=text_color, fontsize=10, verticalalignment='top')

# 1–3: Individual categories
for item in selected_items:
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values

    plt.figure(figsize=(9, 6))
    plt.plot(x, y, color=data_line_color, linewidth=2, label=item)  # actual data
    add_data_trend(x, y)
    add_events()

    plt.title(f'CPI Percent Change Over Time: {item}', fontsize=14, color=text_color)
    plt.xlabel('Year', fontsize=12, color=text_color)
    plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
    plt.grid(alpha=0.3, linestyle='--', color=text_color)
    plt.tight_layout()

    filename = f"{item.replace(',', '').replace(' ', '_').lower()}_line_final_colors.png"
    plt.savefig(os.path.join(desktop_path, filename), transparent=True, dpi=300)
    plt.close()

# 4: Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]
plt.figure(figsize=(9, 6))
for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values
    plt.plot(x, y, color=data_line_color, linewidth=2, label=item)  # actual data
    add_data_trend(x, y)

add_events()
plt.title('CPI Percent Change Over Time: Processed Food Categories', fontsize=14, color=text_color)
plt.xlabel('Year', fontsize=12, color=text_color)
plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.legend(title='Category', facecolor='none', edgecolor=text_color, labelcolor=text_color)
plt.tight_layout()

plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()

print("✅ 4 final line charts saved to Desktop with updated color scheme.")


# In[37]:


import matplotlib.pyplot as plt
import numpy as np
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Categories
selected_items = ['Meats, poultry, and fish', 'Fresh fruits and vegetables', 'Dairy products']

# Colors
data_line_color = '#ECE4B7'     # Actual data line (same as labels)
trend_line_color = '#D9DD92'    # Linear trend line
event_color = '#DD6031'         # Financial crisis / COVID event lines
text_color = '#ECE4B7'          # Labels, axes, ticks, legend, title

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),  # fully transparent figure
    'axes.facecolor': (1, 1, 1, 0)     # transparent plot area
})

# Function to add linear trend line for data
def add_data_trend(x, y):
    coef = np.polyfit(x, y, 1)
    trend = np.polyval(coef, x)
    plt.plot(x, trend, '--', color=trend_line_color, alpha=0.8, linewidth=2)

# Function to add financial crisis / COVID events
def add_events():
    events = {2008: 'Financial Crisis', 2020: 'COVID-19'}
    for year, label in events.items():
        plt.axvline(year, color=event_color, linestyle=':', alpha=0.8, linewidth=2)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=text_color, fontsize=10, verticalalignment='top')

# 1–3: Individual categories
for item in selected_items:
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values

    plt.figure(figsize=(9, 6))
    plt.plot(x, y, color=data_line_color, linewidth=2, label=item)  # actual data line
    add_data_trend(x, y)
    add_events()

    plt.title(f'CPI Percent Change Over Time: {item}', fontsize=14, color=text_color)
    plt.xlabel('Year', fontsize=12, color=text_color)
    plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
    plt.grid(alpha=0.3, linestyle='--', color=text_color)
    plt.tight_layout()

    filename = f"{item.replace(',', '').replace(' ', '_').lower()}_line_final_colors.png"
    plt.savefig(os.path.join(desktop_path, filename), transparent=True, dpi=300)
    plt.close()

# 4: Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]
plt.figure(figsize=(9, 6))
for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values
    plt.plot(x, y, color=data_line_color, linewidth=2, label=item)  # actual data line
    add_data_trend(x, y)

add_events()
plt.title('CPI Percent Change Over Time: Processed Food Categories', fontsize=14, color=text_color)
plt.xlabel('Year', fontsize=12, color=text_color)
plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.legend(title='Category', facecolor='none', edgecolor=text_color, labelcolor=text_color)
plt.tight_layout()

plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()

print("✅ 4 final line charts saved to Desktop with actual data lines matching label color.")


# In[38]:


import matplotlib.pyplot as plt
import numpy as np
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Categories
selected_items = ['Meats, poultry, and fish', 'Fresh fruits and vegetables', 'Dairy products']

# Colors
data_line_color = '#ECE4B7'     # Actual data line
trend_line_color = '#D9DD92'    # Linear trend line
event_line_color = '#DD6031'    # Event vertical lines
event_label_color = '#DD6031'   # Event label text
text_color = '#ECE4B7'          # Axes, ticks, titles

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),  # fully transparent figure
    'axes.facecolor': (1, 1, 1, 0)     # transparent plot area
})

# Function to add linear trend line for data
def add_data_trend(x, y):
    coef = np.polyfit(x, y, 1)
    trend = np.polyval(coef, x)
    plt.plot(x, trend, '--', color=trend_line_color, alpha=0.8, linewidth=2)

# Function to add financial crisis / COVID events
def add_events():
    events = {2008: 'Financial Crisis', 2020: 'COVID-19'}
    for year, label in events.items():
        plt.axvline(year, color=event_line_color, linestyle=':', alpha=0.8, linewidth=2)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=event_label_color, fontsize=10, verticalalignment='top')

# 1–3: Individual categories
for item in selected_items:
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values

    plt.figure(figsize=(9, 6))
    plt.plot(x, y, color=data_line_color, linewidth=2)  # actual data line
    add_data_trend(x, y)
    add_events()

    plt.title(f'CPI Percent Change Over Time: {item}', fontsize=14, color=text_color)
    plt.xlabel('Year', fontsize=12, color=text_color)
    plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
    plt.grid(alpha=0.3, linestyle='--', color=text_color)
    plt.tight_layout()

    filename = f"{item.replace(',', '').replace(' ', '_').lower()}_line_final_colors.png"
    plt.savefig(os.path.join(desktop_path, filename), transparent=True, dpi=300)
    plt.close()

# 4: Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]
plt.figure(figsize=(9, 6))
for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values
    plt.plot(x, y, color=data_line_color, linewidth=2)  # actual data line
    add_data_trend(x, y)

add_events()
plt.title('CPI Percent Change Over Time: Processed Food Categories', fontsize=14, color=text_color)
plt.xlabel('Year', fontsize=12, color=text_color)
plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.tight_layout()

plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()

print("✅ 4 final line charts saved to Desktop with event labels in DD6031 and legend removed.")


# In[39]:


import matplotlib.pyplot as plt
import numpy as np
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Categories
selected_items = ['Meats, poultry, and fish', 'Fresh fruits and vegetables', 'Dairy products']

# Colors
data_line_color = '#ECE4B7'     # Actual data line
trend_line_color = '#DD6031'    # Linear trend line of data
event_line_color = '#DD6031'    # Event vertical lines
event_label_color = '#DD6031'   # Event label text
text_color = '#ECE4B7'          # Axes, ticks, titles, labels

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),  # fully transparent figure
    'axes.facecolor': (1, 1, 1, 0)     # transparent plot area
})

# Function to add linear trend line for data
def add_data_trend(x, y):
    coef = np.polyfit(x, y, 1)
    trend = np.polyval(coef, x)
    plt.plot(x, trend, '--', color=trend_line_color, alpha=0.8, linewidth=2)

# Function to add financial crisis / COVID events
def add_events():
    events = {2008: 'Financial Crisis', 2020: 'COVID-19'}
    for year, label in events.items():
        plt.axvline(year, color=event_line_color, linestyle=':', alpha=0.8, linewidth=2)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=event_label_color, fontsize=10, verticalalignment='top')

# 1–3: Individual categories
for item in selected_items:
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values

    plt.figure(figsize=(9, 6))
    plt.plot(x, y, color=data_line_color, linewidth=2)  # actual data line
    add_data_trend(x, y)                                # linear trend line
    add_events()                                        # event lines and labels

    plt.title(f'CPI Percent Change Over Time: {item}', fontsize=14, color=text_color)
    plt.xlabel('Year', fontsize=12, color=text_color)
    plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
    plt.grid(alpha=0.3, linestyle='--', color=text_color)
    plt.tight_layout()

    filename = f"{item.replace(',', '').replace(' ', '_').lower()}_line_final_colors.png"
    plt.savefig(os.path.join(desktop_path, filename), transparent=True, dpi=300)
    plt.close()

# 4: Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]
plt.figure(figsize=(9, 6))
for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values
    plt.plot(x, y, color=data_line_color, linewidth=2)  # actual data line
    add_data_trend(x, y)                                # linear trend line

add_events()
plt.title('CPI Percent Change Over Time: Processed Food Categories', fontsize=14, color=text_color)
plt.xlabel('Year', fontsize=12, color=text_color)
plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.tight_layout()

plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()

print("✅ 4 final line charts saved with: actual data (#ECE4B7), linear trend (#DD6031), event lines & labels (#DD6031), labels & axes (#ECE4B7)")


# In[40]:


processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]
plt.figure(figsize=(9, 6))

for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values
    plt.plot(x, y, color=data_line_color, linewidth=2)  # actual data line
    add_data_trend(x, y)                                # linear trend line per category

add_events()
plt.title('CPI Percent Change Over Time: Processed Food Categories', fontsize=14, color=text_color)
plt.xlabel('Year', fontsize=12, color=text_color)
plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.tight_layout()

plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()


# In[42]:


import matplotlib.pyplot as plt
import numpy as np
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Categories
selected_items = ['Meats, poultry, and fish', 'Fresh fruits and vegetables', 'Dairy products']

# Colors
data_line_color = '#ECE4B7'     # Actual data line
trend_line_color = '#DD6031'    # Linear trend line of data
event_line_color = '#DD6031'    # Event vertical lines
event_label_color = '#DD6031'   # Event label text
text_color = '#ECE4B7'          # Axes, ticks, titles, labels

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),  # fully transparent figure
    'axes.facecolor': (1, 1, 1, 0)     # transparent plot area
})

# Function to add linear trend line for data
def add_data_trend(x, y):
    coef = np.polyfit(x, y, 1)
    trend = np.polyval(coef, x)
    plt.plot(x, trend, '--', color=trend_line_color, alpha=0.8, linewidth=2)

# Function to add financial crisis / COVID events
def add_events():
    events = {2008: 'Financial Crisis', 2020: 'COVID-19'}
    for year, label in events.items():
        plt.axvline(year, color=event_line_color, linestyle=':', alpha=0.8, linewidth=2)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=event_label_color, fontsize=10, verticalalignment='top')

# 1–3: Individual categories
for item in selected_items:
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values

    plt.figure(figsize=(9, 6))
    plt.plot(x, y, color=data_line_color, linewidth=2)  # actual data line
    add_data_trend(x, y)                                # linear trend line
    add_events()                                        # event lines and labels

    plt.title(f'CPI Percent Change Over Time: {item}', fontsize=14, color=text_color)
    plt.xlabel('Year', fontsize=12, color=text_color)
    plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
    plt.grid(alpha=0.3, linestyle='--', color=text_color)
    plt.tight_layout()

    filename = f"{item.replace(',', '').replace(' ', '_').lower()}_line_final_colors.png"
    plt.savefig(os.path.join(desktop_path, filename), transparent=True, dpi=300)
    plt.close()

# 4: Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]
plt.figure(figsize=(9, 6))
for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values
    plt.plot(x, y, color=data_line_color, linewidth=2)  # actual data line
    add_data_trend(x, y)                                # linear trend line per category

add_events()
plt.title('CPI Percent Change Over Time: Processed Food Categories', fontsize=14, color=text_color)
plt.xlabel('Year', fontsize=12, color=text_color)
plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.tight_layout()

plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()

print("✅ All 4 line charts saved to Desktop with linear trend lines applied to every category.")


# In[43]:


import matplotlib.pyplot as plt
import numpy as np
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Colors
data_line_color = '#ECE4B7'     # Actual data line
trend_line_color = '#DD6031'    # Linear trend line
event_line_color = '#DD6031'    # Event vertical lines
event_label_color = '#DD6031'   # Event label text
text_color = '#ECE4B7'          # Axes, ticks, labels, titles

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),  # fully transparent figure
    'axes.facecolor': (1, 1, 1, 0)     # transparent plot area
})

# Function to add linear trend line for data
def add_data_trend(x, y):
    coef = np.polyfit(x, y, 1)
    trend = np.polyval(coef, x)
    plt.plot(x, trend, '--', color=trend_line_color, alpha=0.8, linewidth=2)

# Function to add financial crisis / COVID events
def add_events():
    events = {2008: 'Financial Crisis', 2020: 'COVID-19'}
    for year, label in events.items():
        plt.axvline(year, color=event_line_color, linestyle=':', alpha=0.8, linewidth=2)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=event_label_color, fontsize=10, verticalalignment='top')

# Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]
plt.figure(figsize=(10, 6))

for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values
    plt.plot(x, y, color=data_line_color, linewidth=2)  # actual data line
    add_data_trend(x, y)                                # linear trend line per category

add_events()

plt.title('CPI Percent Change Over Time: Processed Food Categories', fontsize=14, color=text_color)
plt.xlabel('Year', fontsize=12, color=text_color)
plt.ylabel('Percent Change (%)', fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.tight_layout()

# Save to Desktop
plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()

print("✅ Processed food line chart saved to Desktop with linear trend lines and correct color 


# In[44]:


import matplotlib.pyplot as plt
import numpy as np
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Colors
data_line_color = '#ECE4B7'     # Actual data line
trend_line_color = '#DD6031'    # Linear trend line
event_line_color = '#DD6031'    # Event vertical lines
event_label_color = '#DD6031'   # Event label text
text_color = '#ECE4B7'          # Axes, ticks, labels, titles

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),  # fully transparent figure
    'axes.facecolor': (1, 1, 1, 0)     # transparent plot area
})

# Function to add linear trend line for data
def add_data_trend(x, y):
    coef = np.polyfit(x, y, 1)
    trend = np.polyval(coef, x)
    plt.plot(x, trend, '--', color=trend_line_color, alpha=0.8, linewidth=2)

# Function to add financial crisis / COVID events
def add_events():
    events = {2008: "Financial Crisis", 2020: "COVID-19"}
    for year, label in events.items():
        plt.axvline(year, color=event_line_color, linestyle=':', alpha=0.8, linewidth=2)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=event_label_color, fontsize=10, verticalalignment='top')

# Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]
plt.figure(figsize=(10, 6))

for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values
    plt.plot(x, y, color=data_line_color, linewidth=2)  # actual data line
    add_data_trend(x, y)                                # linear trend line per category

add_events()

plt.title("CPI Percent Change Over Time: Processed Food Categories", fontsize=14, color=text_color)
plt.xlabel("Year", fontsize=12, color=text_color)
plt.ylabel("Percent Change (%)", fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.tight_layout()

# Save to Desktop
plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()

print("✅ Processed food line chart saved to Desktop with linear trend lines and correct color palette.")


# In[46]:


import matplotlib.pyplot as plt
import numpy as np
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Colors
data_line_color = '#ECE4B7'     # Actual data line
trend_line_color = '#DD6031'    # Linear trend line
event_line_color = '#DD6031'    # Event vertical lines
event_label_color = '#DD6031'   # Event label text
text_color = '#ECE4B7'          # Axes, ticks, labels, titles

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),  # fully transparent figure
    'axes.facecolor': (1, 1, 1, 0)     # transparent plot area
})

# Function to add linear trend line for data (thicker and fully opaque)
def add_data_trend(x, y):
    coef = np.polyfit(x, y, 1)
    trend = np.polyval(coef, x)
    plt.plot(x, trend, '--', color=trend_line_color, linewidth=3, alpha=1)

# Function to add financial crisis / COVID events
def add_events():
    events = {2008: "Financial Crisis", 2020: "COVID-19"}
    for year, label in events.items():
        plt.axvline(year, color=event_line_color, linestyle=':', alpha=1, linewidth=2)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=event_label_color, fontsize=10, verticalalignment='top')

# Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]
plt.figure(figsize=(10, 6))

for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values
    plt.plot(x, y, color=data_line_color, linewidth=2)  # actual data line
    add_data_trend(x, y)                                # linear trend line

add_events()

plt.title("CPI Percent Change Over Time: Processed Food Categories", fontsize=14, color=text_color)
plt.xlabel("Year", fontsize=12, color=text_color)
plt.ylabel("Percent Change (%)", fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.tight_layout()

# Save to Desktop
plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()

print("✅ Processed food line chart saved to Desktop with visible linear trend lines.")


# In[49]:


import matplotlib.pyplot as plt
import numpy as np
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Colors
data_line_color = '#ECE4B7'     # Actual data line
trend_line_color = '#DD6031'    # Linear trend line
event_line_color = '#DD6031'    # Event vertical lines
event_label_color = '#DD6031'   # Event label text
text_color = '#ECE4B7'          # Axes, ticks, labels, titles

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),
    'axes.facecolor': (1, 1, 1, 0)
})

# Function to add linear trend line for data
def add_data_trend(x, y):
    if len(x) > 1:  # Ensure there are enough points for a trend line
        coef = np.polyfit(x, y, 1)
        trend = np.polyval(coef, x)
        plt.plot(x, trend, '--', color=trend_line_color, linewidth=3, alpha=1, zorder=5)

# Function to add financial crisis / COVID events
def add_events():
    events = {2008: "Financial Crisis", 2020: "COVID-19"}
    for year, label in events.items():
        plt.axvline(year, color=event_line_color, linestyle=':', alpha=1, linewidth=2, zorder=6)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=event_label_color, fontsize=10, verticalalignment='top', zorder=7)

# Processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)]
plt.figure(figsize=(10, 6))

for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item]
    x = data['Year'].values
    y = data['Percent change'].values
    plt.plot(x, y, color=data_line_color, linewidth=2, zorder=3)  # actual data line
    add_data_trend(x, y)  # linear trend line

add_events()

plt.title("CPI Percent Change Over Time: Processed Food Categories", fontsize=14, color=text_color)
plt.xlabel("Year", fontsize=12, color=text_color)
plt.ylabel("Percent Change (%)", fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.tight_layout()

# Save to Desktop
plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()

print("✅ Processed food line chart saved with visible linear trend lines for all categories.")


# In[50]:


import matplotlib.pyplot as plt
import numpy as np
import os
import pandas as pd

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Colors
data_line_color = '#ECE4B7'     # Actual data line
trend_line_color = '#DD6031'    # Linear trend line
event_line_color = '#DD6031'    # Event vertical lines
event_label_color = '#DD6031'   # Event label text
text_color = '#ECE4B7'          # Axes, ticks, labels, titles

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),
    'axes.facecolor': (1, 1, 1, 0)
})

# Function to add linear trend line for data
def add_data_trend(x, y):
    # Remove NaNs
    x_clean = x[~np.isnan(y)]
    y_clean = y[~np.isnan(y)]
    if len(x_clean) > 1:
        coef = np.polyfit(x_clean, y_clean, 1)
        trend = np.polyval(coef, x_clean)
        plt.plot(x_clean, trend, '--', color=trend_line_color, linewidth=3, alpha=1, zorder=5)

# Function to add financial crisis / COVID events
def add_events():
    events = {2008: "Financial Crisis", 2020: "COVID-19"}
    for year, label in events.items():
        plt.axvline(year, color=event_line_color, linestyle=':', alpha=1, linewidth=2, zorder=6)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=event_label_color, fontsize=10, verticalalignment='top', zorder=7)

# Filter processed food items
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)].copy()

plt.figure(figsize=(10, 6))

for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item].copy()
    # Ensure numeric
    x = pd.to_numeric(data['Year'], errors='coerce').values
    y = pd.to_numeric(data['Percent change'], errors='coerce').values
    plt.plot(x, y, color=data_line_color, linewidth=2, zorder=3)  # actual data line
    add_data_trend(x, y)  # linear trend line

add_events()

plt.title("CPI Percent Change Over Time: Processed Food Categories", fontsize=14, color=text_color)
plt.xlabel("Year", fontsize=12, color=text_color)
plt.ylabel("Percent Change (%)", fontsize=12, color=text_color)
plt.grid(alpha=0.3, linestyle='--', color=text_color)
plt.tight_layout()

# Save to Desktop
plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()

print("✅ Processed food line chart saved with **visible linear trend lines** for all categories.")


# In[51]:


import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Categories
selected_items = ['Meats, poultry, and fish', 'Fresh fruits and vegetables', 'Dairy products']

# Colors
data_line_color = '#ECE4B7'     # Actual data line
trend_line_color = '#DD6031'    # Linear trend line
event_line_color = '#DD6031'    # Event vertical lines
event_label_color = '#DD6031'   # Event label text
text_color = '#ECE4B7'          # Axes, ticks, labels, titles

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),  # fully transparent figure
    'axes.facecolor': (1, 1, 1, 0)     # transparent plot area
})

# Function to add linear trend line
def add_data_trend(x, y):
    x_clean = x[~np.isnan(y)]
    y_clean = y[~np.isnan(y)]
    if len(x_clean) > 1:
        coef = np.polyfit(x_clean, y_clean, 1)
        trend = np.polyval(coef, x_clean)
        plt.plot(x_clean, trend, '--', color=trend_line_color, linewidth=3, alpha=1, zorder=5)

# Function to add event lines and labels
def add_events():
    events = {2008: "Financial Crisis", 2020: "COVID-19"}
    for year, label in events.items():
        plt.axvline(year, color=event_line_color, linestyle=':', alpha=1, linewidth=2, zorder=6)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=event_label_color, fontsize=10, verticalalignment='top', zorder=7)

# ----------------------
# 1-3: Selected categories
# ----------------------
for item in selected_items:
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item].copy()
    x = pd.to_numeric(data['Year'], errors='coerce').values
    y = pd.to_numeric(data['Percent change'], errors='coerce').values

    plt.figure(figsize=(9, 6))
    plt.plot(x, y, color=data_line_color, linewidth=2, zorder=3)
    add_data_trend(x, y)
    add_events()

    plt.title(f"CPI Percent Change Over Time: {item}", fontsize=14, color=text_color)
    plt.xlabel("Year", fontsize=12, color=text_color)
    plt.ylabel("Percent Change (%)", fontsize=12, color=text_color)
    plt.grid(False)  # Turn off gridlines
    plt.tight_layout()

    filename = f"{item.replace(',', '').replace(' ', '_').lower()}_line_final_colors.png"
    plt.savefig(os.path.join(desktop_path, filename), transparent=True, dpi=300)
    plt.close()

# ----------------------
# 4: Processed food categories
# ----------------------
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)].copy()
plt.figure(figsize=(10, 6))

for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item].copy()
    x = pd.to_numeric(data['Year'], errors='coerce').values
    y = pd.to_numeric(data['Percent change'], errors='coerce').values
    plt.plot(x, y, color=data_line_color, linewidth=2, zorder=3)
    add_data_trend(x, y)

add_events()
plt.title("CPI Percent Change Over Time: Processed Food Categories", fontsize=14, color=text_color)
plt.xlabel("Year", fontsize=12, color=text_color)
plt.ylabel("Percent Change (%)", fontsize=12, color=text_color)
plt.grid(False)  # Turn off gridlines
plt.tight_layout()

plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()

print("✅ All 4 line charts saved to Desktop with linear trend lines, events, transparent background, and no gridlines.")


# In[52]:


import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")

# Categories
selected_items = ['Meats, poultry, and fish', 'Fresh fruits and vegetables', 'Dairy products']

# Colors
data_line_color = '#311e10'     # Actual data line (was ECE4B7)
trend_line_color = '#DD6031'    # Linear trend line
event_line_color = '#DD6031'    # Event vertical lines
event_label_color = '#DD6031'   # Event label text
text_color = '#311e10'          # Axes, ticks, labels, titles (was ECE4B7)

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1, 1, 1, 0),  # fully transparent figure
    'axes.facecolor': (1, 1, 1, 0)     # transparent plot area
})

# Function to add linear trend line
def add_data_trend(x, y):
    x_clean = x[~np.isnan(y)]
    y_clean = y[~np.isnan(y)]
    if len(x_clean) > 1:
        coef = np.polyfit(x_clean, y_clean, 1)
        trend = np.polyval(coef, x_clean)
        plt.plot(x_clean, trend, '--', color=trend_line_color, linewidth=3, alpha=1, zorder=5)

# Function to add event lines and labels
def add_events():
    events = {2008: "Financial Crisis", 2020: "COVID-19"}
    for year, label in events.items():
        plt.axvline(year, color=event_line_color, linestyle=':', alpha=1, linewidth=2, zorder=6)
        plt.text(year + 0.3, plt.ylim()[1]*0.9, label, rotation=90,
                 color=event_label_color, fontsize=10, verticalalignment='top', zorder=7)

# ----------------------
# 1-3: Selected categories
# ----------------------
for item in selected_items:
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item].copy()
    x = pd.to_numeric(data['Year'], errors='coerce').values
    y = pd.to_numeric(data['Percent change'], errors='coerce').values

    plt.figure(figsize=(9, 6))
    plt.plot(x, y, color=data_line_color, linewidth=2, zorder=3)
    add_data_trend(x, y)
    add_events()

    plt.title(f"CPI Percent Change Over Time: {item}", fontsize=14, color=text_color)
    plt.xlabel("Year", fontsize=12, color=text_color)
    plt.ylabel("Percent Change (%)", fontsize=12, color=text_color)
    plt.grid(False)  # Turn off gridlines
    plt.tight_layout()

    filename = f"{item.replace(',', '').replace(' ', '_').lower()}_line_final_colors.png"
    plt.savefig(os.path.join(desktop_path, filename), transparent=True, dpi=300)
    plt.close()

# ----------------------
# 4: Processed food categories
# ----------------------
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)].copy()
plt.figure(figsize=(10, 6))

for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item].copy()
    x = pd.to_numeric(data['Year'], errors='coerce').values
    y = pd.to_numeric(data['Percent change'], errors='coerce').values
    plt.plot(x, y, color=data_line_color, linewidth=2, zorder=3)
    add_data_trend(x, y)

add_events()
plt.title("CPI Percent Change Over Time: Processed Food Categories", fontsize=14, color=text_color)
plt.xlabel("Year", fontsize=12, color=text_color)
plt.ylabel("Percent Change (%)", fontsize=12, color=text_color)
plt.grid(False)  # Turn off gridlines
plt.tight_layout()

plt.savefig(os.path.join(desktop_path, "processed_food_line_final_colors.png"), transparent=True, dpi=300)
plt.close()

print("✅ All 4 line charts saved to Desktop with linear trend lines, events, transparent background, no gridlines, and #311e10 for data & axes.")


# In[53]:


import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Colors
data_line_color = '#311e10'     # Actual data line
trend_line_color = '#DD6031'    # Linear trend line
event_line_color = '#DD6031'    # Event vertical lines
event_label_color = '#DD6031'   # Event label text
text_color = '#311e10'          # Axes, ticks, labels, titles

# Categories
top_row = ['Meats, poultry, and fish', 'Fresh fruits and vegetables']
bottom_row = ['Dairy products']
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)].copy()

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1,1,1,0),  # fully transparent
    'axes.facecolor': (1,1,1,0)
})

# Function to add linear trend line
def add_data_trend(ax, x, y):
    x_clean = x[~np.isnan(y)]
    y_clean = y[~np.isnan(y)]
    if len(x_clean) > 1:
        coef = np.polyfit(x_clean, y_clean, 1)
        trend = np.polyval(coef, x_clean)
        ax.plot(x_clean, trend, '--', color=trend_line_color, linewidth=3, alpha=1, zorder=5)

# Function to add events
def add_events(ax):
    events = {2008: "Financial Crisis", 2020: "COVID-19"}
    for year, label in events.items():
        ax.axvline(year, color=event_line_color, linestyle=':', alpha=1, linewidth=2, zorder=6)
        ax.text(year + 0.3, ax.get_ylim()[1]*0.9, label, rotation=90,
                color=event_label_color, fontsize=10, verticalalignment='top', zorder=7)

# Create 2x2 subplots
fig, axs = plt.subplots(2, 2, figsize=(15, 10))

# Plot top row
for i, item in enumerate(top_row):
    ax = axs[0, i]
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item].copy()
    x = pd.to_numeric(data['Year'], errors='coerce').values
    y = pd.to_numeric(data['Percent change'], errors='coerce').values
    ax.plot(x, y, color=data_line_color, linewidth=2, zorder=3)
    add_data_trend(ax, x, y)
    add_events(ax)
    ax.set_title(f"{item}", fontsize=14, color=text_color)
    ax.set_xlabel("Year", color=text_color)
    ax.set_ylabel("Percent Change (%)", color=text_color)
    ax.grid(False)

# Plot bottom left: Dairy products
ax = axs[1, 0]
data = cpi_hist[cpi_hist['Consumer Price Index item'] == bottom_row[0]].copy()
x = pd.to_numeric(data['Year'], errors='coerce').values
y = pd.to_numeric(data['Percent change'], errors='coerce').values
ax.plot(x, y, color=data_line_color, linewidth=2, zorder=3)
add_data_trend(ax, x, y)
add_events(ax)
ax.set_title(bottom_row[0], fontsize=14, color=text_color)
ax.set_xlabel("Year", color=text_color)
ax.set_ylabel("Percent Change (%)", color=text_color)
ax.grid(False)

# Plot bottom right: Processed food (aggregate all)
ax = axs[1, 1]
for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item].copy()
    x = pd.to_numeric(data['Year'], errors='coerce').values
    y = pd.to_numeric(data['Percent change'], errors='coerce').values
    ax.plot(x, y, color=data_line_color, linewidth=2, zorder=3)
    add_data_trend(ax, x, y)
add_events(ax)
ax.set_title("Processed Food Categories", fontsize=14, color=text_color)
ax.set_xlabel("Year", color=text_color)
ax.set_ylabel("Percent Change (%)", color=text_color)
ax.grid(False)

plt.tight_layout()
plt.show()


# In[54]:


import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

# Desktop save path
desktop_path = os.path.expanduser("~/Desktop")
filename = os.path.join(desktop_path, "cpi_food_dashboard.png")

# Colors
data_line_color = '#311e10'     # Actual data line
trend_line_color = '#DD6031'    # Linear trend line
event_line_color = '#DD6031'    # Event vertical lines
event_label_color = '#DD6031'   # Event label text
text_color = '#311e10'          # Axes, ticks, labels, titles

# Categories
top_row = ['Meats, poultry, and fish', 'Fresh fruits and vegetables']
bottom_row = ['Dairy products']
processed_df = cpi_hist[cpi_hist['Consumer Price Index item'].str.contains('Processed', case=False, na=False)].copy()

# Style
plt.rcParams.update({
    'axes.edgecolor': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'text.color': text_color,
    'figure.facecolor': (1,1,1,0),  # fully transparent
    'axes.facecolor': (1,1,1,0)
})

# Functions
def add_data_trend(ax, x, y):
    x_clean = x[~np.isnan(y)]
    y_clean = y[~np.isnan(y)]
    if len(x_clean) > 1:
        coef = np.polyfit(x_clean, y_clean, 1)
        trend = np.polyval(coef, x_clean)
        ax.plot(x_clean, trend, '--', color=trend_line_color, linewidth=3, alpha=1, zorder=5)

def add_events(ax):
    events = {2008: "Financial Crisis", 2020: "COVID-19"}
    for year, label in events.items():
        ax.axvline(year, color=event_line_color, linestyle=':', alpha=1, linewidth=2, zorder=6)
        ax.text(year + 0.3, ax.get_ylim()[1]*0.9, label, rotation=90,
                color=event_label_color, fontsize=10, verticalalignment='top', zorder=7)

# Create 2x2 subplots
fig, axs = plt.subplots(2, 2, figsize=(16, 10))

# Top row
for i, item in enumerate(top_row):
    ax = axs[0, i]
    data = cpi_hist[cpi_hist['Consumer Price Index item'] == item].copy()
    x = pd.to_numeric(data['Year'], errors='coerce').values
    y = pd.to_numeric(data['Percent change'], errors='coerce').values
    ax.plot(x, y, color=data_line_color, linewidth=2, zorder=3)
    add_data_trend(ax, x, y)
    add_events(ax)
    ax.set_title(f"{item}", fontsize=14, color=text_color)
    ax.set_xlabel("Year", color=text_color)
    ax.set_ylabel("Percent Change (%)", color=text_color)
    ax.grid(False)

# Bottom left: Dairy
ax = axs[1, 0]
data = cpi_hist[cpi_hist['Consumer Price Index item'] == bottom_row[0]].copy()
x = pd.to_numeric(data['Year'], errors='coerce').values
y = pd.to_numeric(data['Percent change'], errors='coerce').values
ax.plot(x, y, color=data_line_color, linewidth=2, zorder=3)
add_data_trend(ax, x, y)
add_events(ax)
ax.set_title(bottom_row[0], fontsize=14, color=text_color)
ax.set_xlabel("Year", color=text_color)
ax.set_ylabel("Percent Change (%)", color=text_color)
ax.grid(False)

# Bottom right: Processed food
ax = axs[1, 1]
for item in processed_df['Consumer Price Index item'].unique():
    data = processed_df[processed_df['Consumer Price Index item'] == item].copy()
    x = pd.to_numeric(data['Year'], errors='coerce').values
    y = pd.to_numeric(data['Percent change'], errors='coerce').values
    ax.plot(x, y, color=data_line_color, linewidth=2, zorder=3)
    add_data_trend(ax, x, y)
add_events(ax)
ax.set_title("Processed Food Categories", fontsize=14, color=text_color)
ax.set_xlabel("Year", color=text_color)
ax.set_ylabel("Percent Change (%)", color=text_color)
ax.grid(False)

plt.tight_layout()
plt.savefig(filename, transparent=True, dpi=300)
plt.close()

print(f"✅ CPI dashboard saved to Desktop: {filename}")


# In[ ]:




