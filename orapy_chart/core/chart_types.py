from enum import Enum

class ChartType(Enum):
    """Chart types based on your existing system"""
    LINE = "line"
    BAR = "bar"
    PIE = "pie"

def get_chart_class(chart_type: str):
    """Get chart class by string type - maintains backward compatibility"""
    # Import here to avoid circular imports
    from orapy_chart.charts.line_chart import LineChart
    from orapy_chart.charts.bar_chart import BarChart
    from orapy_chart.charts.pie_chart import PieChart
    
    # Chart registry - equivalent to your original echart.py charts dict
    CHART_REGISTRY = {
        ChartType.LINE.value: LineChart,
        ChartType.BAR.value: BarChart,
        ChartType.PIE.value: PieChart,
        "line": LineChart,
        "bar": BarChart,
        "pie": PieChart,
    }
    
    chart_type_lower = chart_type.lower()
    if chart_type_lower not in CHART_REGISTRY:
        raise ValueError(f"Unsupported chart type: {chart_type}")
    
    return CHART_REGISTRY[chart_type_lower]