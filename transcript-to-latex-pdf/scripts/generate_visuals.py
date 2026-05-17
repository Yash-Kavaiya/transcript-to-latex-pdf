#!/usr/bin/env python3
"""
Helper script for transcript-to-latex-pdf skill.
Generates charts, plots, and simple diagrams from data extracted from content.
"""

import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
import numpy as np
from pathlib import Path
import sys

def create_bar_chart(data, title, filename, xlabel="Category", ylabel="Value"):
    """Create a professional bar chart."""
    fig, ax = plt.subplots(figsize=(10, 6))
    categories = list(data.keys())
    values = list(data.values())
    
    colors = ['#4285F4', '#34A853', '#FBBC05', '#EA4335', '#9AA0A6']
    bars = ax.bar(categories, values, color=colors[:len(categories)])
    
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel(xlabel, fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(values)*0.02, 
                f'{val}', ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"Created: {filename}")

def create_pie_chart(data, title, filename):
    """Create a clean pie chart."""
    fig, ax = plt.subplots(figsize=(8, 8))
    labels = list(data.keys())
    sizes = list(data.values())
    colors = ['#4285F4', '#34A853', '#FBBC05', '#EA4335', '#9AA0A6']
    
    wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%',
                                       colors=colors[:len(labels)], startangle=90,
                                       textprops={'fontsize': 11})
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"Created: {filename}")

def create_line_plot(data, title, filename, xlabel="Time", ylabel="Value"):
    """Create a line plot for trends."""
    fig, ax = plt.subplots(figsize=(10, 6))
    x = list(range(len(data)))
    y = list(data.values())
    
    ax.plot(x, y, marker='o', linewidth=2.5, markersize=8, color='#4285F4')
    ax.fill_between(x, y, alpha=0.2, color='#4285F4')
    
    ax.set_title(title, fontsize=16, fontweight='bold')
    ax.set_xlabel(xlabel, fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"Created: {filename}")

if __name__ == "__main__":
    print("Visual generation helper ready.")
    print("Call functions directly from the agent when building notes.")