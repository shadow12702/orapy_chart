from pyecharts.charts import Line
from pyecharts import options as opts
from orapy_chart.charts.base_chart import BaseChart

class LineChart(BaseChart):
    """Your existing LineChart - minimal changes"""

    def _chart_data(self):
        """Your existing method - unchanged"""
        new_df = (
            self.data.groupby(self.chart_model.x_axis)[self.chart_model.y_axis]
            .sum()
            .reset_index()
        )

        if (
            isinstance(self.chart_model.x_axis, str)
            or len(self.chart_model.x_axis) == 1
        ):
            x_key = (
                self.chart_model.x_axis[0]
                if isinstance(self.chart_model.x_axis, list)
                else self.chart_model.x_axis
            )
            categories = new_df[x_key].astype(str).to_list()
        else:
            categories = (
                new_df[self.chart_model.x_axis]
                .astype(str)
                .agg(" - ".join, axis=1)
                .to_list()
            )

        return new_df, categories

    def _build_line_chart(self, horizontal=False, for_image=False, render_path: str = None) -> Line:
        """Your existing method - unchanged"""
        line = Line(
            init_opts=opts.InitOpts(
                width="90%" if for_image else "100%",
                height=f"{self.chart_model.size.height}px",
            )
        )
        new_df, categories = self._chart_data()

        line.add_xaxis(categories)
        for column in self.chart_model.y_axis:
            line.add_yaxis(
                column,
                new_df[column].to_list(),
                is_symbol_show=False,
                label_opts=opts.LabelOpts(is_show=False),
            )

        if horizontal:
            line.reversal_axis()

        opts_dict = self.get_common_global_opts(
            include_axis=not for_image,
            include_datazoom=not for_image,
            include_toolbox=not for_image,
        )

        if for_image:
            opts_dict["datazoom_opts"] = [opts.DataZoomOpts(is_show=False)]

        line.set_global_opts(**opts_dict)
        self.extend_axes(line)

        if for_image and render_path:
            line.render(render_path)

        return line

    def render(self, horizontal=False):
        """Your existing method - unchanged"""
        try:
            line = self._build_line_chart(horizontal=horizontal, for_image=False)
            self.html = line.render_embed()
            return self.html
        except Exception as e:
            raise RuntimeError(f"Error rendering HTML: {str(e)}")

    def render_base64(self, horizontal=False):
        """Your existing method - adapted to use base class"""
        return super().render_base64(horizontal=horizontal)

    def render_png(self, output_path: str = None, image_name: str = "chart.png", horizontal=False):
        """Your existing method - adapted to use base class"""
        return super().render_png(output_path=output_path, image_name=image_name, horizontal=horizontal)

    def _build_chart_for_image(self, horizontal=False, **kwargs):
        """Implementation for base class image rendering"""
        return self._build_line_chart(horizontal=horizontal, for_image=True)