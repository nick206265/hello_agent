# Project Update: Backend Routing Enhancement

**Date:** 2026-07-27

Implemented changes to serve the pure HTML questionnaire page at the root URL.

- Updated `app/main.py` to return `frontend/pure-html/index.html` using `FileResponse`.
- Modified the API router's root endpoint to `/welcome` to prevent route collision.
- Confirmed through manual requests that:
  - `GET /` serves the HTML page.
  - `GET /questions` continues to provide questionnaire data.
  - `POST /answers` successfully records submitted answers.

These updates complete the routing requirement while preserving all existing API functionality.