"""Find a work email: POST /v1/emails/find (written by integrations/dify/build.py from the API registry)."""

# Dify loads the one Tool subclass a tool file holds: import the module, so the base class is not a second one.
from suprsonic_dify import runner


class FindWorkEmailTool(runner.SuprsonicTool):
    method = 'POST'
    path = '/v1/emails/find'
    text = None
