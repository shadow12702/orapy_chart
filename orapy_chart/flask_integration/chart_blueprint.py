import pandas as pd
from pathlib import Path
from flask import json, render_template, request, jsonify
from orapy_chart.flask_integration.base_blueprint import BaseBlueprint
from orapy_chart.flask_integration.chart_service import ChartService
from orapy_chart.core.chart_factory import ChartFactory
from orapy_chart.models.chart_response import ChartResponse
from orapy_chart.models.chart_model import ChartModel

class ChartBlueprint(BaseBlueprint):
    """Converted from your existing ChartRoute class"""
    
    def __init__(self, url_prefix='/echarts', template_folder=None):
        # Set default template folder relative to this file if not provided
        if template_folder is None:
            template_folder = f"{Path(__file__).parent.parent}/templates"
            
        super().__init__(
            name='echart',
            import_name=__name__,
            url_prefix=url_prefix,
            template_folder=template_folder
        )
        self.chart_service = ChartService()
        self.register_routes()
    
    def register_error_handlers(self):
        """Your existing error handlers"""
        @self.errorhandler(404)
        def handle_404(e):
            return "Chart not found", 404
    
    def register_after_request(self):
        """Your existing after request handler"""
        @self.after_request
        def log_chart_response(response):
            print(f'[ChartRoute] {request.method} {request.path} => {response.status}')
            return response
        
    def register_routes(self):
        """Register chart-specific routes - your existing logic"""
        
        @self.route("/<chart_id>", methods=['POST', 'GET'])
        def show_echart_detail(chart_id):
            """Show echart chart - your existing method"""
            try:
                db_request_data = json.loads(request.form.get('database'))
                chart_type = request.form.get('chart', '')
                endpoint = request.form.get('link', '')
                
                chart_response = self.chart_service.get_chart_data(endpoint, db_request_data, chart_type)
                
                if chart_response.status_code == 200:
                    ds_json = chart_response.json()
                    if ds_json:
                        ds_json["chart_model"]["id"] = chart_id 
                        chart_info = ChartResponse(**ds_json)
                        
                        # Create chart model
                        chart_model = self._create_chart_model(chart_id, chart_info)
                        df = pd.DataFrame(chart_info.data)
                        
                        # Render appropriate chart based on type
                        html = self._render_chart(chart_info.chart_model.type, chart_model, df)
                        return render_template("chart_detail.html", graph_html=html, title=chart_model.title)
                
                return render_template("error.html", title="Error: No chart data found")
                
            except Exception as e:
                print(f"Error showing chart {chart_id}: {e}")
                return render_template("error.html", title=f"Error: {str(e)}")
        
        @self.route("/api/generate", methods=['POST'])
        def generate_chart_api():
            """New API endpoint for programmatic chart generation"""
            try:
                data = request.get_json()
                chart_type = data.get('chart_type')
                chart_model_data = data.get('chart_model')
                chart_data = data.get('data', [])
                render_options = data.get('options', {})
                
                # Create chart model and dataframe
                chart_model = ChartModel(**chart_model_data)
                df = pd.DataFrame(chart_data)
                
                # Create and render chart
                chart = ChartFactory.create_chart(chart_type, chart_model, df)
                
                # Return HTML or base64 based on request
                output_format = data.get('format', 'html')
                if output_format == 'base64':
                    result = chart.render_base64(**render_options)
                    return jsonify({'success': True, 'base64': result})
                else:
                    result = chart.render(**render_options)
                    return jsonify({'success': True, 'html': result})
                
            except Exception as e:
                return jsonify({'success': False, 'error': str(e)}), 400
        
        @self.route("/api/types", methods=['GET'])
        def get_chart_types():
            """Get available chart types"""
            from orapy_chart.core.chart_types import ChartType
            return jsonify({
                'chart_types': [chart_type.value for chart_type in ChartType]
            })
    
    def _create_chart_model(self, chart_id, chart_info: ChartResponse):
        """Your existing method - now with proper imports"""
        return ChartModel(
            id=chart_id,
            type=chart_info.chart_model.type,
            title=chart_info.chart_model.title,
            x_axis=chart_info.chart_model.x_axis,
            y_axis=chart_info.chart_model.y_axis,
            show_legend=chart_info.chart_model.show_legend,
            show_grid=chart_info.chart_model.show_grid,
            show_tooltip=chart_info.chart_model.show_tooltip,
            show_x_axis=chart_info.chart_model.show_x_axis,
            show_y_axis=chart_info.chart_model.show_y_axis,
            show_x_label=chart_info.chart_model.show_x_label,
            show_y_label=chart_info.chart_model.show_y_label,
            size=chart_info.chart_model.size
        )
    
    def _render_chart(self, chart_type_str, chart_model, df):
        """Your existing method - adapted to use factory"""
        chart = ChartFactory.create_chart(chart_type_str, chart_model, df)
        
        if chart_type_str == "line":
            return chart.render(horizontal=False)
        elif chart_type_str == "bar":
            return chart.render(horizontal=False, show_label=False)
        elif chart_type_str == "pie":
            return chart.render(donut=True)
        else:
            raise ValueError(f"Unsupported chart type: {chart_type_str}")