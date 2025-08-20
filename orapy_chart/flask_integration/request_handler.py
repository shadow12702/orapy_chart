import requests
from flask import request
from typing import Optional, Dict, Any

class RequestConfig:
    """Configuration for request handling"""
    def __init__(self, api_url: str = "", version: str = "", auth_cookie_name: str = "token"):
        self.api_url = api_url
        self.version = version
        self.auth_cookie_name = auth_cookie_name

class RequestHandler:
    """Your existing RequestHandler - adapted for library use"""
    
    def __init__(self, config: RequestConfig = None):
        self.config = config or RequestConfig()

    def _get_auth_headers(self, headers: dict = None) -> dict:
        """Get headers with authentication token"""
        headers = headers or {}
        if self.config.auth_cookie_name:
            token = request.cookies.get(self.config.auth_cookie_name)
            if token:
                headers.update({'Authorization': f"Bearer {token}"})
        return headers

    def _build_url(self, endpoint: str) -> str:
        """Build full URL from endpoint"""
        if self.config.api_url and self.config.version:
            return f'{self.config.api_url}/{self.config.version}{endpoint}'
        return endpoint

    def post(self, endpoint: str, data=None, headers: dict = None, files=None, is_json=True):
        """Your existing post method - adapted"""
        try:
            headers = self._get_auth_headers(headers)
            url = self._build_url(endpoint)

            if files:
                response = requests.post(url, data=data, files=files, headers=headers)
            else:
                if is_json:
                    response = requests.post(url, json=data, headers=headers)
                else:
                    response = requests.post(url, data=data, headers=headers)

            return response
        except Exception as ex:
            raise ex
        
    def get(self, endpoint: str, headers: dict = None):
        """Your existing get method - adapted"""
        try:
            headers = self._get_auth_headers(headers)
            url = self._build_url(endpoint)
            response = requests.get(url, headers=headers)
            return response
        except Exception as ex:
            raise ex
    
    def put(self, endpoint: str, data=None, headers: dict = None):
        """Your existing put method - adapted"""
        try:
            headers = self._get_auth_headers(headers)
            url = self._build_url(endpoint)
            response = requests.put(url, json=data, headers=headers)
            return response
        except Exception as ex:
            raise ex
    
    def delete(self, endpoint: str, headers: dict = None):
        """Your existing delete method - adapted"""
        try:
            headers = self._get_auth_headers(headers)
            url = self._build_url(endpoint)
            response = requests.delete(url, headers=headers)
            return response
        except Exception as ex:
            raise ex

# Global instance for backward compatibility
default_request_handler = RequestHandler()