#!/usr/bin/env python3
"""Plots and summary for the  heapsort benchmark (REPORT.md, Sections 6.7-6.8).

Usage:
    python3 scripts/plot.py [results/bench.csv] [--l1 KB] [--l2 KB] [--l3 KB]

The cache sizes (in KB, from `lscpu`) are optional; if given, Figure 3 marks where the
array stops fitting in each cache level (n = size_in_bytes / 4).

Writes plots/fig1..fig5 as PNG and prints a summary to copy into Section 6.8.
Needs only matplotlib (and numpy, which matplotlib installs).
"""
import argparse
import csv
import math
import os
from collections import defaultdict
from statistics import median

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Validated categorical palette (one fixed hue per input family, in this order).
FAMILIES = ["random", "ascending", "descending", "all_equal", "few_distinct", "nearly_sorted"]
COLOR = {"random": "#257de0", "ascending": "#f47230", "descending": "#00b894",
         "all_equal": "#f2a600", "few_distinct": "#ee7fac", "nearly_sorted": "#8b5cf6"}
# Variants differ by line style and marker as well as by label, never by colour alone.
STYLE = {"floyd": dict(linestyle="-", marker="o"),
         "williams": dict(linestyle="--", marker="s")}
NAME = {"floyd": "Floyd", "williams": "Williams"}
THEORY = "#666666"
TEXT = "#191919"


def load(path):
    rows = defaultdict(list)
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            key = (r["variant"], r["family"], int(r["n"]))
            rows[key].append({k: float(r[k]) for k in
                              ("elapsed_us", "build_us", "comparisons", "element_swaps",
                               "build_comparisons", "build_swaps", "buffer_moves", "alloc_count", "peak_aux_bytes")})
    return rows


def med(rows, variant, family, field):
    """Sizes and the median of `field` (a column name or a function of one row)."""
    ns = sorted(n for (v, fam, n) in rows if v == variant and fam == family)
    get = field if callable(field) else (lambda r: r[field])
    return np.array(ns, dtype=float), np.array([median(get(r) for r in rows[(variant, family, n)])
                                                for n in ns])


def F(m):
    """F(m) = sum_{k=1}^{m} floor(lg k), closed form (Lemma 5)."""
    if m < 1:
        return 0
    L = m.bit_length() - 1
    return (m + 1) * L - 2 ** (L + 1) + 2


def style_axes(ax, title, ylabel):
    ax.set_xscale("log", base=2)
    ax.set_xlabel("n (number of elements, log scale)", color=TEXT)
    ax.set_ylabel(ylabel, color=TEXT)
    ax.set_title(title, color=TEXT, loc="left", fontsize=11)
    ax.grid(True, color="#e5e5e5", linewidth=0.6)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.tick_params(colors="#666666")


