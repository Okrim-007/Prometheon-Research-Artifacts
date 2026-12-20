class HTMLResponse:
    def __init__(self, status_code, content_type, body):
        self.status_code = status_code
        self.content_type = content_type
        self.body = body

def create_html_response(status_code=200, body=""):
    return HTMLResponse(status_code, "text/html; charset=utf-8", body)
