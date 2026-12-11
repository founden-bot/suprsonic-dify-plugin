# Privacy Policy: Suprsonic plugin for Dify

This plugin connects a Dify workspace to the Suprsonic API (https://suprsonic.ai), operated by O-mega Enterprise, Inc.

## What the plugin sends

When a Suprsonic tool runs, the plugin sends that tool's inputs to `https://suprsonic.ai` over HTTPS, with the API key
saved in the plugin's authorization. Depending on the tool, inputs can be a search query, a web page address, a domain,
a company name, a person's first and last name with a company domain (Find a work email), an email address (Verify an
email address), a phone number (Validate a phone number), a text prompt (Generate an image, Text to speech) or an audio
or video link (Transcribe).

## What the plugin stores

Nothing. The plugin keeps no data, logs no inputs or answers, and sends nothing to any other party. The API key is
stored by Dify as an encrypted credential, as for every plugin.

## What Suprsonic does with a call

Suprsonic passes each call's inputs to the provider that answers that capability (for example a search engine results
provider, a scraping provider, an enrichment data provider, or a speech or image model) and returns the answer. It
records each call's capability, status, credits and timing for billing and support. Suprsonic's own privacy policy is at
https://suprsonic.ai/privacy.

## Personal data

Find a work email, Verify an email address and Validate a phone number process personal data that the user supplies or
asks about. Use them only where you have a lawful basis to do so.

## Contact

support@suprsonic.ai
