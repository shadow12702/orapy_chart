from typing import Optional
from orapy_chart.flask_integration.request_handler import RequestHandler, RequestConfig, default_request_handler

class ChartService:
    """Chart service for getting data from endpoints - adapted from your chart_service.py"""
    
    def __init__(self, request_handler: RequestHandler = None):
        self.request_handler = request_handler or default_request_handler
    
    def get_chart_data(self, endpoint: str, db_request_data: dict, chart_type: str = ''):
        """
        Get chart data from the server - your existing logic with configurable RequestHandler
        """
        if not endpoint:
            raise ValueError("Endpoint cannot be empty")
        if not db_request_data:
            raise ValueError("Database request cannot be empty")
        
        _data_request = db_request_data.copy()
        if chart_type:
            _data_request["metric_type"] = chart_type
        
        endpoint_url = f"{endpoint}?is_cdb={_data_request.get('is_cdb', False)}"
        
        return self.request_handler.post(endpoint_url, data=_data_request, headers={"Content-Type": "application/json"})

# For backward compatibility with your existing code
def get_chart_data(endpoint: str, db_request, chart_type: str = ''):
    """Backward compatible function - uses default RequestHandler"""
    db_request_data = db_request.model_dump() if hasattr(db_request, 'model_dump') else db_request
    service = ChartService()
    return service.get_chart_data(endpoint, db_request_data, chart_type)