def save(fig, ax, name):
    ax.legend(frameon=False, fontsize=8, loc="center left", bbox_to_anchor=(1.0, 0.5))
    fig.tight_layout()
    path = os.path.join("plots", name)
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print("wrote", path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", nargs="?", default="results/bench.csv")
    ap.add_argument("--l1", type=float, help="L1d cache size in KB")
    ap.add_argument("--l2", type=float, help="L2 cache size in KB")
    ap.add_argument("--l3", type=float, help="L3 cache size in KB")
    args = ap.parse_args()

    rows = load(args.csv)
    os.makedirs("plots", exist_ok=True)
    variants = ["floyd", "williams"]

    # ---- Figure 1: build comparisons / n -------------------------------------------
    fig, ax = plt.subplots(figsize=(8, 4.8))
    for v in variants:
        for fam in FAMILIES:
            n, y = med(rows, v, fam, "build_comparisons")
            ax.plot(n, y / n, color=COLOR[fam], linewidth=2, markersize=5, **STYLE[v],
                    label=f"{NAME[v]}, {fam}")
    n_all, _ = med(rows, "floyd", "random", "build_comparisons")
    nint = [int(x) for x in n_all]
    ax.plot(n_all, [2 * (m - bin(m).count("1")) / m for m in nint], color=THEORY,
            linestyle=":", linewidth=1.5, label=r"bound $2(n-\nu(n))/n$ (Floyd)")
    ax.plot(n_all, [F(m) / m for m in nint], color=THEORY, linestyle="-.", linewidth=1.5,
            label=r"$F(n)/n$ (Williams worst case)")
    style_axes(ax, "Figure 1. Build phase: comparisons per element", "build comparisons / n")
    save(fig, ax, "fig1_build_comparisons.png")

    # ---- Figure 2: sort-down comparisons / (n lg n), with fit a + b/lg n -------------
    fig, ax = plt.subplots(figsize=(8, 4.8))
    sortdown = lambda r: r["comparisons"] - r["build_comparisons"]
    for v in variants:
        for fam in FAMILIES:
            n, y = med(rows, v, fam, sortdown)
            ax.plot(n, y / (n * np.log2(n)), color=COLOR[fam], linewidth=2, markersize=5,
                    **STYLE[v], label=f"{NAME[v]}, {fam}")
    n, y = med(rows, "floyd", "random", sortdown)
    lg = np.log2(n)
    a, b = np.polyfit(lg, y / n, 1)           # y/n = a lg n + b  <=>  y/(n lg n) = a + b/lg n
    ax.plot(n, a + b / lg, color=THEORY, linestyle=":", linewidth=1.5,
            label=f"fit (Floyd, random): {a:.2f} + ({b:.1f})/lg n")
    style_axes(ax, "Figure 2. Sort-down phase: comparisons / (n lg n)",
               "sort-down comparisons / (n lg n)")
    save(fig, ax, "fig2_sortdown_comparisons.png")

    # ---- Figure 3: time per comparison (ns), with cache markers ---------------------
    fig, ax = plt.subplots(figsize=(8, 4.8))
    for v in variants:
        for fam in FAMILIES:
            n, y = med(rows, v, fam, lambda r: r["elapsed_us"] * 1000.0 / r["comparisons"])
            ax.plot(n, y, color=COLOR[fam], linewidth=2, markersize=5, **STYLE[v],
                    label=f"{NAME[v]}, {fam}")
    for name, kb in (("L1", args.l1), ("L2", args.l2), ("L3", args.l3)):
        if kb:
            x = kb * 1024 / 4
            ax.axvline(x, color=THEORY, linestyle="--", linewidth=1)
            ax.text(x, 1.0, f" {name}", transform=ax.get_xaxis_transform(),
                    va="top", ha="left", fontsize=8, color=THEORY)
    style_axes(ax, "Figure 3. Time per comparison (whole sort)", "ns per comparison")
    save(fig, ax, "fig3_time_per_comparison.png")

    # ---- Figure 4: Williams / Floyd time ratio (two panels, one axis each) ----------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.2))
    for ax, field, title in ((ax1, "elapsed_us", "Whole sort"), (ax2, "build_us", "Build phase only")):
        for fam in FAMILIES:
            n, wf = med(rows, "williams", fam, field)
            _, fl = med(rows, "floyd", fam, field)
            ax.plot(n, wf / fl, color=COLOR[fam], linewidth=2, marker="o", markersize=4, label=fam)
        ax.axhline(1.0, color=THEORY, linewidth=1)
        style_axes(ax, title, "time Williams / time Floyd")
    ax1.set_title("Figure 4. Time ratio Williams / Floyd: whole sort", loc="left", fontsize=11, color=TEXT)
    ax2.set_title("Build phase only", loc="left", fontsize=11, color=TEXT)
    ax2.legend(frameon=False, fontsize=8, loc="center left", bbox_to_anchor=(1.0, 0.5))
    fig.tight_layout()
    fig.savefig(os.path.join("plots", "fig4_williams_vs_floyd.png"), dpi=150)
    plt.close(fig)
    print("wrote plots/fig4_williams_vs_floyd.png")

    # ---- Figure 5: build time / total time -------------------------------------------
    fig, ax = plt.subplots(figsize=(8, 4.8))
    for v in variants:
        for fam in FAMILIES:
            n, y = med(rows, v, fam, lambda r: r["build_us"] / r["elapsed_us"])
            ax.plot(n, 100 * y, color=COLOR[fam], linewidth=2, markersize=5, **STYLE[v],
                    label=f"{NAME[v]}, {fam}")
    style_axes(ax, "Figure 5. Share of the build phase in the total time", "build time / total time (%)")
    save(fig, ax, "fig5_build_share.png")

    # ---- Figure 6: heapsort vs std::sort ---------------------------------------------
    fig, ax = plt.subplots(figsize=(8, 4.8))
    for fam in FAMILIES:
        n, fl = med(rows, "floyd", fam, "elapsed_us")
        _, st = med(rows, "std_sort", fam, "elapsed_us")
        _, wi = med(rows, "williams", fam, "elapsed_us")
        ax.plot(n, fl / st, color=COLOR[fam], linewidth=2, marker="o", markersize=4, label=f"Floyd, {fam}")
        ax.plot(n, wi / st, color=COLOR[fam], linewidth=1.5, linestyle="--", marker="s", markersize=3, label=f"Williams, {fam}")
    ax.axhline(1.0, color=THEORY, linewidth=1, linestyle=":")
    style_axes(ax, "Figure 6. Heapsort time relative to std::sort", "heapsort elapsed time / std::sort elapsed time")
    save(fig, ax, "fig6_vs_std_sort.png")

    # ---- Summary for Section 6.8 ------------------------------------------------------
    common_ns = sorted(set(n for (_, _, n) in rows))
    nmax = max(n for n in common_ns if all((v, fam, n) in rows for v in ("floyd", "williams", "std_sort") for fam in FAMILIES))
    lgm = math.log2(nmax)
    print(f"\n=== Summary (largest n = {nmax}) ===")
    print(f"{'variant':9} {'family':13} {'build cmp/n':>12} {'sort cmp/(n lg n)':>18} {'ns/cmp':>8} {'build %':>8}")
    for v in variants:
        for fam in FAMILIES:
            rr = rows[(v, fam, nmax)]
            bc = median(r["build_comparisons"] for r in rr) / nmax
            sc = median(r["comparisons"] - r["build_comparisons"] for r in rr) / (nmax * lgm)
            ns = median(r["elapsed_us"] * 1000 / r["comparisons"] for r in rr)
            sh = 100 * median(r["build_us"] / r["elapsed_us"] for r in rr)
            print(f"{NAME[v]:9} {fam:13} {bc:12.3f} {sc:18.3f} {ns:8.2f} {sh:7.1f}%")
    print(f"\nFit of sort-down comparisons (Floyd, random): {a:.3f} n lg n + ({b:.2f}) n"
          f"   [theory: about 2 n lg n - 5 n]")

    exact_ok = exact_all = 0
    for (v, fam, n), rr in rows.items():
        if v == "std_sort":
            continue
        n = int(n)
        checks = []
        if fam in ("descending", "all_equal"):
            checks += [r["build_comparisons"] == n - 1 and r["build_swaps"] == 0 for r in rr]
        if fam == "ascending" and v == "williams":
            checks += [r["build_comparisons"] == F(n) == r["build_swaps"] for r in rr]
        if fam == "all_equal":
            checks += [r["comparisons"] == 3 * n - 6 for r in rr]
        exact_all += len(checks)
        exact_ok += sum(checks)
    print(f"Exact-count checks (n-1, F(n), 3n-6): {exact_ok}/{exact_all} hold")
    heap_rows = [r for (v, _, _), rr in rows.items() if v != "std_sort" for r in rr]
    print("Auxiliary counters (heapsort):", {k: sorted({int(r[k]) for r in heap_rows}) for k in ("buffer_moves", "alloc_count", "peak_aux_bytes")})

    print("\nHeapsort (Floyd) time / std::sort time, random input:")
    for n in sorted({n for (v, fam, n) in rows if v == "std_sort" and fam == "random"}):
        fl = median(r["elapsed_us"] for r in rows[("floyd", "random", n)])
        st = median(r["elapsed_us"] for r in rows[("std_sort", "random", n)])
        if n in (2 ** 10, 2 ** 14, 2 ** 17, 2 ** 20, 2 ** 22, 2 ** 24) or n == nmax:
            print(f"  n = 2^{int(math.log2(n)):<3} {fl / st:6.2f}x")


if __name__ == "__main__":
    main()