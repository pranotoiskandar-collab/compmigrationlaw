# Legal Clinic recordings

Easy mode and the Listen button play `clinic-<lang>-<question>.mp3` from this folder (lang `en` or `id`;
question ids as in `Q` in `site/legal-clinic/index.html`). A missing clip, or one that does not start within
3 seconds, falls back to the phone's own voice (`/assets/voice.js`). The script to read is in the project
files: accessibility/clinic-easy-mode-lines.md. Keep each clip under ~300 KB (mono MP3, 64 kbps is enough).
