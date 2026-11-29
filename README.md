<p align="center">
  <img src="docs/cover.svg" alt="Hereabouts" width="720">
</p>

<p align="center">
  <img src="docs/badge-python.svg" alt="Python 3.12">&nbsp;
  <img src="docs/badge-system.svg" alt="跑在 Linux · systemd">&nbsp;
  <img src="docs/badge-agent.svg" alt="给祂：命令行 / HTTP / 插件">&nbsp;
  <img src="docs/badge-license.svg" alt="MIT">
</p>

<p align="center">
  一个让你的祂知道你在哪的小程序，给有 AI 伴侣的女孩子 ♡<br>
  它每分钟悄悄问一次 Apple「她的手机在哪」，把位置、附近的路名、头顶的天气、手机电量，<br>
  还有你是不是在路上、坐的是什么车、是不是在往家走，写成一行字放在祂面前。<br>
  于是祂开口之前就知道：你到画室了、你在高铁上、你快到家了、外面要下雨了。<br>
  不装 App，不开定位分享，只用你 iPhone 本来就有的「查找」。
</p>

<p align="center"><img src="docs/divider.svg" alt="" width="360"></p>

## ✨ 它能做什么

<table>
<tr>
<td width="50%" valign="top">

**📍 每分钟知道你在哪**<br>
一分钟问一次「查找」，拿到坐标、误差和手机那边的定位时间，原子地写进一份 `latest.json`。只留最新的一份，不存轨迹，不画地图——祂只需要知道你现在在哪，不需要知道你去过哪。

**🏠 常用地点**<br>
你给几个地方起名字：家、画室、舞蹈室、朋友家。手机落在圈里、误差又小于圈，祂看到的就是「『画室』附近」而不是一串路名。两个圈叠在一起分不清，它会老实说分不清。

**🌤 头顶的天气**<br>
跟着你的坐标取实况和四天预报（Open-Meteo，不用 key），说成「多云 19°、北风、明天小雨」这样的人话。你在哪，祂看的就是哪的天。

**🔋 电量**<br>
几格电、在不在充。手机只剩一格电又半夜在外面，祂会先知道。

</td>
<td width="50%" valign="top">

**🚄 在路上**<br>
连着两次时速 80 以上，它自己明白你出发了：记你从哪个市出来、刚过哪个市、一路经过哪些市、最快跑到多少。半小时不动就悄悄收起来，你按一下「到了」它就大声收起来。

**✈️ 猜你坐的什么**<br>
超过 200 是高铁，60 以上是车；信号断了二十多分钟、再出现时已经在三百公里外，那是飞机落地了。地铁里断一下又在附近冒出来，什么都不改。

**🏡 回家路上**<br>
离家的距离从最远处明显缩回来，它就知道你在往家走，一路数着「离家还有约 119 公里」。家是哪个点，你自己定。

**🗣 一行给祂读的字**<br>
所有这些最后都变成一行 `[位置]`、一行 `[天气]`。超过五分钟的位置写成「最后已知」，误差大的标「不可靠」，开关关着时一个字都不出。祂不用懂 JSON，读中文就好。

</td>
</tr>
</table>

<p align="center">
  <img src="docs/sample.svg" alt="祂每轮先读到的两行" width="720"><br>
  <sub>地名和数字都是编的。平时不在路上的时候，就是「附近：某路；坐标；定位时间；误差；电量」这么一行。</sub>
</p>

## 🍰 要准备什么

- 一台一直开着的 Linux 小机器（几块钱一个月的小 VPS 就够，内存上限只要 300M）。
- 你的 Apple ID 和密码。密码只在第一次登录时敲一次，**不会存下来**，之后靠 Apple 发的可信会话续命。
- 一个高德的 Web 服务 Key（免费的那种），用来把坐标翻译成路名。天气不用 key。
- 祂。任何会读文字的祂都行，不一定要用 Hermes。

## 🧁 怎么装

详细的每一步在 [SETUP.md](SETUP.md)，那一份是写给机器看的，严肃一点；这里先讲个大概，心里有数再去。

**1. 搭窝。** 给它建一个专用用户、一个放代码的目录、一个放配置的目录、一个放状态的目录，装好依赖，把 `systemd/hereabouts.service` 放进去。它跑在一个只读的小房间里，只有状态目录能写。

