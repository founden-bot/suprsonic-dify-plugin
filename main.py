from dify_plugin import DifyPluginEnv, Plugin

# A scrape in thorough mode or a deep research call can take over a minute (suprsonic_dify/client.py waits 120 s), so
# the daemon is allowed 180 s per request.
plugin = Plugin(DifyPluginEnv(MAX_REQUEST_TIMEOUT=180))

if __name__ == "__main__":
    plugin.run()
