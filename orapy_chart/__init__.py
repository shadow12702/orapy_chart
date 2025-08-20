"""OrapyChart Package - Based on your existing chart system"""

# Core functionality
from orapy_chart.core.chart_types import ChartType, get_chart_class
from orapy_chart.core.chart_factory import ChartFactory

# Flask integration
from orapy_chart.flask_integration.chart_blueprint import ChartBlueprint
from orapy_chart.flask_integration.chart_service import ChartService
from orapy_chart.flask_integration.request_handler import RequestHandler, RequestConfig

# Models
from orapy_chart.models.chart_model import ChartModel, ChartSize
from orapy_chart.models.chart_response import ChartResponse

# Chart classes for direct usage
from orapy_chart.charts.line_chart import LineChart
from orapy_chart.charts.bar_chart import BarChart
from orapy_chart.charts.pie_chart import PieChart

# Backward compatibility - equivalent to your original echart.py
charts = {
    "ChartModel": ChartModel,
    "LineChart": LineChart,
    "BarChart": BarChart,
    "PieChart": PieChart,
}

__all__ = [
    'ChartType',
    'ChartFactory',
    'ChartBlueprint', 
    'ChartService',
    'RequestHandler',
    'RequestConfig',
    'ChartModel',
    'ChartSize',
    'ChartResponse',
    'LineChart',
    'BarChart', 
    'PieChart',
    'charts',  # For backward compatibility
    'get_chart_class'
]

__version__ = '1.0.0'