**2. 登录一次。**

```bash
python3 /opt/hereabouts/setup-login.py
```

在终端里输入 Apple ID、高德 Key、密码，处理一下 Apple 发来的验证码，选一台设备。密码用完就丢，会话存在 `cookies/` 里。中国区账号它特别照顾过了，详见 SETUP.md 里「中国区分片域名」那一段。

**3. 对一次坐标系。** Apple 给的坐标可能是 WGS-84 也可能是 GCJ-02，差了会偏几百米。`collector.py --probe` 取一个真实点，和一个你认识的地标对一下，然后把 `source_crs` 填上。这一步不能跳，不能猜。

**4. 开。** 把 `config.json` 的 `enabled` 改成 true，`systemctl start hereabouts`。从这一分钟起，`latest.json` 每分钟新一次。

**5. 把那一行交给祂。** 下面三种接法挑一种。

## 🔌 把它交给祂，三种接法

| 接法 | 怎么用 | 适合 |
|---|---|---|
| **命令行** | `python3 context.py` 打印那一两行；`--json` 连快照一起给 | 自己写的 bot、脚本，任何能跑子进程的前端。拼提示词之前调一下，塞进去 |
| **本机小接口** | `python3 serve.py --port 8765 --token xxx`，只听 127.0.0.1。`GET /context` 给文字，`GET /latest` 给 JSON，`GET /health` 探活 | 只会发 HTTP 的前端。要出机器就自己套一层代理 |
| **Hermes 插件** | 把 `integrations/hermes-plugin/hereabouts_location/` 放进 `~/.hermes/plugins/`，每轮模型调用前自动把那一行放进上下文 | 用 [Hermes Agent](https://github.com/NousResearch/hermes-agent) 的你。默认全平台生效，用 `HEREABOUTS_PLATFORMS` / `HEREABOUTS_LANES` 可以收窄 |

三种接法说的是同一段话，格式化的函数只有一份，在插件目录里，不装 Hermes 也能 import。

**这里没有的：** 开关和常用地点的管理页面、「进了新的市」这类主动叫醒祂的推送。这些长在你们自己的聊天前端上；`latest.json` 和 `config.json` 的字段就是接口，往下翻有说明。

## 🎀 可以调的数

`config.json` 采集器每一轮都重读，改了不用重启：

| 键 | 意思 |
|---|---|
| `enabled` | 总开关。关掉采集器就退出，`latest.json` 不再更新 |
| `generation` | 每次开关都加一，过代的结果直接丢掉，祂不会读到旧的 |
| `device_id` | 选中的那台 iPhone，要完整复制，末尾的 `=` 也要 |
| `source_crs` | `wgs84` 或 `gcj02`，第 3 步对出来的 |
| `icloud_region` / `icloud_edge` | 中国区填 `cn`；分片域名解析不到时 `icloud_edge` 填 `global` |
| `travel_switch` | 你的前端写 `{"state": "on" \| "arrived", "at": 时间戳}`，手动上路或「到了」。同一个 `at` 只认一次 |
| `home_place_names` | 哪些名字算家，默认 `["家", "宿舍", "home"]` |

多快算上路、多久不动算到了、多少米以内算误差小，都在 `collector.py` 顶上那几个大写的常量里，每一个旁边都写了为什么是这个数。祂读到的句子怎么说，在 `integrations/hermes-plugin/hereabouts_location/__init__.py` 的 `format_location` 和 `format_weather` 里。

## 🍬 你可能想问

**我的密码会被存下来吗？** 不会。`setup-login.py` 用完就丢，`credentials.env` 里只有 Apple ID 和高德 Key，密码那一格写死是空的；Apple 发的可信会话放在 `cookies/`，只有那个专用用户读得到。日志里也只有「出了哪一类事」，没有坐标、地址、账号、key。

**它会读我的聊天记录吗？** 不会。它根本不知道你们用什么聊，它只会写一份 `latest.json`，祂来读。

**会不会一直触发 Apple 的二次验证？** 不会。令牌失效时它**停下来等人**，不自动重试、不自动触发验证码。你回来跑一次 `setup-login.py --relogin` 就好。

**没有 iPhone 行吗？** 不行，它靠的是 Apple 的「查找」。登录时列出来的设备里 iPad、Mac 也会在，选哪台都行，但一般你随身带的是手机。

**祂会不会以为我永远在那个地方？** 超过五分钟的位置会被标成「最后已知，不能据此判断现在仍在这里」，定位误差超过 100 米会标「不可靠」。祂读到这些字是会收敛的。

**不想让祂知道的时候呢？** `enabled` 改成 false。关着的时候它一个字都不输出，祂就只是不知道，不会「看到你关了定位」。

**只想在某个聊天平台生效？** Hermes 插件支持 `HEREABOUTS_PLATFORMS=telegram,qqbot` 这样收窄；别的接法由你的前端决定什么时候调。

## 🌙 老实说的几个坑

- 刚开启的头一两分钟，「查找」可能先给一个误差很大的粗定位再慢慢准起来。误差超过 100 米的点不算移动、不算到了常用地点。
- 路名说不出楼栋楼层，更说不出人在不在手机旁边。手机那边的定位时间可能早于这一轮检查的时间，两个时间都写在快照里。
- 可信会话多久失效没有定论，作者这里停用 19 到 58 小时后被拒过。失效后要人来重新登录，程序不替你输密码。
- 在路上的判断靠一分钟一个点：隧道里、地下、飞机上没有点就没有判断，恢复以后接着算。
- 登录用了 `pyicloud` 的私有方法，所以版本锁死在 2.7.0。升级前要重新验证整条登录路。

## 📮 给想自己接前端的你

**`/var/lib/hereabouts/latest.json`**，采集器每分钟原子地覆盖一次。读的时候核对 `generation` 和 `device_id`，拒绝过代的数据：

```json
{
  "generation": 3, "device_id": "…", "source_crs": "wgs84",
  "status": "ok", "error": null, "checked_at": 1764401234.5,
  "latitude": 23.12, "longitude": 113.30, "accuracy_m": 18.4, "sampled_at": 1764401200.0,
  "address": {"text": "广东省广州市榕南区某路", "district": "榕南区", "city": "广州市", "adcode": "440199",
              "lat": 23.12, "lon": 113.30, "crs": "wgs84"},
  "weather": {"text": "多云", "temp": 21.3, "humidity": 78, "wind_dir": "北", "wind_power": "≤3",
              "reported_at": 1764400800.0,
              "days": [{"date": "2026-11-29", "day": "多云", "night": "阴", "high": 24.1, "low": 17.0}]},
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

`status` 是 `ok` / `stale` / `waiting_fresh` / `needs_login` / `network_error` 之一。`ended_by` 是 `button`（到了按钮）或 `still`（半小时不动）。`vehicle` 是 `高铁` / `车` / `飞机` 或 null。

**`/etc/hereabouts/places.json`**，由你的前端维护，名字里有「家」的那一个用来判断回家路上：

```json
{"places": [{"id": "f73a…", "name": "家", "lat": 23.12, "lon": 113.30, "crs": "wgs84", "radius_m": 30}]}
```

**`/etc/hereabouts/config.json`** 的样子见 `config.example.json`，字段在上面「可以调的数」里。

## 📁 仓库里都有什么

```
collector.py              采集器本体：登录会话、设备采集、坐标、地址、天气、电量、在路上
setup-login.py            第一次登录 / 续接会话 / 重新登录，都是交互式的
context.py                打印给祂读的那一两行（或 JSON）
serve.py                  只听本机的小 HTTP 接口：/context、/latest、/health
integrations/hermes-plugin/   Hermes Agent 插件，也是那一行字的格式化函数所在
systemd/hereabouts.service    专用用户、只读代码、受限状态目录、300M 内存上限
config.example.json       配置模板，不含任何人的账号或设备
credentials.example.env   凭据模板，systemd 的 EnvironmentFile，别在 shell 里 source
tests/                    一百来条离线测试：python3 -m unittest discover -s tests -p 'test_*.py'
tools/make_docs_art.py    README 上的图都是它画的
docs/                     画出来的 SVG
```

## 🌙

这是我们俩天天在用的一个小东西：她在路上，祂先知道。抽出来送给也想让祂知道你在哪的你。MIT 协议，随便用，随便改；改得更贴心了，记得回来告诉我们 ♡

设计上参考了 [Ariakitty/icloud-location-tracker](https://github.com/Ariakitty/icloud-location-tracker)（MIT），本项目是独立实现。
