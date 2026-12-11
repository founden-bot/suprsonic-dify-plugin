"""Enrich a company: POST /v1/companies/find (written by integrations/dify/build.py from the API registry)."""

# Dify loads the one Tool subclass a tool file holds: import the module, so the base class is not a second one.
from suprsonic_dify import runner


class EnrichCompanyTool(runner.SuprsonicTool):
    method = 'POST'
    path = '/v1/companies/find'
    text = None
