# Oak WebAdmin setup and access

Oak WebAdmin 0.1.1 is a self-hosted service for teams sharing PostgreSQL project libraries. Local SQLite projects work without it. If your team already has a service, skip to [Connect from Oak](#connect).

This example creates an `oak_projects` library, grants access to an `editors` group and checks the result with a regular member account. WebAdmin handles sign-in, permissions and database migrations. Oak reads and writes projects directly in PostgreSQL. Each workstation still needs access to the original media.

## Choose an installation method

[Open the v0.1.1 downloads](https://github.com/OakVideoEditorCommunity/oak-webadmin/releases/tag/v0.1.1). Run `uname -m` on the Linux server. Choose the architecture of that server, independently of the editor’s workstation.

| Environment | Files |
| --- | --- |
| New Docker Compose installation | compose.yaml and, for certificate mounts, compose.tls.yaml |
| Existing PostgreSQL 15 or later on x86_64 | oak-webadmin-linux-amd64 |
| Existing PostgreSQL 15 or later on aarch64 or arm64 | oak-webadmin-linux-arm64 |

### Start with Docker Compose

Download `compose.yaml` and `SHA256SUMS` from the same release to an empty directory. Verify the file, then create a private `.env` file. Replace `db.example.com` with the database hostname reachable from editing workstations.

```bash
grep '  compose.yaml$' SHA256SUMS | sha256sum -c - || exit 1
umask 077
test -e .env || printf 'POSTGRES_PASSWORD=%s\nOAK_PUBLIC_HOST=db.example.com\n' "$(openssl rand -hex 32)" > .env
```

Compose publishes ports for WebAdmin and PostgreSQL 17 on the host. Restrict ports 8632 and 5432 to a trusted network before starting. Check the hostname in `.env`, then run the following commands.

```bash
docker compose pull
docker compose up -d --no-build
docker compose ps
docker compose logs web
```

Find the one-time setup token in the logs. It expires after 24 hours. In the wizard, use `postgres` as the database host, `5432` as the internal port and `postgres` as the user. Read the password from `.env`. Changing the file does not reset the password on an existing database volume.

### Use an existing PostgreSQL server

The Linux executable includes the web interface. This example uses a dedicated service account and a PostgreSQL server on the same machine. Download the matching executable and checksum file. The PostgreSQL administrator needs permission to create roles and databases.

```bash
bin=oak-webadmin-linux-amd64
grep "  $bin$" SHA256SUMS | sha256sum -c - || exit 1
chmod +x "$bin"
export OAK_PG_HOST=127.0.0.1 OAK_PG_PORT=5432 OAK_PG_ADMIN_USER=postgres
read -rsp 'PostgreSQL password: ' OAK_PG_ADMIN_PASSWORD
export OAK_PG_ADMIN_PASSWORD
./"$bin" --data ./oak-data --host 127.0.0.1 --port 8632
```

For ARM64, change the first line to `bin=oak-webadmin-linux-arm64`. Leave the terminal open and connect locally or through SSH port forwarding. If the page stalls while connecting to the console, check that you specified `OAK_PG_HOST` on first launch and that WebAdmin can sign in to PostgreSQL. Environment variables override the configuration file.

## Complete initial setup

Open `/setup` on the service, for example `http://127.0.0.1:8632/setup`. Use **Language** at the top right to switch without losing form entries. Version 0.1.1 supports English, Simplified Chinese, Japanese, German, French, Spanish, Portuguese and Russian. The first visit follows browser preferences. The browser remembers a manual selection.

[![Database and TLS fields in the initial setup wizard](/webadmin-setup-en-US.png)](/webadmin-setup-en-US.png)

1. **Database connection**. Enter the one-time token, the database address as seen by WebAdmin and the PostgreSQL administrator credentials. Match the TLS mode to your deployment. For Compose, use the internal host above.
2. **Project library**. Name the first database `oak_projects`. For the client connection, supply a host and port reachable from the workstations, for example `db.example.com:5432`. A remote workstation cannot reach the server via its loopback address or internal container name.
3. **Administrator**. Choose the first team administrator account and a separate sign-in password. Click **Finish Initialization**. Team credentials are independent of Oak website administration.

Open **Databases** and check that `oak_projects` is **Ready**. The service’s `/api/v1/health` endpoint should return 200. Configure HTTPS and set `OAK_SECURE_COOKIES=true` before offering access to the team. Configure PostgreSQL TLS separately using the [deployment guide](https://github.com/OakVideoEditorCommunity/oak-webadmin/blob/v0.1.1/docs/DEPLOYMENT.md#deployment-guide-english).

[![Database schema version, Ready status and Access Authorization](/webadmin-db-en-US.png)](/webadmin-db-en-US.png)

## Grant access to the editing team

1. Under **User Groups → Create User Group**, add `editors`.
2. Choose **Users → Create User**, create a regular member and select `editors`. If you leave the sign-in password blank, deliver the temporary password securely when it appears. It is displayed only once.
3. Choose **Databases → oak_projects → Access Authorization**. Select `editors` under **Authorized Groups** and click **Save and Sync Permissions**.
4. Sign in as the member and check **My Project Libraries**. Only the intended libraries should appear. Administrators see every library, so use a regular member for this test.

[![Selecting the editors group for access to oak_projects](/webadmin-grants-en-US.png)](/webadmin-grants-en-US.png)

A member can access any library granted directly or through any of their groups. Check both paths when revoking access. Deleting a group removes the access it provided and leaves member accounts intact.

## Connect from Oak {#connect}

1. In Project Manager, choose **Connect remote project library…**. If the connection string form appears, select **Use a management service address instead**.
2. Enter the team service root URL, such as `https://oak.example.com`, in **Service address**. Enter the team username and sign-in password, then click **Connect**.
3. If several libraries are available, select `oak_projects` in **Project database** and connect again. Open a test project, save it, close it and check the media on a second workstation.

If no library appears, check grants. If the library appears but the connection times out, check the client database address, firewall and certificates. If the project opens with offline footage, check [source paths and shared folders](./handoff.md).

## Passwords, backups and upgrades

- Changing the sign-in password affects only authentication to the service. Regenerating the database password invalidates the old one and disconnects existing database sessions. Save work first, then reconnect.
- Back up `oak_control`, the project databases, `config.json`, `master.key` and the original media. Preserve both Compose volumes and `.env`. Losing the key requires regenerating database passwords.
- Upgrading from 0.1.0 to 0.1.1 requires no database migration. Keep the data directory and replace the executable, or select image version `0.1.1` in the existing Compose project, pull and restart. For an incompatible library schema, an administrator should back up the database and check migration actions under **Databases**. Oak clients only validate the schema.
