import pandas as pd
from pyecharts.charts import Pie
from pyecharts import options as opts
from orapy_chart.charts.base_chart import BaseChart

class PieChart(BaseChart):
    """Your existing PieChart - adapted for library (removed socketio)"""

    def _prepare_chart_data(self, threshold: float = 0.05, group_other_name: str = "Others"):
        """Your existing method - unchanged"""
        if len(self.chart_model.y_axis) != 1:
            raise ValueError("Pie chart requires exactly one y_axis (value).")

        value_col = self.chart_model.y_axis[0]
        working_df = self.data.copy()

        if len(self.chart_model.x_axis) == 1:
            category_col = self.chart_model.x_axis[0]
            grouped_df = working_df.groupby(category_col)[value_col].sum().reset_index()
        else:
            category_col = "_combined_key"
            working_df[category_col] = working_df[self.chart_model.x_axis].astype(str).agg(" - ".join, axis=1)
            grouped_df = working_df.groupby(category_col)[value_col].sum().reset_index()

        total = grouped_df[value_col].sum()
        grouped_df["_percentage"] = grouped_df[value_col] / total

        mask = grouped_df["_percentage"] < threshold
        others_value = grouped_df.loc[mask, value_col].sum()
        if others_value > 0:
            grouped_df = grouped_df.loc[~mask]
            others_df = pd.DataFrame({
                category_col: [group_other_name],
                value_col: [others_value]
            })
            grouped_df = pd.concat([grouped_df, others_df], ignore_index=True)

        data_present = grouped_df[[category_col, value_col]].values.tolist()
        return data_present

    def _build_pie_chart(self, data_present, donut=False, show_label=False, for_image=False, render_path: str = None) -> Pie:
        """Your existing method - unchanged"""
        pie = Pie(init_opts=opts.InitOpts(
            width="80%" if for_image else "100%",
            height=f"{self.chart_model.size.height}px"
        ))

        pie.add(
            series_name="",
            data_pair=data_present,
            radius=["40%", "75%"] if donut else "55%",
            label_opts=opts.LabelOpts(
                is_show=show_label,
                formatter="{b}: {d}%"
            )
        )

        pie.set_colors([
            '#BF9924', '#F2CC0F', '#F2A30F', '#D97D0D', '#733F12',
            '#7F6A51', '#FFB156', '#FFD4A2', '#7F582B', '#CCAA82'
        ])

        opts_dict = self.get_common_global_opts(
            include_axis=False,
            include_datazoom=False,
            include_toolbox=False
        )

        opts_dict["legend_opts"] = opts.LegendOpts(
            is_show=self.chart_model.show_legend,
            type_="scroll",
            pos_left="80%",
            orient="vertical"
        )

        pie.set_global_opts(**opts_dict)

        if for_image and render_path:
            pie.render(render_path)

        return pie

    def render(self, threshold: float = 0.05, donut: bool = False,
                group_other_name: str = "Others", show_label: bool = False):
        """Your existing method - adapted (removed socketio)"""
        try:
            data_present = self._prepare_chart_data(threshold, group_other_name)
            pie = self._build_pie_chart(data_present, donut=donut, show_label=show_label, for_image=False)

            self.html = pie.render_embed()
            return self.html

        except Exception as e:
            # Removed socketio - you can add custom error handling or logging here
            print(f"[PieChart Error] {str(e)}")
            self.html = ""
            return self.html

    def render_base64(self, threshold: float = 0.05, donut: bool = False,
                    group_other_name: str = "Others", show_label: bool = False):
        """Your existing method - adapted to use base class"""
        return super().render_base64(threshold=threshold, donut=donut, group_other_name=group_other_name, show_label=show_label)

    def render_png(self, output_path: str = None, image_name: str = 'chart.png',
                threshold: float = 0.05, donut: bool = False,
                group_other_name: str = "Others", show_label: bool = False):
        """Your existing method - adapted to use base class"""
        return super().render_png(output_path=output_path, image_name=image_name, 
                                  threshold=threshold, donut=donut, group_other_name=group_other_name, show_label=show_label)

    def _build_chart_for_image(self, threshold=0.05, donut=False, group_other_name="Others", show_label=False, **kwargs):
        """Implementation for base class image rendering"""
        data_present = self._prepare_chart_data(threshold, group_other_name)
        return self._build_pie_chart(data_present, donut=donut, show_label=show_label, for_image=True)