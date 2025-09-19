import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], alpha=0.6, color='blue', s=20)

    # Create first line of best fit (using all data from 1880 to 2013)
    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # Extend the line from 1880 to 2050
    years_extended = np.arange(1880, 2051)
    line1 = slope * years_extended + intercept
    ax.plot(years_extended, line1, 'red', linewidth=2, label='Best fit line (1880-2013)')

    # Create second line of best fit (using data from 2000 onwards)
    df_recent = df[df['Year'] >= 2000]
    slope2, intercept2, r_value2, p_value2, std_err2 = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    
    # Extend this line from 2000 to 2050
    years_extended2 = np.arange(2000, 2051)
    line2 = slope2 * years_extended2 + intercept2
    ax.plot(years_extended2, line2, 'green', linewidth=2, label='Best fit line (2000-2013)')

    # Add labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()