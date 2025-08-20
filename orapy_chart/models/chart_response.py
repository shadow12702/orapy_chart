from pydantic import BaseModel
from orapy_chart.models.chart_model import ChartModel

class ChartResponse(BaseModel):
    chart_model: ChartModel
    data: list