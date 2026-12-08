"""
chart_generator.py
Module for generating the FnF Research Market Revenue Bar Chart ([Market Name].png)
matching the approved greenish-teal theme, gradient bars, colored year pills,
faint world map watermark, underlined CAGR callout, and Facts & Factors branding.
"""

import os
import json
from typing import Dict, Any, Optional
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.collections import PatchCollection
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
import numpy as np
from png_optimizer import optimize_png


class ChartGenerator:
    def __init__(self, logo_path: Optional[str] = None, source_attribution: str = "Facts & Factors"):
        self.logo_path = logo_path
        self.source_attribution = source_attribution
        self.world_data = self._load_world_map()

    def _load_world_map(self):
        assets_dir = os.path.dirname(self.logo_path) if self.logo_path else os.path.join(os.path.dirname(__file__), "assets")
        world_json = os.path.join(assets_dir, "world_map.json")
        if os.path.exists(world_json):
            try:
                with open(world_json, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return None
        return None

    def _draw_watermark_map(self, ax):
        if not self.world_data:
            ax.axis("off")
            return
        poly_patches = []
        for feat in self.world_data.get("features", []):
            if feat.get("id") == "ATA":
                continue
            geom = feat["geometry"]
            polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
            for poly in polys:
                ring = poly[0]
                if len(ring) >= 3:
                    poly_patches.append(patches.Polygon(ring, closed=True))
        if poly_patches:
            pc = PatchCollection(poly_patches, facecolor="#cbd5e1", edgecolor="none", alpha=0.28, zorder=1)
            ax.add_collection(pc)
        ax.set_xlim(-170, 180)
        ax.set_ylim(-58, 82)
        ax.axis("off")

    def generate_chart(self, market_data: Dict[str, Any], output_path: str) -> str:
        """Renders a 300 DPI PNG revenue bar chart in the FnF greenish-teal theme."""
        market_name = market_data.get("market_name", "Global Market")
        if not market_name.lower().startswith("global "):
            display_market = f"Global {market_name}"
        else:
            display_market = market_name

        base_year = market_data.get("base_year", 2025)
        forecast_year = market_data.get("forecast_year", 2034)
        cagr = market_data.get("cagr", 0.0)
        cagr_period = market_data.get("cagr_period", f"{base_year+1}-{forecast_year}")
        currency = market_data.get("currency", "USD")
        unit = market_data.get("unit", "Billion")
        years = market_data.get("years", [base_year, forecast_year])
        values = market_data.get("values", [market_data.get("base_value", 0), market_data.get("forecast_value", 0)])

        fig = plt.figure(figsize=(8.0, 4.0), dpi=100, facecolor="#f8fafc")

        # Subtle world map watermark
        map_ax = fig.add_axes([0.05, 0.08, 0.90, 0.80], zorder=0)
        map_ax.patch.set_alpha(0.0)
        self._draw_watermark_map(map_ax)

        # Outer border
        fig.patches.append(
            patches.Rectangle(
                (0.005, 0.01), 0.99, 0.98,
                transform=fig.transFigure,
                fill=False, edgecolor="#94a3b8", linewidth=0.8, zorder=100
            )
        )

        # Top Title with dynamic scaling for long market names
        title_text = f"{display_market} Size, {base_year} – {forecast_year}"
        if len(title_text) > 85:
            t_fs = 10.0
        elif len(title_text) > 65:
            t_fs = 11.5
        elif len(title_text) > 48:
            t_fs = 12.5
        else:
            t_fs = 14.0

        fig.text(
            0.5, 0.92, title_text,
            ha="center", va="center",
            fontsize=t_fs, fontweight="bold",
            color="#475569", fontfamily="sans-serif", wrap=True, zorder=10
        )

        # Teal horizontal line under title
        fig.add_artist(
            plt.Line2D([0.02, 0.98], [0.85, 0.85], transform=fig.transFigure, color="#0f766e", linewidth=1.2, zorder=10)
        )

        # Main Bar Axis
        ax = fig.add_axes([0.10, 0.22, 0.85, 0.56], zorder=5)
        ax.patch.set_alpha(0.0)
        for sp in ["top", "right", "left"]:
            ax.spines[sp].set_visible(False)
        ax.spines["bottom"].set_color("#0f766e")
        ax.spines["bottom"].set_linewidth(1.2)

        # Left vertical teal axis line
        fig.add_artist(
            plt.Line2D([0.062, 0.062], [0.22, 0.74], transform=fig.transFigure, color="#0f766e", linewidth=1.6, zorder=10)
        )

        # Y-axis label
        fig.text(
            0.042, 0.48, f"{currency} {unit}",
            rotation=90, ha="center", va="center",
            fontsize=11.5, fontweight="bold", color="#475569", zorder=10
        )
        ax.yaxis.set_ticks([])

        # CAGR Underlined Callout (No box)
        cagr_str = f"{cagr:.1f}%" if isinstance(cagr, (int, float)) and cagr == round(cagr, 1) else (f"{cagr:.2f}%" if isinstance(cagr, (int, float)) else f"{cagr}")
        fig.text(0.13, 0.745, "CAGR", ha="left", va="center", fontsize=13.5, fontweight="bold", color="#475569", zorder=10)
        fig.add_artist(plt.Line2D([0.13, 0.215], [0.718, 0.718], transform=fig.transFigure, color="#475569", linewidth=1.4, zorder=10))
        fig.text(0.13, 0.685, cagr_str, ha="left", va="center", fontsize=13.5, fontweight="bold", color="#334155", zorder=10)
        fig.text(0.225, 0.680, f"({cagr_period})", ha="left", va="center", fontsize=9.0, fontweight="bold", color="#334155", zorder=10)
        fig.add_artist(plt.Line2D([0.13, 0.325], [0.658, 0.658], transform=fig.transFigure, color="#475569", linewidth=1.2, zorder=10))

        # Gradient mint-to-teal bars
        cmap = LinearSegmentedColormap.from_list("fnf_teal", ["#99f6e4", "#2dd4bf", "#0d9488", "#0f766e"])
        bar_colors = [cmap(i / max(1, len(years) - 1)) for i in range(len(years))]

        x_idx = np.arange(len(years))
        max_v = max(values) if values else 1.0
        ax.set_ylim(0, max_v * 1.22)
        ax.set_xlim(-0.7, len(years) - 0.3)

        ax.bar(x_idx, values, width=0.68, color=bar_colors, edgecolor="none", zorder=6)

        ax.set_xticks(x_idx)
        ax.set_xticklabels([""] * len(years))
        ax.tick_params(axis="x", length=0)

        # Year pills beneath baseline
        yr_fs = 7.5 if len(years) > 12 else 8.5
        for i, (yr, col) in enumerate(zip(years, bar_colors)):
            ax.text(
                i, -max_v * 0.075, str(yr),
                ha="center", va="center",
                fontsize=yr_fs, fontweight="bold",
                color="#334155",
                bbox=dict(boxstyle="square,pad=0.32", facecolor=col, edgecolor="none"),
                zorder=8, clip_on=False
            )

        # Endpoint value labels
        curr_sym = "$" if currency == "USD" else f"{currency} "
        first_lbl = f"{curr_sym}{values[0]:,.2f}".rstrip('0').rstrip('.') if values[0] == int(values[0]) else f"{curr_sym}{values[0]:,.2f}"
        last_lbl = f"{curr_sym}{values[-1]:,.2f}".rstrip('0').rstrip('.') if values[-1] == int(values[-1]) else f"{curr_sym}{values[-1]:,.2f}"

        ax.text(0, values[0] + max_v * 0.03, first_lbl, ha="center", va="bottom", fontsize=10, fontweight="bold", color="#334155", zorder=8)
        ax.text(len(years) - 1, values[-1] + max_v * 0.03, last_lbl, ha="center", va="bottom", fontsize=10, fontweight="bold", color="#334155", zorder=8)

        # Footer: Logo left + source website right
        if self.logo_path and os.path.exists(self.logo_path):
            try:
                logo_img = Image.open(self.logo_path).convert("RGBA")
                l_ax = fig.add_axes([0.04, 0.035, 0.16, 0.085], zorder=10)
                l_ax.imshow(logo_img)
                l_ax.axis("off")
            except Exception:
                fig.text(0.04, 0.075, self.source_attribution, fontsize=10, fontweight="bold", color="#0f766e")
        else:
            fig.text(0.04, 0.075, self.source_attribution, fontsize=10, fontweight="bold", color="#0f766e")

        fig.text(0.96, 0.075, "source : www.fnfresearch.com", ha="right", va="center", fontsize=10.5, fontweight="normal", color="#0f766e", zorder=10)

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        plt.savefig(output_path, format="png", dpi=100, facecolor="#f8fafc", edgecolor="none")
        plt.close(fig)
        return optimize_png(output_path)
