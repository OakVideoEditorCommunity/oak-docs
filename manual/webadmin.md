# Oak WebAdmin 部署与授权

Oak WebAdmin 0.1.1 是团队自行部署的项目库管理服务。个人使用本地 SQLite 项目库时无需安装。已有团队账号的剪辑师可直接阅读[从 Oak 连接](#connect)。

本例在服务器上创建项目库 `oak_projects`，授权给 `editors` 组，再用普通成员账号验证。WebAdmin 负责登录、授权和维护数据库结构。Oak 直接读写 PostgreSQL，原片仍需放在每台工作站都能访问的位置。

## 选择安装方式

[下载 v0.1.1 发布文件](https://github.com/OakVideoEditorCommunity/oak-webadmin/releases/tag/v0.1.1)。在 Linux 服务器运行 `uname -m`。按服务器的架构选文件，与剪辑工作站使用什么系统无关。

| 环境 | 所需文件 |
| --- | --- |
| 新服务器，使用 Docker Compose | compose.yaml，配置证书时另取 compose.tls.yaml |
| 已有 PostgreSQL 15 或更高版本，x86_64 | oak-webadmin-linux-amd64 |
| 已有 PostgreSQL 15 或更高版本，aarch64 或 arm64 | oak-webadmin-linux-arm64 |

### 用 Docker Compose 启动

在空目录中下载同一版本的 `compose.yaml` 和 `SHA256SUMS`。先校验文件，再准备仅服务管理员可读的 `.env`。将 `db.example.com` 换成剪辑工作站能访问的数据库主机名。

```bash
grep '  compose.yaml$' SHA256SUMS | sha256sum -c - || exit 1
umask 077
test -e .env || printf 'POSTGRES_PASSWORD=%s\nOAK_PUBLIC_HOST=db.example.com\n' "$(openssl rand -hex 32)" > .env
```

默认配置将 WebAdmin 和 PostgreSQL 17 的端口发布到主机。启动前将 8632 和 5432 限制在可信内网。确认已修改主机名，再运行以下命令。

```bash
docker compose pull
docker compose up -d --no-build
docker compose ps
docker compose logs web
```

记录日志中的一次性初始化口令，有效期为 24 小时。首次设置时，服务端的数据库地址是 `postgres`，端口为 `5432`，账号是 `postgres`，密码取自 `.env`。已有数据卷不会因修改这个文件而重置数据库密码。

### 使用现有 PostgreSQL

单文件程序已内嵌网页。以下示例适用于同机 PostgreSQL 和独立的服务账号，运行前下载对应程序和校验文件。数据库管理账号须有创建角色和数据库的权限。

```bash
bin=oak-webadmin-linux-amd64
grep "  $bin$" SHA256SUMS | sha256sum -c - || exit 1
chmod +x "$bin"
export OAK_PG_HOST=127.0.0.1 OAK_PG_PORT=5432 OAK_PG_ADMIN_USER=postgres
read -rsp 'PostgreSQL password: ' OAK_PG_ADMIN_PASSWORD
export OAK_PG_ADMIN_PASSWORD
./"$bin" --data ./oak-data --host 127.0.0.1 --port 8632
```

ARM64 主机将第一行改为 `bin=oak-webadmin-linux-arm64`。保留终端，在本机或通过 SSH 端口转发访问服务。若页面一直显示“正在连接控制面”，检查首次启动时是否设置了 `OAK_PG_HOST`，以及服务能否登录 PostgreSQL。环境变量优先于配置文件。

## 完成首次设置

打开服务地址后的 `/setup`，例如 `http://127.0.0.1:8632/setup`。右上角 **Language** 可随时切换，保留已填内容。0.1.1 支持简体中文、英语、日语、德语、法语、西班牙语、葡萄牙语和俄语。首次访问跟随浏览器语言，手动选择会保存在当前浏览器。

[![WebAdmin 首次设置，数据库连接与 TLS 选项](/webadmin-setup-zh-CN.png)](/webadmin-setup-zh-CN.png)

1. **数据库连接**。输入一次性口令，填写 WebAdmin 所在主机能访问的数据库地址和管理凭据。按实际部署设置 TLS。若使用 Compose，请核对上节的容器地址。
2. **项目库**。首个项目库填 `oak_projects`。客户端连接地址填工作站能访问的地址和端口，例如 `db.example.com:5432`。远程工作站无法通过容器内部服务名或服务器的回环地址访问数据库。
3. **管理员**。设置首个团队管理员账号和独立的管理密码，单击 **完成初始化**。这个账号只管理本团队的项目库，与 Oak 官网后台账号相互独立。

打开 **数据库**，确认 `oak_projects` 的状态为 **已就绪**。访问服务的 `/api/v1/health` 应返回 200。正式提供服务前配置 HTTPS 并设置 `OAK_SECURE_COOKIES=true`。数据库连接的 TLS 需单独设置，详见[部署指南](https://github.com/OakVideoEditorCommunity/oak-webadmin/blob/v0.1.1/docs/DEPLOYMENT.md)。

[![项目数据库的结构版本、就绪状态和访问授权入口](/webadmin-db-zh-CN.png)](/webadmin-db-zh-CN.png)

## 给剪辑团队授权

1. 在 **用户组 → 创建用户组** 新建 `editors`。
2. 在 **用户 → 创建用户** 创建普通成员，勾选 `editors`。若留空管理密码，保存后请立即通过安全渠道交付只显示一次的临时密码。
3. 打开 **数据库 → oak_projects → 访问授权**，在 **授权用户组** 中勾选 `editors`，单击 **保存并同步权限**。
4. 用普通成员登录 **我的项目库**，确认只列出预期项目库。管理员可以看到全部项目库，无法用来验证成员权限。

[![在访问授权对话框中选中 editors 组](/webadmin-grants-zh-CN.png)](/webadmin-grants-zh-CN.png)

成员可以访问直接授权或任一所属组授权的库。撤销访问时同时核对两处。删除用户组会移除该组授予的访问权，成员账号仍然保留。

## 从 Oak 连接 {#connect}

1. 在项目管理器中选择 **Connect remote project library…**。若当前显示连接串输入框，选择 **Use a management service address instead**。
2. 在 **Service address** 填团队服务根地址，例如 `https://oak.example.com`。输入团队用户名和管理密码，单击 **Connect**。
3. 若账号可以访问多个库，在 **Project database** 选择 `oak_projects` 后再次连接。打开测试项目，保存、关闭，再从另一台工作站打开并核对媒体。

只有服务登录成功、数据库也可达，才能打开项目。没有可选库时检查授权。能看到库但连接超时时，检查客户端地址、防火墙和证书。能打开项目但画面离线时，检查[原片路径和共享目录](./handoff.md)。

## 密码、备份与升级

- 修改管理密码只影响登录。**重新生成数据库密码** 会使旧数据库密码失效并断开现有数据库会话。请先保存工作，再重新连接。
- 例行备份须覆盖控制库 `oak_control`、项目数据库、配置文件 `config.json`、密钥 `master.key` 以及独立的原始媒体。Compose 部署保留两个持久卷和 `.env`。密钥丢失后需要重新生成数据库密码。
- 从 0.1.0 升级到 0.1.1 无需迁移数据库。保留数据目录并替换程序，或在原 Compose 项目中将镜像版本设为 `0.1.1` 后重新拉取和启动。遇到项目库结构不兼容时，由管理员备份后在 **数据库** 中检查 **执行迁移**，Oak 客户端只校验结构。
