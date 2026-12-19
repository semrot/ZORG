# MEGA ZORG integrations

## Included in the starter
- Python: workflow orchestration and local automation.
- FFmpeg: local vertical-video encoding.
- YouTube Data API: optional official upload after the owner configures Google OAuth.

## Optional free/local AI
A future adapter can connect to a locally hosted model runtime (for example, Ollama) on the user's own machine. This avoids per-request API fees but still uses local compute and requires the user to install and run the model. No model weights, credentials, or third-party repositories are copied into this project by default.

## Third-party code policy
Use maintained libraries through package managers and pin/review dependencies. Do not bulk-copy repositories. Before adding any third-party source code, check its license, maintenance status, security posture, and whether it actually improves the workflow.

## Secrets
Never commit Google OAuth client files, access tokens, API keys, cookies, or personal media. Keep private assets local unless the owner intentionally chooses to publish them.
