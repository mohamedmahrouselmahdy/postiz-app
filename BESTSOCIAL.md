# Best Social (بست سوشيال)

Fork of Postiz (AGPL-3.0) rebranded for The Best Technology. Publishes/schedules to Facebook Page, Instagram, YouTube, TikTok from our own developer apps. Arabic UI included (language menu, RTL).

## Run (free test instance)
1. Actions > "Build Best Social image" > Run workflow (free on public repo).
2. On a host with Docker: `docker compose -f docker-compose.bestsocial.yaml up -d`
3. Set MAIN_URL / FRONTEND_URL / NEXT_PUBLIC_BACKEND_URL to the public https URL (OAuth callbacks need https).

## Developer apps (own use, no App Review for Meta/YouTube)
- Meta app: FACEBOOK_APP_ID / FACEBOOK_APP_SECRET (Facebook Page + Instagram). Add owner as Admin/Tester.
- Google Cloud: YOUTUBE_CLIENT_ID / SECRET (YouTube Data API v3).
- TikTok: TIKTOK_CLIENT_ID / SECRET. Unaudited app = private posts only until TikTok audit.

## Facebook groups
No official API for posting to groups. Assisted flow only: prepare the post, remind, post by hand.

## Customer replies / WhatsApp
Use the Chatwoot fork (see its BESTSOCIAL.md).
