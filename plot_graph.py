#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate scatter plot for Porsche 911 ads
X-axis: Odometer (km)
Y-axis: Price (€)
Color: Red (Manual) / Blue (Automatic)
Shape: Square (Cab/Cabriolet) / Triangle (Coupe)
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read CSV
df = pd.read_csv('911_cars.csv', sep=';')

# Convert to numeric, handling empty values
df['kilométrage'] = pd.to_numeric(df['kilométrage'], errors='coerce')
df['prix'] = pd.to_numeric(df['prix'], errors='coerce')

# Filter out rows without price or odometer
df_valid = df.dropna(subset=['kilométrage', 'prix'])

print(f"📊 Creating graph with {len(df_valid)} ads (filtered from {len(df)} total)")

# Create figure
fig, ax = plt.subplots(figsize=(12, 8))

# Define colors and markers
# Colors: Red for Manual, Blue for Automatic
# Markers: 's' (square) for Cab/Cabriolet, '^' (triangle) for others

# Group by transmission and body style
for transmission in df_valid['transmission'].unique():
    if pd.isna(transmission) or transmission == '':
        continue

    # Filter by transmission
    df_trans = df_valid[df_valid['transmission'] == transmission]

    # Determine color
    if 'manuelle' in str(transmission).lower():
        color = 'red'
        label_prefix = 'Manuelle'
    elif 'automatique' in str(transmission).lower():
        color = 'blue'
        label_prefix = 'Automatique'
    else:
        color = 'gray'
        label_prefix = transmission

    # Split by body style
    # Cab/Cabriolet: square
    df_cab = df_trans[df_trans['carrosserie'].str.lower().str.contains('cab', na=False)]
    if len(df_cab) > 0:
        ax.scatter(df_cab['kilométrage'], df_cab['prix'],
                  c=color, marker='s', s=100, alpha=0.7,
                  edgecolors='black', linewidth=1,
                  label=f'{label_prefix} - Cabriolet')

    # Other (Coupe or empty): triangle
    df_other = df_trans[~df_trans['carrosserie'].str.lower().str.contains('cab', na=False)]
    if len(df_other) > 0:
        ax.scatter(df_other['kilométrage'], df_other['prix'],
                  c=color, marker='^', s=100, alpha=0.7,
                  edgecolors='black', linewidth=1,
                  label=f'{label_prefix} - Coupé/Autre')

# Formatting
ax.set_xlabel('Kilométrage (km)', fontsize=12, fontweight='bold')
ax.set_ylabel('Prix (€)', fontsize=12, fontweight='bold')
ax.set_title('Porsche 911 Type 996 - Prix vs Kilométrage\n(1997-2002)',
             fontsize=14, fontweight='bold')

# Set axis limits with more margin (dezoom)
x_min, x_max = df_valid['kilométrage'].min(), df_valid['kilométrage'].max()
y_min, y_max = df_valid['prix'].min(), df_valid['prix'].max()

# Add 15% margin on each side
x_margin = (x_max - x_min) * 0.15
y_margin = (y_max - y_min) * 0.15

ax.set_xlim(x_min - x_margin, x_max + x_margin)
ax.set_ylim(y_min - y_margin, y_max + y_margin)

# Format Y-axis to show prices with thousand separators
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}€'.replace(',', ' ')))

# Format X-axis to show km with thousand separators
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'.replace(',', ' ')))

# Grid
ax.grid(True, alpha=0.3, linestyle='--')

# Legend
ax.legend(loc='best', framealpha=0.9, fontsize=10)

# Add statistics text
stats_text = f"Total: {len(df_valid)} annonces\n"
stats_text += f"Prix moyen: {int(df_valid['prix'].mean()):,}€\n".replace(',', ' ')
stats_text += f"Km moyen: {int(df_valid['kilométrage'].mean()):,} km".replace(',', ' ')

ax.text(0.02, 0.98, stats_text, transform=ax.transAxes,
        fontsize=10, verticalalignment='top',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

# Tight layout
plt.tight_layout()

# Save figure
output_file = '911_cars_graph.png'
plt.savefig(output_file, dpi=300, bbox_inches='tight')
print(f"✅ Graph saved to {output_file}")

# Close plot to avoid displaying window
plt.close()

print("\n📈 Graph details:")
print(f"   - Red points: Manual transmission")
print(f"   - Blue points: Automatic transmission")
print(f"   - Square (□): Cabriolet")
print(f"   - Triangle (▲): Coupé/Other")
