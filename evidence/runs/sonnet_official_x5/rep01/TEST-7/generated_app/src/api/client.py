import urllib.request
import urllib.error
import json

class ApiClient:
    def __init__(self):
        pass
    
    def fetch(self, url, method='GET', headers=None, body=None):
        try:
            req_headers = headers if headers else {}
            
            data = None
            if body:
                data = body.encode('utf-8')
                if 'Content-Type' not in req_headers:
                    req_headers['Content-Type'] = 'application/json'
            
            request = urllib.request.Request(
                url,
                data=data,
                headers=req_headers,
                method=method
            )
            
            with urllib.request.urlopen(request, timeout=30) as response:
                status_code = response.getcode()
                response_data = response.read().decode('utf-8')
                
                return {
                    'success': True,
                    'status_code': status_code,
                    'data': response_data,
                    'error': None
                }
        
        except urllib.error.HTTPError as e:
            error_body = ''
            try:
                error_body = e.read().decode('utf-8')
            except:
                pass
            
            return {
                'success': False,
                'status_code': e.code,
                'data': error_body,
                'error': f'HTTP {e.code}: {e.reason}'
            }
        
        except urllib.error.URLError as e:
            return {
                'success': False,
                'status_code': None,
                'data': None,
                'error': f'URL Error: {str(e.reason)}'
            }
        
        except Exception as e:
            return {
                'success': False,
                'status_code': None,
                'data': None,
                'error': f'Error: {str(e)}'
            }
