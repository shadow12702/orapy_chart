from orapy_chart.core.chart_types import ChartType, get_chart_class
from orapy_chart.models.chart_model import ChartModel
import pandas as pd

class ChartFactory:
    """Factory for creating chart instances"""
    
    @classmethod
    def create_chart(cls, chart_type_str: str, chart_model: ChartModel, data: pd.DataFrame):
        """Create chart instance - supports string types for backward compatibility"""
        chart_class = get_chart_class(chart_type_str)
        return chart_class(chart_model, data)
    
    @classmethod
    def create_chart_by_enum(cls, chart_type: ChartType, chart_model: ChartModel, data: pd.DataFrame):
        """Create chart instance by enum"""
        chart_class = get_chart_class(chart_type.value)
        return chart_class(chart_model, data)