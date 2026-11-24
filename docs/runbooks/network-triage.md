# Runbook — FinanceTracker network diagnosis

Status: Initial procedure · Owner: Sarath with Codex · Updated: 2026-10-24

Last tested: 2026-10-24 by Codex, for the container DNS/TCP/SQL/HTTP checks below. Route-table commands, published host ports, TLS, and browser login are not yet verified. Milestone: [M01](../../progress/M01.md).

## Request path and vantage point

| Request originates in | Destination | Why |
|---|---|---|
| Browser on the development Mac | `http://localhost:5173` | Published frontend port |
| Browser on the development Mac | `http://localhost:8001` | Published API port; current frontend default |
| Backend container | `db:5432` | Compose service-name DNS; `localhost` here means the backend container |
| Backend container | `http://127.0.0.1:8000/health` | API listener inside its own container |

The browser executes frontend JavaScript on the user's machine. After cloud deployment, a browser URL containing `localhost:8001` would still point at that user's machine. External API routing, CORS, and HTTPS must be configured for that deployment.

## Diagnose in order

1. **Define the path.** Which process is making the request, to what name, port, scheme, and path? Record the symptom without secrets.
2. **DNS.** Resolve the name from that same environment. An unresolved Compose name in a host shell does not prove container DNS is broken.
3. **Route.** Once you have an address, inspect routing from the client environment. Linux uses `ip route get <address>`; macOS uses `route -n get <address>`. These route-table commands were not run during the initial baseline.
4. **TCP.** Connect with a short timeout. Refused and timeout require different hypotheses; neither by itself identifies a specific firewall rule.
5. **TLS, when using HTTPS.** Verify trust chain, hostname, validity, and SNI using the intended hostname. Do not bypass validation as a fix. The current local HTTP stack has no tested TLS endpoint.
6. **HTTP and dependency behavior.** Check status/body, Host header, path and auth. Then verify the application dependency separately: an open PostgreSQL port is not proof that an authenticated SQL query succeeds.

## Safe checks against the existing stack

Run from `/Users/sarathts/PycharmProjects/FinanceTracker`:

```sh
docker compose ps --all
docker compose config --services
docker compose exec -T backend python -c 'import socket; print(sorted({item[4][0] for item in socket.getaddrinfo("db", 5432, type=socket.SOCK_STREAM)})); connection = socket.create_connection(("db", 5432), timeout=3); connection.close(); print("Database TCP connected")'
docker compose exec -T backend python -c 'from sqlalchemy import text; from app.db.session import engine; connection = engine.connect(); print(connection.execute(text("SELECT 1")).scalar()); connection.close()'
docker compose exec -T backend python -c 'import urllib.request; response = urllib.request.urlopen("http://127.0.0.1:8000/health", timeout=5); print(response.status, response.read().decode())'
docker compose exec -T backend python -c 'import urllib.request; request = urllib.request.Request("http://frontend:5173/", headers={"Host": "localhost:5173"}); response = urllib.request.urlopen(request, timeout=5); print(response.status)'
```

The SQL query is read-only; SQLAlchemy uses the existing application's configuration without printing its connection URL. Its connection timeout follows the current driver configuration; the forthcoming triage tool must bound every probe explicitly. Avoid dumping `docker compose config` in full because interpolated configuration can contain secrets.

Initial expected results: three running services, DNS address returned, TCP connected, SQL result `1`, API HTTP `200`, frontend HTTP `200` with the allowed Host header. These checks do not perform login or mutate finance records.

## Interpret results

| Symptom | What the result supports | Next check |
|---|---|---|
| Name-resolution error | Resolver/name lookup failed before a connection | Name, resolver, client network, Compose service membership |
| Connection refused | Active rejection or no listener at that address/port | Correct port, bind address, service state, reject rules |
| TCP connect timeout | Handshake did not finish within the deadline | Route, packet loss, drop rules, destination availability; use packet capture if needed |
| Connection reset | A peer or intermediary sent a reset | Server/proxy logs, restart timing, protocol mismatch |
| Connected, then response hangs | Connection exists but response is delayed or absent | Application/dependency latency and read timeout; TLS may be involved depending on phase |
| TLS validation error | TLS negotiation/verification failed | Exact hostname, certificate validity, trust chain and SNI |
| HTTP 403 from Vite | HTTP request reached the server and was rejected | Response text and Host allowlist; do not classify this as TCP failure |
| HTTP 401 from a protected API route | HTTP endpoint requires authentication | Intended credentials/token handling without printing secrets |
| API health 200, dependency query fails | Process is alive but dependency readiness differs | Database reachability/authentication, connection pool, migrations and readiness implementation |

Today's concrete example: `http://frontend:5173/` from the backend produced `403` with a message rejecting hostname `frontend`. The same connection with `Host: localhost:5173` produced `200`. No configuration change was needed for the diagnosis; this does not establish that arbitrary internal hostnames should be allowed.

## Escalation and verification

Record the failing stage, vantage point, exact sanitized error, and time. Collect only the relevant service logs if needed, reviewing them for secrets and private records before sharing. Do not restart or recreate services merely because a probe failed. After a justified fix, repeat the same failing request and verify the original user path as well.

The automated `platform/scripts/net-triage.sh`, CIDR plan, TLS checks, and process/service checks remain M01 work; this runbook does not claim they have been delivered.
