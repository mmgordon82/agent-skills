## Remediation (nginx and Caddy)

Fix the cause first: serve a build output directory, not the repo checkout, so `.git`, `.env`, compose files and lockfiles never sit under the web root. The path blocks below are a backstop. Start the CSP as `Content-Security-Policy-Report-Only` if you are unsure what it will break, then switch to enforcing.

nginx:

```nginx
server {
    listen 80;
    server_name example.com;
    return 301 https://example.com$request_uri;
}

server {
    listen 443 ssl;
    server_name example.com;
    # ssl_certificate / ssl_certificate_key ...

    # Add "; includeSubDomains" only after every subdomain serves HTTPS. "preload" is a separate decision.
    add_header Strict-Transport-Security "max-age=31536000" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    add_header Content-Security-Policy "default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'" always;

    # Dotfiles and VCS metadata (.git, .env, .npmrc, ...), keeping /.well-known/ public.
    # Regex locations match in order, so keep these before other regex locations.
    location ~ /\.(?!well-known/) {
        return 404;
    }
    location ~ /(docker-compose\.ya?ml|compose\.ya?ml|package(-lock)?\.json|pnpm-lock\.yaml|yarn\.lock|requirements\.txt|poetry\.lock|uv\.lock|go\.(mod|sum))$ {
        return 404;
    }

    location / {
        proxy_pass http://app:8000;
    }
}
```

`add_header` is inherited from the enclosing level only when the current level defines no `add_header` of its own. A `location` that adds any header must repeat the security headers.

Caddy (HTTP to HTTPS redirect is automatic; HSTS is not):

```caddyfile
example.com {
    header {
        # Add "; includeSubDomains" only after every subdomain serves HTTPS.
        Strict-Transport-Security "max-age=31536000"
        X-Content-Type-Options "nosniff"
        Referrer-Policy "strict-origin-when-cross-origin"
        Content-Security-Policy "default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'"
    }

    # Any path segment starting with "." except /.well-known/
    @dotfiles {
        path */.*
        not path /.well-known/*
    }
    respond @dotfiles 404

    @manifests path */docker-compose.yml */docker-compose.yaml */compose.yaml */compose.yml */package.json */package-lock.json */pnpm-lock.yaml */yarn.lock */requirements.txt */poetry.lock */uv.lock */go.mod */go.sum
    respond @manifests 404

    reverse_proxy app:8000
}
```

Cookie flags: set `Secure`, `HttpOnly` and `SameSite` in the app's session/cookie settings, not at the proxy. As a backstop, nginx 1.19.3+ can force them on proxied cookies with `proxy_cookie_flags ~ secure httponly samesite=lax;`.

Re-run the probes above after deploying and confirm the real responses changed.
