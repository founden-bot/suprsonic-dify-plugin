"""Transcribe audio or a video link: POST /v1/audio/transcribe (written by integrations/dify/build.py from the API registry)."""

# Dify loads the one Tool subclass a tool file holds: import the module, so the base class is not a second one.
from suprsonic_dify import runner


class TranscribeAudioTool(runner.SuprsonicTool):
    method = 'POST'
    path = '/v1/audio/transcribe'
    text = 'transcript'
