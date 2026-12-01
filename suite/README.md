Single entry point: one URL, two buttons (publish = Best Social/Postiz, inbox = Chatwoot). Installable as PWA.
Caveat: path-prefix proxying of Postiz/Chatwoot needs verification (both prefer own domain/subdomain). Safer: two subdomains (social. and inbox.) behind the same landing page. Verify on the test instance before relying on it.

## Wiring (planned, untested until hosted)
- Chatwoot -> n8n: Chatwoot Settings > Integrations > Webhooks, URL = n8n webhook `/webhook/chatwoot` (events: message_created, conversation_created).
- n8n -> Chatwoot: HTTP node with Chatwoot API token (reply, assign, label).
- n8n -> Postiz: Postiz public API (Settings > API key) to create/schedule posts from n8n.
- Postiz/Chatwoot -> n8n: leads and alerts to Google Form / WhatsApp template via n8n.
- Landing card /auto/ opens n8n. Path-prefix for n8n/Postiz/Chatwoot may need subdomains instead.
