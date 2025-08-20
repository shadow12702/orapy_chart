from pyecharts.charts import Bar
from pyecharts import options as opts
from orapy_chart.charts.base_chart import BaseChart

class BarChart(BaseChart):
    """Your existing BarChart - minimal changes"""

    def _prepare_chart_data(self):
        """Your existing method - unchanged"""
        new_df = self.data.groupby(self.chart_model.x_axis)[self.chart_model.y_axis].sum().reset_index()

        if len(self.chart_model.x_axis) == 1:
            categories = new_df[self.chart_model.x_axis[0]].astype(str).to_list()
        else:
            categories = new_df[self.chart_model.x_axis].astype(str).agg(" - ".join, axis=1).to_list()

        return new_df, categories

    def _build_bar_chart(self, horizontal=False, show_label=False, for_image=False, render_path: str = None) -> Bar:
        """Your existing method - unchanged"""
        bar = Bar(init_opts=opts.InitOpts(
            width="90%" if for_image else "100%",
            height=f"{self.chart_model.size.height}px"
        ))

        new_df, categories = self._prepare_chart_data()

        bar.add_xaxis(categories)
        for column in self.chart_model.y_axis:
            bar.add_yaxis(column, new_df[column].to_list(), label_opts=opts.LabelOpts(is_show=show_label))

        if horizontal:
            bar.reversal_axis()

        opts_dict = self.get_common_global_opts(
            include_axis=not for_image,
            include_datazoom=not for_image,
            include_toolbox=not for_image
        )

        if for_image:
            opts_dict["datazoom_opts"] = [opts.DataZoomOpts(is_show=False)]

        bar.set_global_opts(**opts_dict)
        bar.set_colors(['#009953', '#00F284', '#F2B950', '#F28444', '#F2D8CE'])

        self.extend_axes(bar)

        if for_image and render_path:
            bar.render(render_path)

        return bar

    def render(self, horizontal=False, show_label: bool = False):
        """Your existing method - unchanged"""
        try:
            bar = self._build_bar_chart(horizontal=horizontal, show_label=show_label, for_image=False)

            bar.add_js_funcs(
                f"""
                var chartDom = document.getElementById('{bar.chart_id}');
                var chartInstance = echarts.getInstanceByDom(chartDom);
                chartInstance.on('magictypechanged', function(params) {{
                    if (params.currentType === 'line') {{
                        const option = chartInstance.getOption();
                        if (option.series) {{
                            option.series.forEach(series => {{
                                series.symbol = 'none';
                            }});
                            chartInstance.setOption(option);
                        }}
                    }}
                }});
                """
            )

            self.html = bar.render_embed()
            return self.html
        except Exception as e:
            raise RuntimeError(f"Error rendering HTML (BarChart): {str(e)}")

    def render_base64(self, horizontal=False, show_label: bool = False):
        """Your existing method - adapted to use base class"""
        return super().render_base64(horizontal=horizontal, show_label=show_label)

    def render_png(self, output_path: str = None, image_name: str = 'chart.png', horizontal=False, show_label: bool = False):
        """Your existing method - adapted to use base class"""
        return super().render_png(output_path=output_path, image_name=image_name, horizontal=horizontal, show_label=show_label)

    def _build_chart_for_image(self, horizontal=False, show_label=False, **kwargs):
        """Implementation for base class image rendering"""
        return self._build_bar_chart(horizontal=horizontal, show_label=show_label, for_image=True)