from datetime import datetime
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from src.models.api_configuration import ApiConfiguration
from src.models.fetched_data import FetchedData


class ApiService:
    """HTTP client for fetching data from external API."""
    
    def fetch_data(self, config: ApiConfiguration) -> FetchedData:
        """Fetch data from the configured API endpoint."""
        timestamp = datetime.now()
        
        try:
            request = Request(config.api_url)
            
            if config.api_key:
                request.add_header('Authorization', f'Bearer {config.api_key}')
            
            request.add_header('User-Agent', 'API-Fetcher/1.0')
            
            with urlopen(request, timeout=config.timeout_seconds) as response:
                status_code = response.status
                body = response.read().decode('utf-8')
                
                return FetchedData(
                    id=None,
                    timestamp=timestamp,
                    url=config.api_url,
                    status_code=status_code,
                    response_body=body,
                    error_message=None
                )
        
        except HTTPError as e:
            body = e.read().decode('utf-8') if e.fp else ''
            return FetchedData(
                id=None,
                timestamp=timestamp,
                url=config.api_url,
                status_code=e.code,
                response_body=body,
                error_message=f'HTTP Error {e.code}: {e.reason}'
            )
        
        except URLError as e:
            return FetchedData(
                id=None,
                timestamp=timestamp,
                url=config.api_url,
                status_code=0,
                response_body='',
                error_message=f'URL Error: {str(e.reason)}'
            )
        
        except Exception as e:
            return FetchedData(
                id=None,
                timestamp=timestamp,
                url=config.api_url,
                status_code=0,
                response_body='',
                error_message=f'Error: {str(e)}'
            )
