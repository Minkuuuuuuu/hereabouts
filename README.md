# Hereabouts

让你的 AI 知道你在哪、在往哪走。

Hereabouts 是一个自托管的 iCloud Find My 位置采集器。它每分钟问一次 Apple 你的 iPhone 在哪，把位置、地址、天气、电量和"在路上"状态原子地写进一份 `latest.json`，供聊天机器人、个人助手或任何本地程序读取。附带一个 [Hermes Agent](https://github.com/NousResearch/hermes-agent) 插件，把这些信息变成一行 `[位置]` 上下文塞进每一轮对话。

设计参考了 [Ariakitty/icloud-location-tracker](https://github.com/Ariakitty/icloud-location-tracker)（MIT）。本项目是独立实现：没有轨迹数据库、没有网页地图，重点放在中国区账号的可信会话续接、原子快照、移动/地点/在路上事件，以及给语言模型读的文字格式。

## 它做什么

**采集（`collector.py`）**

- 约每 60 秒查询选定设备，原子写一份 `latest.json`。不存轨迹，只有最新一份。
- 中国区 Apple 账号：首次交互登录（密码 + 验证码，密码不落盘），之后只用保存的可信会话；令牌失效时停下来等人，不自动重试、不自动触发 2FA。可选 `icloud_edge=global` 处理中国区 Find My 分片域名解析不到的情况。
- 坐标系校准：先确认 Find My 给的是 WGS-84 还是 GCJ-02，再决定是否转换；原始点和坐标系标注一起写进快照。
- 地址：高德 Web 服务逆地理，按距离和时间缓存；存 `address.text / district / city`。
- 天气（`snapshot.weather`）：Open-Meteo 按坐标取实况和四天预报，免 key；文字映射成高德同样的词（晴 / 多云 / 小雨 / 雷阵雨 …），风向八方位，风力蒲福级。实况最多 20 分钟问一次。
- 电量（`snapshot.battery`）：电量和是否在充电。
- 常用地点（`places.json`）：名称 + 中心 + 半径。误差小于半径且在圈内才算"在某地"，重叠时写"分不清"。
- 在路上（`snapshot.travel`）：
  - 用相邻两次定位算速度和方向；连着两次 ≥ 80 km/h 自动进入，或由客户端的「在路上」开关手动进入。
  - 半小时 < 15 km/h 悄悄退出；客户端的「到了」按钮大声退出（`ended_by: button`）。
  - 记进了哪个市、刚离开哪个市，以及整段路经过的市（`route`）、最高速度（`max_kmh`）。
  - 猜交通工具（`vehicle`）：最高 ≥ 200 km/h 是高铁，≥ 60 是车；定位断了二十分钟以上、再出现时在三百公里外且平均时速 ≥ 300，判为飞机落地并自动开一程（`flight`）。地铁那种断一会儿又在附近出现的，什么都不改。
  - 回家（`homeward`）：以 `places.json` 里名为 `家` / `宿舍` / `home` 的地点为家（可用配置 `home_place_names` 改），离家距离从本程最远处缩回两成且至少 20 公里时判为回家路上，并一直记 `home_km`。

**给模型读的那一行**

所有接法都输出同一段文字：一行 `[位置]`，有天气时再一行 `[天气]`。平时是"附近：某路；坐标；设备定位时间；误差；电量"，在路上时是"在路上，坐的是高铁；附近；约 281 km/h 往东北；刚过广州市；一路经过清远市；离家还有约 119 公里"。超过 5 分钟的位置写成"最后已知"，误差大的标"不可靠"，开关关着时什么都不输出。

## 接法，挑一种

1. **命令行**：`python3 context.py` 打印那一两行，`--json` 连快照一起给。在拼提示词之前调一下，把输出塞进去。适合自己写的 bot、脚本、任何能跑子进程的前端。
2. **本机小接口**：`python3 serve.py [--port 8765] [--token xxx]`，只听 127.0.0.1。`GET /context` 给文字，`GET /latest` 给 JSON，`GET /health` 探活。适合只会发 HTTP 的前端；要出机器就自己套代理。
3. **Hermes Agent 插件**（`integrations/hermes-plugin/`）：装进 `~/.hermes/plugins/`，每轮模型调用前自动把那一行塞进上下文。默认全平台生效，可用环境变量 `HEREABOUTS_PLATFORMS` / `HEREABOUTS_LANES`（逗号分隔）收窄。这是一个接入示例，不用 Hermes 就看前两种。

**没有包含的**：开关和地点的管理界面、"进了新的市"这类主动提醒的发送。这些取决于你的聊天前端；`latest.json` 和 `config.json` 的字段就是接口，下面有说明。

## 文件

| 路径 | 用途 |
|---|---|
| `collector.py` | 采集器：登录会话、设备采集、坐标、地址、天气、电量、在路上 |
| `setup-login.py` | 交互式初次登录 / 会话续接 / 重新登录工具 |
| `context.py` | 打印给模型读的那一行（或 JSON） |
| `serve.py` | 只听本机的小 HTTP 接口：`/context`、`/latest`、`/health` |
| `systemd/hereabouts.service` | 独立用户运行，只读代码目录，受限状态目录 |
| `config.example.json`、`credentials.example.env` | 配置模板，不含账号或设备数据 |
| `integrations/hermes-plugin/` | Hermes Agent 插件 |
| `tests/` | 离线测试，不碰真实 Apple / 高德 |

## 安装

见 [SETUP.md](SETUP.md)：建用户和目录、装依赖、交互登录、校准坐标系、开启采集。Python 3.12 / Linux / systemd；依赖锁定 `pyicloud==2.7.0`，登录用了该库的私有方法，升级前要重新验证。

## 接口

**`/etc/hereabouts/config.json`**（采集器每轮都重读）

```json
{
  "enabled": true,
  "generation": 3,
  "enabled_since": 1764400000.0,
  "device_id": "…",
  "source_crs": "wgs84",
  "icloud_region": "cn",
  "icloud_edge": "",
  "travel_switch": {"state": "on", "at": 1764401000.0},
  "home_place_names": ["家", "宿舍", "home"]
}
```

- `enabled` 为 false 时采集器退出；每次开关都换 `generation`，过代的结果被丢弃。
- `travel_switch` 由你的客户端写：`state` 是 `on`（在路上）或 `arrived`（到了），`at` 是写入时间，同一个 `at` 只被消费一次。

**`/var/lib/hereabouts/latest.json`**

```json
{
  "generation": 3, "device_id": "…", "source_crs": "wgs84",
  "status": "ok", "error": null, "checked_at": 1764401234.5,
  "latitude": 23.12, "longitude": 113.30, "accuracy_m": 18.4, "sampled_at": 1764401200.0,
  "address": {"text": "广东省广州市榕南区某路", "district": "榕南区", "city": "广州市", "adcode": "440199", "lat": 23.12, "lon": 113.30, "crs": "wgs84"},
  "weather": {"text": "多云", "temp": 21.3, "humidity": 78, "wind_dir": "北", "wind_power": "≤3", "reported_at": 1764400800.0, "days": [{"date": "2026-11-29", "day": "多云", "night": "阴", "high": 24.1, "low": 17.0}]},
  "battery": {"level": 0.72, "charging": false, "at": 1764401200.0},
  "travel": {
    "active": true, "mode": "auto", "since": 1764398000.0,
    "speed_kmh": 281.4, "heading": "东北", "speed_at": 1764401200.0, "max_kmh": 287.4,
    "start_city": "广州市", "entered_city": "清远市", "entered_at": 1764400500.0, "left_city": "广州市",
    "route": [{"city": "广州市", "at": 1764398000.0}, {"city": "清远市", "at": 1764400500.0}],
    "vehicle": "高铁", "flight": null,
    "home_km": 118.6, "home_km_start": 0.3, "home_km_max": 118.6, "homeward": false, "homeward_at": null,
    "still_since": null, "ended_at": null, "ended_by": null, "end_city": null, "end_text": null, "end_home_km": null
  }
}
```

`status` 取值 `ok` / `stale` / `waiting_fresh` / `needs_login` / `network_error`。`ended_by` 是 `button`（到了按钮）或 `still`（半小时不动）。`vehicle` 是 `高铁` / `车` / `飞机` 或 null。

**`/etc/hereabouts/places.json`**

```json
{"places": [{"id": "f73a…", "name": "家", "lat": 23.12, "lon": 113.30, "crs": "wgs84", "radius_m": 30}]}
```

## 测试

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 setup-login.py --self-check
```

100 项离线测试，用假会话、内存运输或临时目录，不要求真实凭据。

## 已知边界

- 刚开启时 Find My 可能先给一个误差很大的粗定位，随后恢复；超过 100 米的样本不算移动、不算到达常用地点，给模型的文字会标注不可靠。
- 地址不能确认楼栋、楼层或人是否在手机旁边；设备采样可能早于本轮检查时间。
- 可信会话多久失效没有定论（实测停用 19 到 58 小时后被拒过）。失效后由人重新登录，程序不替你输密码。
- 在路上的判断依赖每分钟一个点：隧道里、地下、飞机上没有点就没有判断，恢复后再接着算。

## 许可

MIT。设计参考 [Ariakitty/icloud-location-tracker](https://github.com/Ariakitty/icloud-location-tracker)（MIT）。
