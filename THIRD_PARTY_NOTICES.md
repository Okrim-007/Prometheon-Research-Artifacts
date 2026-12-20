# Third-party software

This repository contains no third-party software: no library, no interpreter, no browser, no ErgoAI and no XSB. The files of the
generated programs were searched for copyright and licence notices (none found) and consist of Python, HTML, CSS and JavaScript
written by the models, plus data files the programs wrote when they ran.

What you install yourself to use it:

| Software | Needed for | Licence |
|---|---|---|
| Python 3.11 | everything | PSF License 2.0 |
| ErgoAI 3.0 | `gate`, `knowledge_base/` | Apache License 2.0 |
| XSB (part of the ErgoAI installation) | `gate`, `knowledge_base/` | GNU Library General Public License 2.0 |
| Playwright 1.63.0; pyee 13.0.1; greenlet 3.5.6 | oracle of TEST-4 | Apache-2.0; MIT; MIT and PSF-2.0 |
| Google Chrome | oracle of TEST-4 | Google's terms of service |

Libraries of the generated programs, installed in the environments of the recorded evaluation (licence as stated by each package):

| Licence | Packages |
|---|---|
| MIT (or MIT-0) | annotated-doc, annotated-types, anthropic, anyio, blinker, cffi, charset-normalizer, docstring_parser, fastapi, h11, jiter, pip, pydantic, pydantic_core, PyJWT, setuptools, truststore, typing-inspection, urllib3 |
| BSD | click, Flask, httpcore2, httpx2, idna, itsdangerous, Jinja2, MarkupSafe, passlib, pycparser, pycryptodome and pycryptodomex (also public domain), starlette, uvicorn, Werkzeug |
| Apache-2.0 | bcrypt, opentelemetry-api, requests |
| Apache-2.0 or BSD-3-Clause | cryptography |
| MIT or Apache-2.0 | sniffio |
| MPL-2.0 | certifi |
| PSF-2.0 | typing_extensions |
