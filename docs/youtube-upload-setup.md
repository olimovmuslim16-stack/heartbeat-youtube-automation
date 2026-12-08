# YouTube Upload Integration Setup

This repository can prepare a safe upload workflow, but it cannot publish until the channel owner completes Google OAuth setup.

## One-time setup
1. In Google Cloud Console, create/select a project.
2. Enable **YouTube Data API v3**.
3. Configure the OAuth consent screen for the Google account that owns the channel.
4. Create an OAuth 2.0 Desktop application credential.
5. Generate a refresh token for the channel owner using a trusted local OAuth flow.
6. In this GitHub repository, open **Settings → Secrets and variables → Actions** and add:
   - `YOUTUBE_CLIENT_ID`
   - `YOUTUBE_CLIENT_SECRET`
   - `YOUTUBE_REFRESH_TOKEN`

Never paste these values into chat, commit them to the repository, or put them in a public file.

## Publishing requirements
- Put a reviewed MP4 in the workflow's expected input location or provide it as a workflow artifact.
- Provide the approved title, description, tags, category, and privacy status.
- Confirm the video's audience setting before publishing.
- Start with a private test upload. Change to public only after checking the result.

## Current status
The repository does not yet have Google OAuth secrets or an upload script. No video can be published until those are configured. The workflow is intentionally manual; it does not publish automatically on a timer.
