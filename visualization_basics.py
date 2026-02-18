"""
visualization_basics.py
=======================

Basic matplotlib visualizations:
- Line plot
- Histogram
- Scatter plot

Run:
    python visualization_basics.py
"""

import matplotlib.pyplot as plt
import numpy as np


def line_plot():
    x = np.arange(1, 11)
    y = x ** 2

    plt.figure()
    plt.plot(x, y)
    plt.title("Line Plot: y = x^2")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.savefig("line_plot.png")
    plt.close()

    print("Saved line_plot.png")


def histogram():
    data = np.random.normal(0, 1, 1000)

    plt.figure()
    plt.hist(data, bins=30)
    plt.title("Histogram of Normal Distribution")
    plt.savefig("histogram.png")
    plt.close()

    print("Saved histogram.png")


def scatter_plot():
    x = np.random.rand(100)
    y = np.random.rand(100)

    plt.figure()
    plt.scatter(x, y)
    plt.title("Scatter Plot Example")
    plt.savefig("scatter_plot.png")
    plt.close()

    print("Saved scatter_plot.png")


def main():
    print("=" * 60)
    print("Visualization Basics with Matplotlib")
    print("=" * 60)

    line_plot()
    histogram()
    scatter_plot()


if __name__ == "__main__":
    main()
