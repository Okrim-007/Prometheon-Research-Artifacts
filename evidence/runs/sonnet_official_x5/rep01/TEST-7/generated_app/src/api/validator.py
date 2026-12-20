import re
from urllib.parse import urlparse

class ConfigValidator:
    def __init__(self):
        pass
    
    def validate_url(self, url):
        if not url or not url.strip():
            return False, 'URL is required'
        
        try:
            result = urlparse(url)
            if not all([result.scheme, result.netloc]):
                return False, 'Invalid URL format'
            
            if result.scheme not in ['http', 'https']:
                return False, 'URL must use http or https'
            
            return True, ''
        except Exception as e:
            return False, f'Invalid URL: {str(e)}'
    
    def validate_method(self, method):
        valid_methods = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD', 'OPTIONS']
        
        if not method or not method.strip():
            return False, 'HTTP method is required'
        
        if method.upper() not in valid_methods:
            return False, f'Invalid HTTP method. Must be one of: {", ".join(valid_methods)}'
        
        return True, ''
    
    def validate_headers(self, headers_text):
        if not headers_text or not headers_text.strip():
            return True, '', {}
        
        try:
            lines = headers_text.strip().split('\n')
            headers = {}
            
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                
                if ':' not in line:
                    return False, f'Invalid header format: {line}', None
                
                key, value = line.split(':', 1)
                headers[key.strip()] = value.strip()
            
            return True, '', headers
        except Exception as e:
            return False, f'Error parsing headers: {str(e)}', None
    
    def validate_body(self, body_text, method):
        if not body_text or not body_text.strip():
            return True, ''
        
        if method.upper() in ['GET', 'HEAD']:
            return False, f'{method} requests should not have a body'
        
        return True, ''
    
    def validate_config(self, url, method, headers_text='', body=''):
        valid, msg = self.validate_url(url)
        if not valid:
            return False, msg, None
        
        valid, msg = self.validate_method(method)
        if not valid:
            return False, msg, None
        
        valid, msg, headers_dict = self.validate_headers(headers_text)
        if not valid:
            return False, msg, None
        
        valid, msg = self.validate_body(body, method)
        if not valid:
            return False, msg, None
        
        return True, '', headers_dict
