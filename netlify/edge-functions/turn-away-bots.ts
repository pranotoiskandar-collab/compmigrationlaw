// Turns away crawlers that use paid Netlify bandwidth but bring no readers.
//
// robots.txt already asks these crawlers to stay away, but some ignore it.
// Here they get a tiny 403 reply instead of a full page, so they cost almost
// no bandwidth. Search engines (Google, Bing, Baidu) and ChatGPT search
// (GPTBot, OAI-SearchBot, ChatGPT-User) are NOT on the list: they bring readers.
//
// Requests to vulnerability-scanner paths (/wp-admin, /.env, /.git ...) also
// get the tiny reply. The site has none of these files.
//
// To add a crawler: add part of its user-agent name to BLOCKED_AGENTS (any
// case) and the same name to the top group in site/robots.txt.

export const BLOCKED_AGENTS = [
  "ahrefsbot",
  "semrushbot",
  "mj12bot",
  "dotbot",
  "dataforseobot",
  "keenablebot",
  "meta-externalagent",
  "ccbot",
  "bytespider",
  "shapbot",
  "petalbot",
  "blexbot",
  "serpstatbot",
  "barkrowler",
];

const SCANNER_PATHS = /^\/(wp-admin|wp-login\.php|wp-content|wp-includes|xmlrpc\.php|\.env|\.git|phpmyadmin|vendor\/phpunit|cgi-bin)(\/|$)/i;

export function shouldBlock(userAgent: string | null, path: string): boolean {
  // robots.txt must stay readable for every crawler, or they cannot learn the rules.
  if (path === "/robots.txt") return false;
  if (SCANNER_PATHS.test(path)) return true;
  const ua = (userAgent || "").toLowerCase();
  return BLOCKED_AGENTS.some((name) => ua.includes(name));
}

export default (request: Request) => {
  const path = new URL(request.url).pathname;
  if (shouldBlock(request.headers.get("user-agent"), path)) {
    return new Response("Not available to automated crawlers. See /robots.txt\n", {
      status: 403,
      headers: { "content-type": "text/plain; charset=utf-8", "cache-control": "public, max-age=86400" },
    });
  }
  // Anything else: carry on to the normal page, unchanged.
};

export const config = {
  path: "/*",
  // Fonts, images and scripts are only fetched by browsers that already loaded a page.
  excludedPath: ["/assets/*", "/images/*", "/pagefind/*", "/sw.js", "/favicon.ico"],
};
