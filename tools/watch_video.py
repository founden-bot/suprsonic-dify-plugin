"""Watch a video (frames and transcript): POST /v1/video/watch (written by integrations/dify/build.py from the API registry)."""

# Dify loads the one Tool subclass a tool file holds: import the module, so the base class is not a second one.
from suprsonic_dify import runner


class WatchVideoTool(runner.SuprsonicTool):
    method = 'POST'
    path = '/v1/video/watch'
    text = 'transcript'
