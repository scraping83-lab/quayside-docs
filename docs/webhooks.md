# Webhooks

Quayside can post a message with the preview link every time a preview starts.

## Setup

- Create an incoming webhook in your chat tool
- Add the URL to `quayside.yml` under `notifications`
- Push a branch and check the channel

## Notes

- Links expire when the preview server stops
- Retries are described in [Troubleshooting](troubleshooting.md)
