import pandas as pd
from abc import ABC, abstractmethod
from pyecharts import options as opts
from typing import Any
import os
import uuid
import base64
from pyecharts.render import make_snapshot
from snapshot_selenium import snapshot
from orapy_chart.models.chart_model import ChartModel

class BaseChart(ABC):
    """Your existing Chart class - adapted for library structure"""
    
    def __init__(self, chart_model: ChartModel, data: pd.DataFrame):
        self.chart_model = chart_model
        self.data = data
        self.html = None

    @abstractmethod
    def render(self, **kwargs):
        """Render chart as HTML - must implement in subclass"""
        pass

    @abstractmethod
    def _build_chart_for_image(self, **kwargs):
        """Build chart optimized for image rendering - must implement in subclass"""
        pass

    def render_base64(self, **kwargs):
        """Render chart as base64 image - common implementation"""
        try:
            unique_id = uuid.uuid4().hex
            tmp_html = f"_tmp_chart_{unique_id}.html"
            tmp_png = f"_tmp_chart_{unique_id}.png"

            # Build chart for image rendering
            chart = self._build_chart_for_image(**kwargs)
            chart.render(tmp_html)

            make_snapshot(snapshot, tmp_html, tmp_png)

            with open(tmp_png, "rb") as f:
                img_base64 = base64.b64encode(f.read()).decode("utf-8")

            # Clean up temp files
            os.remove(tmp_html)
            os.remove(tmp_png)

            return img_base64

        except Exception as e:
            raise RuntimeError(f"Error rendering base64: {str(e)}")

    def render_png(self, output_path: str = None, image_name: str = "chart.png", **kwargs):
        """Render chart as PNG file - common implementation"""
        try:
            output_dir = output_path or os.getcwd()
            os.makedirs(output_dir, exist_ok=True)

            image_path = os.path.join(output_dir, image_name)
            html_path = image_path.rsplit(".", 1)[0] + ".html"

            chart = self._build_chart_for_image(**kwargs)
            chart.render(html_path)

            make_snapshot(snapshot, html_path, image_path)
            os.remove(html_path)

        except Exception as e:
            raise RuntimeError(f"Error rendering PNG: {str(e)}")

    def get_common_global_opts(self, include_axis: bool = True, include_toolbox: bool = True, include_datazoom: bool = True):
        """Your existing method - unchanged"""
        opts_dict = {
            "title_opts": opts.TitleOpts(title=self.chart_model.title.upper() if getattr(self.chart_model, "show_title", True) else ""),
            "legend_opts": opts.LegendOpts(is_show=self.chart_model.show_legend, pos_top="20px"),
            "tooltip_opts": opts.TooltipOpts(is_show=self.chart_model.show_tooltip)
        }

        if include_axis:
            opts_dict.update({
                "xaxis_opts": opts.AxisOpts(
                    is_show=self.chart_model.show_x_axis,
                    axislabel_opts=opts.LabelOpts(is_show=getattr(self.chart_model, "show_x_label", True)),
                    splitline_opts=opts.SplitLineOpts(is_show=getattr(self.chart_model, "show_grid", False))
                ),
                "yaxis_opts": opts.AxisOpts(
                    is_show=self.chart_model.show_y_axis,
                    axislabel_opts=opts.LabelOpts(is_show=getattr(self.chart_model, "show_y_label", True)),
                    splitline_opts=opts.SplitLineOpts(is_show=getattr(self.chart_model, "show_grid", False))
                )
            })

        if include_toolbox:
            opts_dict["toolbox_opts"] = opts.ToolboxOpts(
                is_show=True,
                feature={
                    "magicType": {
                        "show": True,
                        "title": ["Biểu đồ đường", "Biểu đồ cột", "Xếp chồng"],
                        "type": ["line", "bar", "stack"]
                    },
                    "saveAsImage": {"show": True, "title": "Tải xuống biểu đồ"}
                }
            )

        if include_datazoom:
            opts_dict["datazoom_opts"] = [opts.DataZoomOpts(), opts.DataZoomOpts(type_="inside")]

        return opts_dict

    def extend_axes(self, chart: Any, extend_x: bool = True, extend_y: bool = True):
        """Your existing method - unchanged"""
        if extend_y:
            chart.extend_axis(
                yaxis=opts.AxisOpts(
                    name="label Y",
                    type_="value",
                    offset=80,
                    position="right",
                    axislabel_opts=opts.LabelOpts(formatter="{value} ml")
                )
            )
        if extend_x:
            chart.extend_axis(
                xaxis=opts.AxisOpts(
                    name="label X",
                    type_="value",
                    position="bottom"
                )
            )