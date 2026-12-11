"""Website tech stack and WHOIS: POST /v1/sites/intel (written by integrations/dify/build.py from the API registry)."""

# Dify loads the one Tool subclass a tool file holds: import the module, so the base class is not a second one.
from suprsonic_dify import runner


class WebsiteIntelTool(runner.SuprsonicTool):
    method = 'POST'
    path = '/v1/sites/intel'
    text = None
